"""Checkout-bound research commands. Keep the legacy ledger authoritative."""
import argparse
import importlib.util
import re
import subprocess
import sys
from contextlib import closing, contextmanager
from pathlib import Path

from . import metrics, publication
from .budget import Budget, Paused, open_store
from .kernel import digest
from .pipeline import Pipeline, SUCCESS, REJECT, save
from .research import SLUG

COMMANDS = {
    "attack": "start one sourced problem",
    "hunt": "work through ranked local problems on a shared budget",
    "resume": "continue a saved research job",
    "verify": "review a candidate manuscript with fresh workers",
    "formalize": "verify a paper against its frozen Lean target",
    "status": "show research queue and checkpoints",
    "cost": "show Codex token accounting",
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
        elif name != "benchmark":
            p.add_argument("slug")
        if name in ("attack", "hunt", "resume", "verify", "formalize"):
            p.add_argument("--budget", type=positive, help="absolute shared token ceiling, required for a new account")
            p.add_argument("--model", help="OpenAI model accepted by ChatGPT Codex")
            p.add_argument("--dry-run", action="store_true", help="preview without dispatching workers")
            if name in ("resume", "verify", "formalize"):
                p.add_argument("--account-unknown", type=positive, help="record missing usage before resuming")
        if name == "formalize":
            p.add_argument("--candidate", type=Path, help="local Lean candidate JSON instead of a Codex turn")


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


def queue(db, records, match, limit):
    active = {row[0] for row in db.execute("SELECT slug FROM jobs")}
    eligible = [r for r in records.values() if r.get("status") in ("OPEN", "CANDIDATE")
                and not r.get("blocked_on_human") and r["slug"] not in active
                and match.lower() in (r["slug"]+" "+r.get("title", "")).lower()]
    eligible.sort(key=lambda r: (-r.get("N", 0)*r.get("T", 0), r["slug"]))
    return [r["slug"] for r in eligible[:limit]]


def statement(problem, rec):
    path = problem / "statement.md"
    if path.exists():
        return path.read_text()
    scout = rec.get("scout_record", {})
    if not scout.get("statement"):
        raise ValueError("Missing statement for " + problem.name)
    return f"# {problem.name}\n\nSource: {scout.get('source','')}\n\n{scout['statement']}\n"


def run(args, root=None):
    root = (root or Path.cwd()).resolve()
    if not (root / "scripts/ledger.py").is_file() or not (root / "ledger.jsonl").is_file():
        raise ValueError("Run from the Mitty checkout root")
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
        with lock(root):
            return dispatch(args, root, db, ledger, ledger.load())


def dispatch(args, root, db, ledger, records):
    command = args.command
    fresh = None
    if command == "hunt":
        slugs = queue(db, records, args.match, args.limit)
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
        if rec and rec["status"] in SUCCESS and command != "formalize":
            print(f"{slug} already {rec['status']}. Use mitty paper {slug}.")
            return 0
        text = fresh or statement(problem, rec)
        original = script(root, "statement_view").original(text)
        if not original.strip():
            raise ValueError("No original statement")
        if args.dry_run:
            print(f"{slug} | {command} | {len(original)} statement characters | "
                  f"ceiling {args.budget or 'existing'} | 0 tokens spent")
            continue
        if command == "formalize" and rec["status"] not in {"SOLVED_INFORMAL", "SOLVED_FORMAL"}:
            raise ValueError("Verify the full paper before formalizing it")
        local_proof = command == "formalize" and args.candidate
        if local_proof and args.budget is None and not db.execute(
                "SELECT 1 FROM jobs WHERE slug=?", (slug,)).fetchone():
            args.budget = 0
        controller = Budget(db, slug, args.budget, account, "fresh" if fresh else "existing", args.model)
        account = controller.account
        if getattr(args, "account_unknown", None):
            controller.reconcile(args.account_unknown)
        if not (problem / "statement.md").exists():
            save(problem / "statement.md", text + "\n")
        if fresh:
            ledger.upsert(dict(slug=slug, title=fresh.splitlines()[0][:120], status="CANDIDATE",
                               source_key=args.source_key, source_short="user"))
        pipe = Pipeline(ledger, controller, original)
        try:
            if command == "formalize":
                outcome = pipe.formalize(args.candidate)
            elif command == "verify" or (pipe.record["status"] == "UNVERIFIED"
                                         and (pipe.artifacts / "candidate.tex").exists()):
                path = pipe.artifacts / "candidate.tex"
                if not path.exists():
                    path = problem / "writeup.tex"
                outcome = pipe.verify(path.read_text())
            else:
                outcome = pipe.run()
        except (ValueError, OSError, subprocess.SubprocessError, KeyboardInterrupt) as exc:
            controller.progress("paused", str(exc)[:300])
            raise
        finally:
            ledger.status()
        if outcome == "UNVERIFIED":
            print(f"Review {pipe.artifacts} before revising candidate.tex and running mitty verify {slug}.")
            return 2
        if outcome not in REJECT:
            break
    return 0
