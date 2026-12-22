"""Checkout-bound research commands. Keep the legacy ledger authoritative."""
import argparse
import importlib.util
import re
import subprocess
import sys
from contextlib import closing, contextmanager
from pathlib import Path

from . import catalogue, local, metrics, publication, tiers
from .budget import Budget, Invocation, Paused, minimum_publication, now, open_store
from .kernel import digest
from .pipeline import FULL_LADDER, Pipeline, REJECT, SIZES, SUCCESS, save, write_json
from .providers import BACKENDS, default_backend
from .research import SLUG

COMMANDS = {
    "attack": "start one sourced problem",
    "hunt": "work through ranked local problems on a shared budget",
    "resume": "continue a saved research job",
    "verify": "review a candidate manuscript with fresh workers",
    "formalize": "verify a paper against its frozen Lean target",
    "status": "show research queue and checkpoints",
    "cost": "show worker token accounting",
    "benchmark": "compare historical baselines and measured campaign costs",
    "paper": "build a local PDF and evidence bundle without a model",
}


def positive(value):
    n = int(value)
    if not 0 < n <= 10**12:
        raise argparse.ArgumentTypeError("Expected a positive token count or limit")
    return n


def configure(commands):
    for name in COMMANDS:
        p = commands.add_parser(name, help=COMMANDS[name])
        if name in ("status", "cost"):
            p.add_argument("slug", nargs="?")
        elif name == "attack":
            p.add_argument("statement", help="statement with source, or - to read stdin")
            p.add_argument("--slug")
            p.add_argument("--source-key")
        elif name == "hunt":
            p.add_argument("--limit", type=positive, default=3)
            p.add_argument("--match", default="", help="filter queue by slug or title")
            p.add_argument("--prefer-prepared", action="store_true",
                           help="rank problems with a demo reduction in examples/algebra first")
        elif name != "benchmark":
            p.add_argument("slug")
        if name in ("attack", "hunt", "resume"):
            p.add_argument("--mode", choices=("local", "economical", "publication"), default="local",
                           help="local uses no model (default), economical drafts, publication runs the full loop")
            p.add_argument("--size", choices=tuple(SIZES),
                           help="first solving round: 1, 2 or 3 solvers and a critic (default bare, then escalates)")
            p.add_argument("--auto", action="store_true",
                           help="run the full loop unattended in the background (implies --mode publication)")
            if name != "hunt":
                p.add_argument("--algebra", type=Path, help="local JSON algebra goals")
                p.add_argument("--direction", help="your approach, saved in direction.md and tried first")
        if name in ("attack", "hunt", "resume", "verify", "formalize"):
            p.add_argument("--max-calls", type=positive, help="maximum new turns in this invocation")
            p.add_argument("--daily-budget", type=positive, help="checkout-wide research ceiling for today (UTC)")
            p.add_argument("--problem-budget", type=positive, help="persistent per-problem token ceiling")
            p.add_argument("--budget", type=positive, help="optional absolute shared token ceiling")
            p.add_argument("--no-budget", action="store_true", help="ignore saved token ceilings for this invocation")
            p.add_argument("--model", help="model name accepted by the chosen backend")
            p.add_argument("--backend", choices=tuple(BACKENDS),
                           help="whose subscription runs the workers (default codex, or claude if only it is installed)")
            p.add_argument("--dry-run", action="store_true", help="preview without dispatching workers")
            if name in ("resume", "verify", "formalize"):
                p.add_argument("--account-unknown", type=positive, help="record missing usage before resuming")
        if name == "formalize":
            p.add_argument("--candidate", type=Path, help="local Lean candidate JSON instead of a live turn")


