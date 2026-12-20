"""Persistent usage records with opt-in token ceilings."""
import json
import re
import sqlite3
import uuid
from dataclasses import dataclass
from datetime import datetime, timezone

from . import tasks
from .kernel import digest
from .providers import BACKENDS


# Measured in a real Codex CLI turn with a two-character answer (10,141 in, 15 out).
# It is only the legacy fallback for a stage missing from mitty/models.json "estimates":
# a real research turn costs far more, so per-stage baselines live in that table.
STARTUP = 10_156
PUBLICATION = ("screen", "solve-bare-1", "critic-bare", "fidelity", "recheck", "review-1", "review-2", "review-3")


@dataclass
class Invocation:
    remaining: int
    daily: int | None = None
    problem: int | None = None
    suspended: bool = False
    no_budget: bool = False


class Paused(ValueError):
    """Preserve progress and return control without scheduling another turn."""


class Limited(Paused):
    """The subscription behind this turn is used up. Another backend may take the same turn."""


def open_store(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.executescript("""
    CREATE TABLE IF NOT EXISTS accounts(id TEXT PRIMARY KEY, ceiling INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS jobs(
        slug TEXT PRIMARY KEY, account TEXT NOT NULL, phase TEXT NOT NULL, note TEXT NOT NULL,
        origin TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS calls(
        id TEXT PRIMARY KEY, slug TEXT NOT NULL, stage TEXT NOT NULL, key TEXT NOT NULL,
        model TEXT NOT NULL, estimate INTEGER NOT NULL, started TEXT NOT NULL,
        input INTEGER, output INTEGER, cached INTEGER, reasoning INTEGER, adjusted INTEGER,
        answer TEXT, error TEXT);
    CREATE TABLE IF NOT EXISTS daily(day TEXT PRIMARY KEY, ceiling INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS problem_limits(slug TEXT PRIMARY KEY, ceiling INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS sessions(call_id TEXT PRIMARY KEY, thread TEXT NOT NULL);
    CREATE INDEX IF NOT EXISTS by_input ON calls(slug,stage,key);
    """)
    return db


def now():
    return datetime.now(timezone.utc)


def total(row):
    # Cached input and reasoning are subsets, never extra charges.
    return row["adjusted"] if row["adjusted"] is not None else (
        row["input"] + row["output"] if row["input"] is not None else None)


def account_usage(db, account):
    rows = db.execute("SELECT calls.* FROM calls JOIN jobs USING(slug) WHERE account=?", (account,))
    amounts = [total(r) for r in rows]
    return sum(n or 0 for n in amounts), amounts.count(None)


def usage_label(spent, ceiling):
    if not ceiling:
        return f"{spent} tokens, uncapped"
    return f"{spent}/{ceiling} tokens, {ceiling-spent} left"


def baseline(stage, web, table):
    """Per-stage planning baseline from the estimates table, or the legacy smoke-based fallback."""
    table = table or {}
    base = table.get(stage) if stage else None
    if base is None and stage:
        base = table.get(stage.split("-")[0])
    if base is None:
        base = STARTUP + 1000 + (1500 if web else 0)
    if web and table.get("web"):
        base = max(base, table["web"])
    return base


def estimate(prompt, schema, web, stage=None, table=None):
    # A conservative baseline for scaffolding, search and generation, plus prompt and schema bytes.
    # An observed higher cost for the same stage and model overrides this in Budget.ask.
    size = len(prompt.encode()) + len(json.dumps(schema))
    return baseline(stage, web, table) + (size + 2) // 3


def solve_reserve():
    """Tokens an escalated solving round keeps back for verification."""
    return 5 * STARTUP


def minimum_publication(statement, table=None):
    """Smallest ceiling under which a publication run can reach its last review on estimates alone.

    Assumes the bare round succeeds on the shortest possible contexts, so real runs need more."""
    cited = bool(re.search(r"https?://|arxiv|doi:", statement, re.I))
    context = {"original": statement}
    need = 0
    for stage in PUBLICATION:
        web = stage in ("screen", "recheck") or (stage == "fidelity" and cited)
        prompt, schema, _ = tasks.contract(stage, context)
        need += estimate(prompt, schema, web, stage, table)
    return need


class Budget:
    def __init__(self, db, slug, ceiling=None, account=None, origin="existing", model=None, invocation=None,
                 backend="codex"):
        self.db, self.slug, self.model = db, slug, model
        self.order = backend.split(",")  # whoever is working now comes first
        self.backend = self.order[0]  # the one --model is meant for
        self.estimates = {}
        self.authenticated = set()
        self.invocation = invocation or Invocation(8)
        if self.invocation.no_budget and any((ceiling, self.invocation.daily, self.invocation.problem)):
            raise ValueError("--no-budget cannot be combined with token ceilings")
        job = db.execute("SELECT * FROM jobs WHERE slug=?", (slug,)).fetchone()
        self.account = job["account"] if job else account or uuid.uuid4().hex
        with db:
            if not job:
                if not account:
                    # The original schema requires an integer. CLI ceilings are strictly positive.
                    db.execute("INSERT INTO accounts VALUES (?,?)", (self.account, ceiling or 0))
                db.execute("INSERT INTO jobs VALUES (?,?,'start','',?)", (slug, self.account, origin))
            if self.invocation.daily is not None:
                db.execute("INSERT OR REPLACE INTO daily VALUES (?,?)",
                           (now().date().isoformat(), self.invocation.daily))
            if self.invocation.problem is not None:
                db.execute("INSERT OR REPLACE INTO problem_limits VALUES (?,?)", (slug, self.invocation.problem))
            if ceiling is not None:
                db.execute("UPDATE accounts SET ceiling=? WHERE id=?", (ceiling, self.account))
        saved = db.execute("SELECT ceiling FROM accounts WHERE id=?", (self.account,)).fetchone()[0]
        self.limit = None if self.invocation.no_budget else saved or None

    def progress(self, phase, note=""):
        with self.db:
            self.db.execute("UPDATE jobs SET phase=?, note=? WHERE slug=?", (phase, note, self.slug))
        spent, unknown = account_usage(self.db, self.account)
        print(f"{self.slug} | {usage_label(spent, self.limit)}"
              + (f" | {unknown} unknown" if unknown else "") + f" | {phase} {note}", flush=True)

    def reconcile(self, amount):
        with self.db:
            row = self.db.execute("SELECT id FROM calls WHERE slug=? AND input IS NULL "
                                  "AND adjusted IS NULL", (self.slug,)).fetchone()
            if not row:
                raise ValueError("No unresolved turn for this slug")
            self.db.execute("UPDATE calls SET adjusted=?,error='manually accounted' WHERE id=?",
                            (amount, row["id"]))

    def guard(self, need):
        if self.invocation.suspended:
            raise Paused("Actual usage exceeded the prior estimate. Review mitty cost before resuming.")
        if self.invocation.remaining <= 0:
            raise Paused("Reached --max-calls for this invocation.")
        if self.invocation.no_budget:
            return False
        day = now().date().isoformat()
        row = self.db.execute("SELECT ceiling FROM daily WHERE day=?", (day,)).fetchone()
        problem = self.db.execute("SELECT ceiling FROM problem_limits WHERE slug=?", (self.slug,)).fetchone()
        for label, cap, condition, param in (
                ("daily", row[0] if row else None, "substr(started,1,10)=?", day),
                ("problem", problem[0] if problem else None, "slug=?", self.slug)):
            if cap is None:
                continue
            amounts = [total(r) for r in self.db.execute("SELECT * FROM calls WHERE " + condition, (param,))]
            if None in amounts:
                raise Paused("Unmetered turn. Reconcile the affected job before continuing.")
            if sum(amounts)+need > cap:
                raise Paused(f"Estimated usage exceeds {label} ceiling {cap} (spent {sum(amounts)}).")
        return bool(self.limit or row or problem)

    def saved(self, stage, prompt, schema, *, web=False, effort="high", thread=None, model=None):
        """Return the cache key of a turn and its finished answer, if there is one."""
        fields = [prompt, schema, web, effort]
        if thread:
            fields.append(thread)
        if stage in tasks.REVIEWS and model:
            # A different reviewer model is a different judgment. Without one, keep legacy keys.
            fields.append({"model": model})
        key = digest(fields)
        row = self.db.execute("SELECT * FROM calls WHERE slug=? AND stage=? AND key=? "
                              "AND answer IS NOT NULL ORDER BY rowid DESC LIMIT 1",
                              (self.slug, stage, key)).fetchone()
        if row and web and (now() - datetime.fromisoformat(row["started"])).days >= 30:
            row = None
        return key, row

    def ask(self, stage, prompt, schema, validate, *, web=False, effort="high", reserve=0,
            persistent=False, thread=None, model=None, backend=None):
        backend = backend or self.backend
        model = model or (self.model if backend == self.backend else None)
        key, row = self.saved(stage, prompt, schema, web=web, effort=effort, thread=thread, model=model)
        if row:
            return row["id"], json.loads(row["answer"])
        spent, unknown = account_usage(self.db, self.account)
        prior = self.db.execute("SELECT max(input+output) FROM calls WHERE stage=? AND model=?",
                                (stage, model or backend + "-default")).fetchone()[0]
        need = max(estimate(prompt, schema, web, stage, self.estimates), prior or 0)
        self.progress(stage, f"estimate {need}, reserve {reserve}")
        if self.limit is not None and unknown:
            raise Paused("Unmetered or interrupted turn. Inspect mitty cost and use --account-unknown TOKENS.")
        if self.limit is not None and spent + need + reserve > self.limit:
            raise Paused(f"Next {stage} needs an estimated total ceiling of {spent+need+reserve}. "
                         f"Repeat your live mode with --budget TOTAL for {self.slug}.")
        capped = self.guard(need + reserve)
        for name in dict.fromkeys([backend, *self.order]):  # find a missing login now, not at the limit
            if name not in self.authenticated:
                BACKENDS[name].check_login()
                self.authenticated.add(name)
        call = uuid.uuid4().hex
        with self.db:
            self.db.execute("INSERT INTO calls(id,slug,stage,key,model,estimate,started) "
                            "VALUES (?,?,?,?,?,?,?)", (call, self.slug, stage, key,
                                                     model or backend + "-default", need, now().isoformat()))
        self.invocation.remaining -= 1
        # High-effort proofs and full-text searches take many minutes. This only stops a hung worker.
        result = BACKENDS[backend].execute(prompt, schema=schema, model=model, effort=effort, web=web,
                                           persistent=persistent, thread=thread,
                                           timeout=1800)
        if result.limited:
            self.invocation.remaining += 1
        if result.limited and not result.usage:
            # It worked for a while and broke off without counts. Charge the estimate so ceilings still hold.
            with self.db:
                self.db.execute("UPDATE calls SET adjusted=?,error=? WHERE id=?",
                                (need, result.error + " (counted at the estimate)", call))
            raise Limited(result.error)
        if not result.usage:
            raise Paused((result.error or "No usage") + ". Turn remains unmetered.")
        u = result.usage
        if capped and u["input_tokens"] + u["output_tokens"] > need:
            self.invocation.suspended = True
            print("Estimate exceeded. No more turns will start in this invocation.", flush=True)
        with self.db:
            if persistent and result.thread:
                self.db.execute("INSERT INTO sessions VALUES (?,?)", (call, result.thread))
            self.db.execute("UPDATE calls SET input=?,output=?,cached=?,reasoning=? WHERE id=?",
                            (u["input_tokens"], u["output_tokens"], u["cached_input_tokens"],
                             u["reasoning_output_tokens"], call))
        try:
            if result.error:
                raise ValueError(result.error)
            if web and not result.searched:
                raise ValueError("No completed web search recorded for this turn")
            answer = json.loads(result.text)
            validate(answer)
        except (ValueError, TypeError, KeyError) as exc:
            with self.db:
                self.db.execute("UPDATE calls SET error=? WHERE id=?", (str(exc), call))
            if result.limited:
                raise Limited(result.error) from exc
            raise Paused(f"{stage} failed: {exc}") from exc
        with self.db:
            self.db.execute("UPDATE calls SET answer=? WHERE id=?", (result.text, call))
        return call, answer
