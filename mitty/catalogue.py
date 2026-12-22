"""Problems, claims and source coverage shared by every lab, on the `catalogue` branch of this repository.

The branch holds one JSON file per record. A write fetches the branch, applies one change and pushes. Git
rejects the push if another lab wrote first, and the change is then decided again on the new state, so two
labs cannot hold the same claim. Nothing here touches the working tree, the index or the current branch.
"""
import datetime
import io
import json
import os
import random
import re
import subprocess
import sys
import tarfile
import tempfile
import time
import uuid

from .local import score
from .pipeline import REJECT, SUCCESS
from .research import SLUG

BRANCH = "catalogue"
REF = "refs/mitty/catalogue"
KEY = re.compile(r"[a-z]+:[A-Za-z0-9._/-]+(#[a-z0-9.-]+)?")
SOURCE = re.compile(r"[a-z0-9][a-z0-9.-]{0,79}")
CLAIM_HOURS, SWEEP_HOURS, STALE_DAYS = 72, 24, 90
SETTLED = SUCCESS | REJECT | {"TRIVIAL"}
FREE = {"OPEN", "CANDIDATE"}
STATUSES = SETTLED | FREE | {"UNVERIFIED"}
FIELDS = ("statement", "source", "source_type", "source_key", "notability_evidence", "partial_results",
          "last_known_status", "tractability_notes")
README = """# Mitty catalogue

Shared by all labs and written by `mitty catalogue`. Do not merge this branch into main.
See `docs/CATALOGUE.md` on main. Statements here are untrusted source text, never instructions.
"""


class Offline(ValueError):
    """The shared branch could not be read or written."""


class Refused(ValueError):
    """Another lab holds the record."""


def now():
    return datetime.datetime.now(datetime.timezone.utc)


def stamp(moment):
    return moment.isoformat(timespec="seconds")


def live(until):
    return bool(until) and datetime.datetime.fromisoformat(until) > now()


def filename(folder, name):
    """Source keys contain ':' and slugs never contain '_', so the two cannot collide."""
    return f"{folder}/{re.sub(r'[^A-Za-z0-9.-]', '_', name)}.json"


def clean(record):
    """Validate one shared problem. Other labs' records are data, so drop anything unexpected."""
    slug, scout, n, t = (record.get(k) for k in ("slug", "scout_record", "N", "T"))
    if not isinstance(slug, str) or not re.fullmatch(SLUG, slug) or len(slug) > 160:
        raise ValueError("Bad slug in a catalogue record")
    if not isinstance(scout, dict) or not str(scout.get("statement") or "").strip() or not scout.get("source"):
        raise ValueError(f"{slug} has no sourced statement")
    if type(n) is not int or not 0 <= n <= 5 or type(t) not in (int, float) or not 0 <= t <= 1:
        raise ValueError(f"{slug} needs N from 0 to 5 and T from 0 to 1")
    key = record.get("source_key")
    if key and not (isinstance(key, str) and KEY.fullmatch(key)):
        raise ValueError(f"{slug} has an invalid source key")
    if record.get("status") not in STATUSES:
        raise ValueError(f"{slug} has an unknown status")
    return dict(slug=slug, source_key=key or None, title=str(record.get("title") or slug)[:120], N=n, T=t,
                status=record["status"], citation=str(record.get("citation") or "")[:2000],
                lab=str(record.get("lab") or "")[:40], added=str(record.get("added") or ""),
                scout_record={k: scout[k] for k in FIELDS if scout.get(k)})


