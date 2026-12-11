"""Persistent research accounts. An interrupted turn blocks its entire account."""
import json
import sqlite3
import uuid
from datetime import datetime, timezone

from . import codex
from .kernel import digest


class Paused(ValueError):
    """Preserve progress and return control without scheduling another turn."""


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


def estimate(prompt, schema, web):
    # Leave space for CLI scaffolding and generation, then calibrate from real turns.
    size = len(prompt.encode()) + len(json.dumps(schema))
    return 1000 + (size + 2) // 3 + (1500 if web else 0)


class Budget:
    def __init__(self, db, slug, ceiling=None, account=None, origin="existing", model=None):
        self.db, self.slug, self.model = db, slug, model
        self.authenticated = False
        job = db.execute("SELECT * FROM jobs WHERE slug=?", (slug,)).fetchone()
        self.account = job["account"] if job else account or uuid.uuid4().hex
        with db:
            if not job:
                if not account and ceiling is None:
                    raise Paused("Set --budget TOKENS to start a new research account.")
                if not account:
                    db.execute("INSERT INTO accounts VALUES (?,?)", (self.account, ceiling))
                db.execute("INSERT INTO jobs VALUES (?,?,'start','',?)", (slug, self.account, origin))
            if ceiling is not None:
                db.execute("UPDATE accounts SET ceiling=? WHERE id=?", (ceiling, self.account))
        self.limit = db.execute("SELECT ceiling FROM accounts WHERE id=?", (self.account,)).fetchone()[0]

    def progress(self, phase, note=""):
        with self.db:
            self.db.execute("UPDATE jobs SET phase=?, note=? WHERE slug=?", (phase, note, self.slug))
        spent, unknown = account_usage(self.db, self.account)
        print(f"{self.slug} | {spent}/{self.limit} tokens | {self.limit-spent} remaining"
              + (f" | {unknown} unknown" if unknown else "") + f" | {phase} {note}", flush=True)

    def reconcile(self, amount):
        with self.db:
            row = self.db.execute("SELECT id FROM calls WHERE slug=? AND input IS NULL "
                                  "AND adjusted IS NULL", (self.slug,)).fetchone()
            if not row:
                raise ValueError("No unresolved turn for this slug")
            self.db.execute("UPDATE calls SET adjusted=?,error='manually accounted' WHERE id=?",
                            (amount, row["id"]))

    def ask(self, stage, prompt, schema, validate, *, web=False, effort="high", reserve=0):
        key = digest([prompt, schema, web, effort])
        row = self.db.execute("SELECT * FROM calls WHERE slug=? AND stage=? AND key=? "
                              "AND answer IS NOT NULL ORDER BY rowid DESC LIMIT 1",
                              (self.slug, stage, key)).fetchone()
        if row and (not web or (now() - datetime.fromisoformat(row["started"])).days < 30):
            return row["id"], json.loads(row["answer"])
        spent, unknown = account_usage(self.db, self.account)
        prior = self.db.execute("SELECT max(input+output) FROM calls WHERE stage=? AND model=?",
                                (stage, self.model or "codex-default")).fetchone()[0]
        need = max(estimate(prompt, schema, web), prior or 0)
        self.progress(stage, f"estimate {need}, reserve {reserve}")
        if unknown:
            raise Paused("Unmetered or interrupted turn. Inspect mitty cost and use --account-unknown TOKENS.")
        if spent + need + reserve > self.limit:
            raise Paused(f"Next {stage} needs an estimated total ceiling of {spent+need+reserve}. "
                         f"Resume with mitty resume {self.slug} --budget TOTAL.")
        if not self.authenticated:
            codex.check_login()
            self.authenticated = True
        call = uuid.uuid4().hex
        with self.db:
            self.db.execute("INSERT INTO calls(id,slug,stage,key,model,estimate,started) "
                            "VALUES (?,?,?,?,?,?,?)", (call, self.slug, stage, key,
                                                     self.model or "codex-default", need, now().isoformat()))
        result = codex.execute(prompt, schema=schema, model=self.model, effort=effort, web=web)
        if not result.usage:
            raise Paused((result.error or "No usage") + ". Turn remains unmetered.")
        u = result.usage
        with self.db:
            self.db.execute("UPDATE calls SET input=?,output=?,cached=?,reasoning=? WHERE id=?",
                            (u["input_tokens"], u["output_tokens"], u["cached_input_tokens"],
                             u["reasoning_output_tokens"], call))
        try:
            if result.error:
                raise ValueError(result.error)
            if web and not result.searched:
                raise ValueError("No completed web search recorded by Codex")
            answer = json.loads(result.text)
            validate(answer)
        except (ValueError, TypeError, KeyError) as exc:
            with self.db:
                self.db.execute("UPDATE calls SET error=? WHERE id=?", (str(exc), call))
            raise Paused(f"{stage} failed: {exc}") from exc
        with self.db:
            self.db.execute("UPDATE calls SET answer=? WHERE id=?", (result.text, call))
        return call, answer