def script(root, name):
    spec = importlib.util.spec_from_file_location(name, root / "scripts" / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@contextmanager
def lock(root):
    import fcntl
    with (root / ".mitty/codex.lock").open("a") as handle:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            raise Paused("Another Mitty controller is already working in this checkout") from exc
        yield


def queue(root, db, records, match, limit, prefer_prepared=False, skip=()):
    active = {row[0] for row in db.execute("SELECT slug FROM jobs")}
    eligible = [r for r in records.values() if r.get("status") in ("OPEN", "CANDIDATE")
                and not r.get("blocked_on_human") and r["slug"] not in active and r["slug"] not in skip
                and match.lower() in (r["slug"]+" "+r.get("title", "")).lower()]
    eligible.sort(key=lambda r: (-local.priority(root, r, prefer_prepared), r["slug"]))
    return [r["slug"] for r in eligible[:limit]]


def check_publication(root, db, args, slug, original):
    """Warn when a ceiling is below the smallest publication run on current estimates."""
    minimum = minimum_publication(original, tiers.estimates(tiers.load(root)))
    if args.no_budget:
        return minimum
    row = db.execute("SELECT ceiling FROM daily WHERE day=?", (now().date().isoformat(),)).fetchone()
    saved = db.execute("SELECT ceiling FROM problem_limits WHERE slug=?", (slug,)).fetchone()
    account = db.execute("SELECT ceiling FROM accounts JOIN jobs ON accounts.id=jobs.account WHERE slug=?",
                         (slug,)).fetchone()
    for flag, value in (("--budget", args.budget or (account[0] if account else None)),
                        ("--problem-budget", args.problem_budget or (saved[0] if saved else None)),
                        ("--daily-budget", args.daily_budget or (row[0] if row else None))):
        if value and value < minimum:
            print(f"Warning: {flag} {value} is below the publication minimum {minimum}. "
                  "The run will pause before finishing.", file=sys.stderr, flush=True)
    return minimum


def statement(problem, rec):
    path = problem / "statement.md"
    if path.exists():
        return path.read_text()
    scout = rec.get("scout_record", {})
    if not scout.get("statement"):
        raise ValueError("Missing statement for " + problem.name)
    return f"# {problem.name}\n\nSource: {scout.get('source','')}\n\n{scout['statement']}\n"


def checkout(root=None):
    root = (root or Path.cwd()).resolve()
    if not (root / "scripts/ledger.py").is_file() or not (root / "ledger.jsonl").is_file():
        raise ValueError("Run from the Mitty checkout root")
    return root


def taken(shared, ledger, records):
    """Problems another lab is working on or has settled, with the reason."""
    found = {}
    for slug, rec in records.items():
        entry = shared.problem(slug, ledger.source_key(rec))
        if entry and (reason := shared.busy(entry)):
            found[slug] = reason
    return found


def reserve(shared, slug, key, named):
    """Claim a shared problem for a live run. False only if a hunt should move on to its next problem."""
    try:
        shared.claim(slug, key)
    except catalogue.Refused as exc:
        print(f"{exc}. " + ("Continuing because you named it." if named else "Taking the next problem."), flush=True)
        return named
    except catalogue.Offline as exc:
        catalogue.warn(exc)
    return True


def run(args, root=None):
    root = checkout(root)
    ledger = script(root, "ledger")
    with closing(open_store(root / ".mitty/codex.sqlite3")) as db:
        records = ledger.load()
        if args.command == "benchmark":
            return metrics.benchmark(db, ledger, records)
        if args.command in ("status", "cost"):
            if args.slug and args.slug not in records:
                raise ValueError("Unknown problem")
            if args.command == "cost":
                metrics.costs(db, args.slug)
            return metrics.status(db, records, args.slug)
        if getattr(args, "auto", False):
            args.mode = "publication"
            if not args.dry_run:
                return background(args, root, db, ledger)
        with lock(root):
            return dispatch(args, root, db, ledger, ledger.load())


def background(args, root, db, ledger):
    """Validate in the foreground, then start the same command detached from the terminal."""
    if args.command == "attack" and args.statement == "-":
        args.statement = sys.stdin.read()
    BACKENDS[args.backend or default_backend()].check_login()
    with lock(root):
        args.dry_run = True
        dispatch(args, root, db, ledger, ledger.load())
    command = [sys.executable, "-m", "mitty", args.command]
    for key, value in vars(args).items():
        if key in ("lab", "command", "statement", "auto", "dry_run") or value in (None, False, ""):
            continue
        if key == "slug" and args.command != "attack":
            command.append(value)
        else:
            flag = "--" + key.replace("_", "-")
            command.append(flag if value is True else f"{flag}={value}")
    if args.command == "attack":
        command.append("-")
    with (root / ".mitty/auto.log").open("w") as log:
        process = subprocess.Popen(command, cwd=root, stdin=subprocess.PIPE, stdout=log, stderr=log,
                                   start_new_session=True)
        process.stdin.write(getattr(args, "statement", "").encode())
        process.stdin.close()
    print(f"Running in the background as process {process.pid}. Follow .mitty/auto.log or run mitty status.")
    return 0


def steer(problem, direction):
    """Append the human's direction where sessions and workers both read it."""
    if direction:
        path = problem / "direction.md"
        save(path, (path.read_text() if path.is_file() else "") + direction.strip() + "\n")


def dispatch(args, root, db, ledger, records):
    command = args.command
    mode = getattr(args, "mode", "publication")
    fresh = None
    reports = []
    if command != "paper":
        cap = 1 if mode == "economical" else (args.max_calls or FULL_LADDER)
        if args.no_budget and any((args.budget, args.problem_budget, args.daily_budget)):
            raise ValueError("--no-budget cannot be combined with token ceilings")
        invocation = Invocation(cap, args.daily_budget, args.problem_budget, no_budget=args.no_budget)
    live_run = mode != "local" and not args.dry_run if command in ("hunt", "resume") else False
    shared = catalogue.connect(root) if command == "hunt" or live_run else None
    if command == "hunt":
        skip = {}
        if shared:
            records.update(catalogue.adopt(shared, ledger, records, keep=not args.dry_run))
            skip = taken(shared, ledger, records)
        slugs = queue(root, db, records, args.match, args.limit, args.prefer_prepared, skip)
        if not slugs:
            print("No new eligible problems. Use mitty status for existing jobs.")
            return 0
    elif command == "attack":
        fresh = (sys.stdin.read() if args.statement == "-" else args.statement).strip()
        if not fresh:
            raise ValueError("A nonempty problem is required")
        if args.source_key and not ledger.KEY_RE.fullmatch(args.source_key):
            raise ValueError("Invalid source key")
        slugs = [args.slug or "problem-" + digest(fresh)[:12]]
    else:
        slugs = [args.slug]
    account = None
    for slug in slugs:
        if not re.fullmatch(SLUG, slug) or len(slug) > 160:
            raise ValueError("Use a short lowercase kebab-case slug")
        problem = root / "problems" / slug
        if problem.resolve() != problem:
            raise ValueError("Problem directory may not be a symlink")
        rec = records.get(slug)
        if fresh and (rec or problem.exists()):
            raise ValueError(f"Problem exists. Use mitty resume {slug}")
        if not fresh and not rec:
            raise ValueError("Unknown problem " + slug)
        if command == "paper":
            if rec["status"] not in SUCCESS:
                raise ValueError(rec.get("evidence_error", "A verified result is required to package a paper"))
            publication.package(problem, rec["status"])
            return 0
        if mode != "local" and rec and rec["status"] in SUCCESS and command != "formalize":
            print(f"{slug} already {rec['status']}. Use mitty paper {slug}.")
            return 0
        text = fresh or statement(problem, rec)
        original = script(root, "statement_view").original(text)
        if not original.strip():
            raise ValueError("No original statement")
        live = mode != "local" and not getattr(args, "candidate", None)
        minimum = None
        if live and mode == "publication" and command in ("attack", "hunt", "resume"):
            minimum = check_publication(root, db, args, slug, original)
        if args.dry_run:
            ceiling = "uncapped" if args.no_budget else args.budget or "saved limits if set"
            plan = (f"turn limit {cap} across invocation, ceiling {ceiling}"
                    + (f", publication minimum {minimum}" if minimum else "") if live else "0 model calls")
            print(f"{slug} | {command} | {mode} | {plan} | 0 tokens spent")
            continue
        key = ledger.source_key(rec) if rec else None
        if shared and live_run and not reserve(shared, slug, key, named=command != "hunt"):
            continue
        hints = ""
        report = None
        if command in ("attack", "hunt", "resume"):
            report = local.prepare(db, root, records, problem, original, getattr(args, "algebra", None))
            hints = local.brief(report)
            if mode == "local":
                if fresh:
                    save(problem / "statement.md", text + "\n")
                    ledger.upsert(dict(slug=slug, title=fresh.splitlines()[0][:120], status="CANDIDATE",
                                       source_key=args.source_key, source_short="user", local_submission=True))
                steer(problem, getattr(args, "direction", None))
                reports.append(report)
                continue
        if command == "formalize" and rec["status"] not in {"SOLVED_INFORMAL", "SOLVED_FORMAL"}:
            raise ValueError("Verify the full paper before formalizing it")
        origin = "fresh" if fresh or rec.get("local_submission") else "existing"
        controller = Budget(db, slug, args.budget, account, origin, args.model, invocation,
                            args.backend or default_backend())
        account = controller.account
        if getattr(args, "account_unknown", None):
            controller.reconcile(args.account_unknown)
        if not (problem / "statement.md").exists():
            save(problem / "statement.md", text + "\n")
        if fresh:
            ledger.upsert(dict(slug=slug, title=fresh.splitlines()[0][:120], status="CANDIDATE",
                               source_key=args.source_key, source_short="user"))
        steer(problem, getattr(args, "direction", None))
        pipe = Pipeline(ledger, controller, original)
        if report and report["checks"]:
            write_json(pipe.artifacts / "local.json", report)
        try:
            if command == "formalize":
                outcome = pipe.formalize(args.candidate)
            elif command == "verify" or (pipe.record["status"] == "UNVERIFIED"
                                         and (pipe.artifacts / "candidate.tex").exists()
                                         and not (mode == "publication" and pipe.unfinished())):
                path = pipe.artifacts / "candidate.tex"
                if not path.exists():
                    path = problem / "writeup.tex"
                if mode == "economical":
                    print(f"Draft already saved. Use mitty verify {slug} for independent review.")
                    return 0
                outcome = pipe.verify(path.read_text())
            else:
                outcome = pipe.run(hints, mode == "economical", command == "resume", getattr(args, "size", None))
        except (ValueError, OSError, subprocess.SubprocessError, KeyboardInterrupt) as exc:
            controller.progress("paused", str(exc)[:300])
            raise
        finally:
            ledger.status()
        if shared and live_run and outcome in catalogue.SETTLED:
            try:
                shared.release(slug, outcome, key)
            except catalogue.Offline as exc:
                catalogue.warn(exc)
        if mode == "economical":
            if outcome == "UNVERIFIED":
                print(f"Draft only. Use mitty verify {slug} to start independent review.")
            break
        if outcome == "UNVERIFIED":
            print(f"Review {pipe.artifacts} before revising candidate.tex and running mitty verify {slug}.")
            return 2
        if outcome not in REJECT or invocation.suspended or invocation.remaining == 0:
            break
    if command == "hunt":
        local.programme(root, reports)
    return 0