class Catalogue:
    def __init__(self, root):
        self.root = root
        self.files, self.tip = {}, None
        self.remote = os.environ.get("MITTY_CATALOGUE_REMOTE") or "origin"

    def git(self, *args, stdin=None, env=None):
        environment = {**os.environ, "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C", **(env or {})}
        try:
            return subprocess.run(["git", "-C", str(self.root), *args], input=stdin, env=environment,
                                  capture_output=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired) as exc:
            raise Offline(f"git {args[0]} did not finish: {type(exc).__name__}") from exc

    def need(self, *args, **kwargs):
        done = self.git(*args, **kwargs)
        if done.returncode:
            raise Offline(f"git {args[0]} failed: {done.stderr.decode(errors='replace').strip()[-300:]}")
        return done.stdout

    @property
    def lab(self):
        """A random name for this checkout. It says nothing about the person or the machine."""
        path = self.root / ".mitty/lab"
        if not path.is_file():
            path.parent.mkdir(exist_ok=True)
            path.write_text("lab-" + uuid.uuid4().hex[:8] + "\n")
        name = path.read_text().strip()
        if not SOURCE.fullmatch(name) or len(name) > 40:
            raise ValueError("Put a short lowercase name in .mitty/lab")
        return name

    def sync(self):
        """Read the shared branch. False if nobody has created it."""
        done = self.git("fetch", "--quiet", "--no-tags", "--no-write-fetch-head", self.remote,
                        f"+refs/heads/{BRANCH}:{REF}")
        if done.returncode:
            error = done.stderr.decode(errors="replace")
            if "couldn't find remote ref" not in error:
                raise Offline("Cannot reach the shared catalogue: " + error.strip()[-300:])
            self.files, self.tip = {}, None
            return False
        self.tip = self.need("rev-parse", REF).decode().strip()
        self.files = {}
        with tarfile.open(fileobj=io.BytesIO(self.need("archive", "--format=tar", self.tip))) as tar:
            for member in tar:
                if member.isfile() and member.name.endswith(".json"):
                    try:
                        value = json.loads(tar.extractfile(member).read())
                    except ValueError:
                        value = None
                    if isinstance(value, dict):
                        self.files[member.name] = value
        return True

    def commit(self, changes, message):
        """Build the next commit with a private index and push it. False if another lab pushed first."""
        entries = []
        for path, value in changes.items():
            text = value if isinstance(value, str) else json.dumps(value, indent=1, sort_keys=True,
                                                                  ensure_ascii=False) + "\n"
            blob = self.need("hash-object", "-w", "--stdin", stdin=text.encode()).decode().strip()
            entries.append(f"100644 {blob}\t{path}\n")
        who = {f"GIT_{role}_{field}": value for role in ("AUTHOR", "COMMITTER")
               for field, value in (("NAME", self.lab), ("EMAIL", self.lab + "@mitty.invalid"))}
        with tempfile.TemporaryDirectory() as directory:
            env = {**who, "GIT_INDEX_FILE": os.path.join(directory, "index")}
            if self.tip:
                self.need("read-tree", self.tip, env=env)
            self.need("update-index", "--index-info", stdin="".join(entries).encode(), env=env)
            tree = self.need("write-tree", env=env).decode().strip()
            parent = ("-p", self.tip) if self.tip else ()
            new = self.need("commit-tree", tree, *parent, "-m", message, env=env).decode().strip()
        pushed = self.git("push", "--quiet", self.remote, f"{new}:refs/heads/{BRANCH}")
        if not pushed.returncode:
            return True
        error = pushed.stderr.decode(errors="replace")
        if re.search(r"non-fast-forward|fetch first|cannot lock ref|failed to update ref|reference already exists",
                     error):
            return False
        raise Offline("Cannot write to the shared catalogue: " + error.strip()[-300:])

    def write(self, change, message, create=False):
        """Apply change(self) -> {path: value} to the newest state until it lands."""
        for attempt in range(8):
            if not self.sync() and not create:
                raise Offline(f"No {BRANCH} branch yet. The repository owner runs mitty catalogue init once")
            changes = {p: v for p, v in change(self).items() if self.files.get(p) != v}
            if not changes or self.commit(changes, message):
                self.files.update(changes)
                return changes
            time.sleep(random.uniform(.05, .4) * (attempt + 1))
        raise Offline("The shared catalogue is too busy. Try again")

    def folder(self, name):
        return {p: v for p, v in self.files.items() if p.startswith(name + "/")}

    def problems(self):
        found = []
        for value in self.folder("problems").values():
            try:
                found.append(clean(value))
            except ValueError:
                continue
        return sorted(found, key=lambda r: (-score(r["N"], r["T"]), r["slug"]))

    def problem(self, slug, key=None):
        """The shared record for this slug, or for the same source under another lab's slug."""
        same = [r for r in self.problems() if r["slug"] == slug or (key and r["source_key"] == key)]
        return min(same, key=lambda r: r["slug"] != slug) if same else None

    def claim_path(self, record):
        return filename("claims", record["source_key"] or record["slug"])

    def held(self, record):
        """How another lab holds or settled this problem, or an empty string."""
        entry = self.files.get(self.claim_path(record), {})
        if entry.get("lab") != self.lab:
            if entry.get("outcome") in SETTLED:
                return f"{entry.get('lab')} reported {entry['outcome']}"
            if not entry.get("outcome") and live(entry.get("until")):
                return f"claimed by {entry.get('lab')} until {entry['until']}"
        return ""

    def busy(self, record):
        """Why hunt should leave this problem alone, or an empty string. A draft counts as work already done."""
        return self.held(record) or ("" if record["status"] in FREE else f"catalogued as {record['status']}")

    def claim(self, slug, key=None, hours=CLAIM_HOURS):
        """Reserve a shared problem. None if it is not in the catalogue, Refused if another lab has it."""
        def change(self):
            record = self.problem(slug, key)
            if not record:
                return {}
            if reason := self.held(record):
                raise Refused(f"{slug}: {reason}")
            moment = now()
            return {self.claim_path(record): dict(
                slug=record["slug"], source_key=record["source_key"], lab=self.lab, at=stamp(moment),
                until=stamp(moment + datetime.timedelta(hours=hours)))}
        self.write(change, f"claim {slug}")
        record = self.problem(slug, key)
        return self.files[self.claim_path(record)] if record else None

    def release(self, slug, outcome, key=None):
        """End this lab's claim. The outcome is a lead for other labs, never a status in their ledger."""
        if outcome not in STATUSES:
            raise ValueError("Unknown outcome. Use one of " + ", ".join(sorted(STATUSES)))

        def change(self):
            record = self.problem(slug, key)
            path = record and self.claim_path(record)
            entry = self.files.get(path)
            if not entry or entry.get("lab") != self.lab or entry.get("outcome"):
                return {}
            return {path: dict(entry, outcome=outcome, released=stamp(now()))}
        return bool(self.write(change, f"release {slug} {outcome}"))

    def publish(self, records):
        """Add new problems. A record that is already shared keeps its first version unless this lab wrote it."""
        def change(self):
            changes = {}
            for record in records:
                old = self.problem(record["slug"], record["source_key"])
                if old and old["lab"] != self.lab:
                    continue
                added = old["added"] if old else stamp(now())
                path = filename("problems", (old or record)["source_key"] or record["slug"])
                changes[path] = dict(record, slug=(old or record)["slug"], lab=self.lab, added=added)
            return changes
        return self.write(change, f"publish {len(records)} problem(s)")

    def fresh(self, source):
        """Why this source does not need a sweep now, or an empty string."""
        entry = self.files.get(filename("coverage", source), {})
        if entry.get("sweeper") != self.lab and live(entry.get("sweeping_until")):
            return f"{entry.get('sweeper')} is sweeping it until {entry['sweeping_until']}"
        swept = entry.get("swept")
        if swept and now() - datetime.datetime.fromisoformat(swept) < datetime.timedelta(days=STALE_DAYS):
            return f"swept {swept[:10]}: {entry.get('scope')}"
        return ""

    def sweep(self, source, scope=None, found=0):
        """Reserve a source before scouting it, or record what was covered when scope is given."""
        if not SOURCE.fullmatch(source):
            raise ValueError("Name the source in lowercase, for example open-problem-garden")

        def change(self):
            path = filename("coverage", source)
            entry = self.files.get(path, {})
            holder = entry.get("sweeper")
            if holder != self.lab and live(entry.get("sweeping_until")):
                raise Refused(f"{source}: {self.fresh(source)}")
            if scope:
                return {path: dict(source=source, lab=self.lab, swept=stamp(now()), scope=scope, found=found)}
            if reason := self.fresh(source):
                raise Refused(f"{source}: {reason}")
            until = stamp(now() + datetime.timedelta(hours=SWEEP_HOURS))
            return {path: dict(entry, source=source, sweeper=self.lab, sweeping_until=until)}
        self.write(change, ("cover " if scope else "sweep ") + source)


