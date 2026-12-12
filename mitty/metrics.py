"""Token accounting and historical baselines. No model calls."""
import json
from collections import Counter

from .budget import account_usage, total, DEFAULT_DAILY, now, STARTUP


def costs(db, slug=None):
    day = now().date().isoformat()
    daily = db.execute("SELECT ceiling FROM daily WHERE day=?", (day,)).fetchone()
    amounts = [total(row) for row in db.execute("SELECT * FROM calls WHERE substr(started,1,10)=?", (day,))]
    print(f"UTC {day} research usage {sum(v or 0 for v in amounts)}/{daily[0] if daily else DEFAULT_DAILY}, "
          f"{amounts.count(None)} unknown")
    print("problem | stage | input (cached) | output (reasoning) | total | outcome")
    amounts = []
    for row in db.execute("SELECT * FROM calls WHERE ? IS NULL OR slug=? ORDER BY rowid", (slug, slug)):
        amount = total(row)
        amounts.append(amount)
        result = json.loads(row["answer"])["verdict"] if row["answer"] else row["error"] or "interrupted"
        print(f"{row['slug']} | {row['stage']} | {row['input']} ({row['cached']}) | "
              f"{row['output']} ({row['reasoning']}) | {amount if amount is not None else '?'} | {result}")
    print(f"Recorded total {sum(n or 0 for n in amounts)}, unknown turns {amounts.count(None)}")


def status(db, records, slug=None):
    jobs = {r["slug"]: r for r in db.execute("SELECT jobs.*,ceiling FROM jobs "
                                              "JOIN accounts ON jobs.account=accounts.id")}
    for key, rec in records.items():
        if slug and key != slug:
            continue
        job = jobs.get(key)
        if not slug and not job and rec["status"] not in ("OPEN", "CANDIDATE", "UNVERIFIED"):
            continue
        info = ""
        if job:
            spent, unknown = account_usage(db, job["account"])
            info = (f" | account {job['account'][:8]} {spent}/{job['ceiling']} tokens, "
                    f"{job['ceiling']-spent} left, {unknown} unknown | {job['phase']} {job['note']}")
        print(f"{key} | {rec['status']}{info}")


def baseline(ledger):
    names = ("cclp-ads5-reverse-isoperimetric-abq-negative", "kerr-newman-polar-view-size-inequalities")
    counts = {slug: Counter() for slug in names}
    done = set()
    with open(ledger.LEDGER) as history:
        for line in history:
            row = json.loads(line)
            slug = row["slug"]
            if slug not in counts or slug in done:
                continue
            if row.get("status") in ("SOLVED_INFORMAL", "SOLVED_FORMAL"):
                done.add(slug)
            if "agent" not in row or row.get("shadow") or row.get("call_id"):
                continue
            stage = row.get("pass", "")
            if row["agent"] == "formalizer" or stage == "target-review":
                category = "target"
            elif stage == "exploratory":
                category = "exploration"
            elif "writeup" in stage:
                category = "writing"
            elif row["agent"] in ("verifier", "lit-checker") or stage == "confirm-cas":
                category = "checks"
            else:
                category = "solving"
            counts[slug][category] += ledger.tokens(row)
    return counts


def benchmark(db, ledger, records):
    print(f"CLI smoke observation {STARTUP} tokens for OK. A single such turn exceeds the 100x paper target. "
          "Planning estimates per stage are in plugin/models.json.")
    print("Historical recorded dispatches through first solved status (mixed workflows, no retrospective probes)")
    for slug, stages in baseline(ledger).items():
        if not stages:
            continue
        print(slug, dict(stages), "total", sum(stages.values()))
        if slug.startswith("cclp"):
            paper = sum(stages[k] for k in ("solving", "checks", "writing"))
            print(f"CCLP paper stages {paper}, 100x target <= {paper//100} tokens")
    print("Codex paper campaigns (all attempted work including rejected and paused jobs, excluding Lean)")
    for origin in ("fresh", "existing"):
        jobs = list(db.execute("SELECT * FROM jobs WHERE origin=?", (origin,)))
        solved = rejected = spent = rejection_cost = unknown = 0
        for job in jobs:
            rows = db.execute("SELECT * FROM calls WHERE slug=? AND stage!='lean'", (job["slug"],))
            values = [total(r) for r in rows]
            unknown += values.count(None)
            cost = sum(v or 0 for v in values)
            spent += cost
            rec = records.get(job["slug"], {})
            if rec.get("paper_hash") and rec.get("status") in ("SOLVED_INFORMAL", "SOLVED_FORMAL"):
                solved += 1
            if rec.get("status") in ("KNOWN_RESULT", "ALREADY_SOLVED", "REJECTED"):
                rejected += 1
                rejection_cost += cost
        print(f"{origin}: {solved}/{len(jobs)} full results, {spent} recorded tokens, {unknown} unknown, "
              f"tokens/result {spent/solved if solved and not unknown else 'n/a'}, "
              f"tokens/rejection {rejection_cost/rejected if rejected and not unknown else 'n/a'}")