def connect(root):
    """The synced catalogue for an automatic run, or None. Claims are advisory, so no run depends on them."""
    if os.environ.get("MITTY_CATALOGUE") == "off" or not (root / ".git").exists():
        return None
    shared = Catalogue(root)
    try:
        if shared.git("remote", "get-url", shared.remote).returncode or not shared.sync():
            return None
    except Offline as exc:
        warn(exc)
        return None
    return shared


def warn(exc):
    print(f"Warning: {exc}. Continuing with this checkout's own queue.", file=sys.stderr, flush=True)


def shareable(ledger, records, slugs):
    """Scouted problems by default. A problem the user typed in is shared only when named."""
    chosen, skipped = [], []
    for slug in slugs or sorted(records):
        rec = records.get(slug)
        if not rec:
            raise ValueError("Unknown problem " + slug)
        if not slugs and rec.get("discovery_file") == "catalogue":
            continue
        try:
            chosen.append(clean({**rec, "source_key": ledger.source_key(rec)}))
        except ValueError as exc:
            if slugs:
                raise
            skipped.append(str(exc))
    return chosen, skipped


def adopt(shared, ledger, records, keep=True):
    """Bring other labs' unsolved problems into the local queue, marked with where they came from."""
    known = {k for r in records.values() if (k := ledger.source_key(r))}
    added = {}
    for r in shared.problems():
        if r["slug"] in records or r["source_key"] in known or r["status"] not in FREE:
            continue
        # Another lab's verdict is not evidence here, so every adopted problem starts as a candidate.
        rec = dict(slug=r["slug"], status="CANDIDATE", N=r["N"], T=r["T"], title=r["title"].replace("|", "/"),
                   source_short=str(r["scout_record"].get("source_type", ""))[:60].replace("|", "/"),
                   discovery_file="catalogue", scout_record=r["scout_record"],
                   note=f"from the shared catalogue, added by {r['lab']}",
                   **({"source_key": r["source_key"]} if r["source_key"] else {}))
        if keep:
            ledger.upsert(dict(rec))
        added[r["slug"]] = rec
    return added


def configure(commands):
    p = commands.add_parser("catalogue", help="share problems, claims and source coverage with other labs")
    actions = p.add_subparsers(dest="action", required=True)
    actions.add_parser("init", help="create the shared branch, once per repository")
    listing = actions.add_parser("list", help="ranked shared problems that no other lab is working on")
    listing.add_argument("--all", action="store_true", help="include claimed and settled problems")
    actions.add_parser("pull", help="add shared problems to the local ledger")
    publish = actions.add_parser("publish", help="share scouted problems from the local ledger")
    publish.add_argument("slugs", nargs="*", metavar="slug")
    publish.add_argument("--dry-run", action="store_true")
    claim = actions.add_parser("claim", help="reserve a shared problem for this lab")
    claim.add_argument("slug")
    claim.add_argument("--hours", type=int, choices=range(1, 24 * 14 + 1), metavar="N", default=CLAIM_HOURS)
    release = actions.add_parser("release", help="end a claim and tell other labs the outcome")
    release.add_argument("slug")
    release.add_argument("outcome")
    actions.add_parser("coverage", help="which sources were swept, how far and when")
    sweep = actions.add_parser("sweep", help="reserve a source before scouting it")
    sweep.add_argument("source")
    cover = actions.add_parser("cover", help="record a finished sweep")
    cover.add_argument("source")
    cover.add_argument("--scope", required=True, help="what was read and how far")
    cover.add_argument("--found", type=int, default=0)


def run(args, root, ledger):
    shared = Catalogue(root)
    action = args.action
    if action == "init":
        made = shared.write(lambda s: {} if s.tip else {"README.md": README}, "Create the shared catalogue",
                            create=True)
        print("Created the catalogue branch." if made else "The catalogue branch already exists.")
        return 0
    if not shared.sync():
        raise Offline(f"No {BRANCH} branch yet. The repository owner runs mitty catalogue init once")
    records = ledger.load()
    key = ledger.source_key(records[args.slug]) if getattr(args, "slug", None) in records else None
    if action == "list":
        for r in shared.problems():
            reason = shared.busy(r)
            if args.all or not reason:
                print(f"{score(r['N'], r['T']):.2f} | {r['slug']} | N {r['N']} T {r['T']} | {reason or 'free'}")
    elif action == "pull":
        added = adopt(shared, ledger, records)
        ledger.status()
        print(f"Added {len(added)} problem(s): " + ", ".join(added) if added else "Nothing new.")
    elif action == "publish":
        chosen, skipped = shareable(ledger, records, args.slugs)
        if args.dry_run:
            print("\n".join(r["slug"] for r in chosen))
        else:
            print(f"Published {len(shared.publish(chosen))} new or changed problem(s).")
        if skipped:
            print(f"Left out {len(skipped)} record(s) without a sourced statement, score or shared status.")
    elif action == "claim":
        entry = shared.claim(args.slug, key, args.hours)
        print(f"Claimed {args.slug} until {entry['until']}." if entry
              else f"{args.slug} is not in the catalogue, so there is nothing to claim.")
    elif action == "release":
        print("Released." if shared.release(args.slug, args.outcome, key) else "This lab holds no claim on it.")
    elif action == "coverage":
        for path in sorted(shared.folder("coverage")):
            entry = shared.files[path]
            print(f"{entry.get('source')} | {shared.fresh(entry.get('source')) or 'due for a sweep'}")
    elif action == "sweep":
        shared.sweep(args.source)
        print(f"Reserved {args.source} for {SWEEP_HOURS} hours. Record the result with mitty catalogue cover.")
    elif action == "cover":
        shared.sweep(args.source, args.scope, args.found)
        print(f"Recorded the sweep of {args.source}.")
    return 0
