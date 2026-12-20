"""Review the entropy paper and attempt the two original Lean claims. Offline unless --live."""

import argparse
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

from mitty import budget, publication, research, tasks, workflow
from mitty.pipeline import Pipeline, save, write_json
from . import targets, verify


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def prepare(root, ledger, key, tex):
    slug = targets.SLUGS[key]
    problem = root / "problems" / slug
    if problem.resolve() != problem:
        raise ValueError(f"Unexpected problem path: {problem}")
    rec = ledger.load()[slug]
    if rec["status"] not in {"CANDIDATE", "UNVERIFIED", "KNOWN_RESULT", "SOLVED_INFORMAL", "SOLVED_FORMAL"}:
        raise ValueError(f"{slug}: inspect existing status {rec['status']} before retrying")
    for file in (problem / "workers/candidate.tex", problem / "writeup.tex"):
        if file.exists() and file.read_text() != tex:
            raise ValueError(f"Existing {file} differs from draft.tex. Reconcile before retrying.")
    raw = workflow.statement(problem, rec)
    target = targets.propose(key, workflow.script(root, "statement_view").original(raw))
    with tempfile.TemporaryDirectory() as tmp:
        fp = targets.check_elaboration(Path(tmp), target)
    print(f"{slug} | {rec['status']} | proposed target {fp}", flush=True)
    return raw, target, fp


def review_target(pipe, store, target, fp):
    if store.execute("SELECT 1 FROM targets WHERE id=?", (pipe.slug,)).fetchone():
        # An existing approval can only be reused for this precise statement and environment.
        research.current(store, pipe.slug, fp)
        return
    directory = pipe.problem / "lean/workers"
    write_json(directory / "target.json", target)
    result = pipe.ask("lean-fidelity", {"target": target, "fingerprint": fp}, web=True)
    if result["verdict"] != "MATCHES" or result["fingerprint"] != fp:
        raise budget.Paused("Lean target not approved. Inspect workers/lean-fidelity.json.")
    review = dict(result, reviewer=f"Independent target review {pipe.last_call}",
                  decision="approved", call_id=pipe.last_call)
    write_json(directory / "target-review.json", review)
    research.freeze(store, target, review)


def run_live(root, ledger, plans, tex, args):
    invocation = budget.Invocation(7 * len(plans), args.daily_budget, args.budget,
                                   no_budget=getattr(args, "no_budget", False))
    ready = []
    complete = True
    with closing(budget.open_store(root / ".mitty/codex.sqlite3")) as db, \
            closing(sqlite3.connect(root / ".mitty/research.sqlite3")) as store:
        research.initialize(store)
        # Review both claims before attempting Lean, so a stalled translation
        # cannot prevent the second paper review.
        for raw, target, fp in plans:
            slug = target["id"]
            status = ledger.load()[slug]["status"]
            if status == "KNOWN_RESULT":
                print(f"{slug} | KNOWN_RESULT | retaining the novelty decision, skipping live work")
                complete = False
                continue
            if status == "SOLVED_FORMAL":
                research.current(store, slug, fp)
                continue
            controller = budget.Budget(db, slug, args.budget, invocation=invocation)
            statement = root / "problems" / slug / "statement.md"
            if not statement.exists():
                save(statement, raw)
            if statement.read_text() != raw:
                raise ValueError(f"{slug}: statement changed during preflight")
            pipe = Pipeline(ledger, controller, target["original"])
            if pipe.record["status"] != "SOLVED_INFORMAL":
                try:
                    status = pipe.verify(tex)
                except subprocess.TimeoutExpired as exc:
                    controller.progress("paused", f"Review timed out after {exc.timeout}s")
                    complete = False
                    continue
                if status != "SOLVED_INFORMAL":
                    complete = False
                    print(f"{slug} | {status} | skipping Lean")
                    continue
            ready.append((controller, target, fp))
        for controller, target, fp in ready:
            # A pipeline captures the ledger state at construction. Reload the
            # successful paper evidence before entering the formalization stage.
            pipe = Pipeline(ledger, controller, target["original"])
            if pipe.record["status"] != "SOLVED_INFORMAL":
                raise ValueError(f"{pipe.slug}: paper evidence changed")
            try:
                review_target(pipe, store, target, fp)
                print(pipe.slug, pipe.formalize(), flush=True)
            except (ValueError, OSError, subprocess.SubprocessError) as exc:
                pipe.budget.progress("paused", str(exc)[:300])
                complete = False
                if invocation.suspended:
                    break
    return 0 if complete else 2


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--claim", choices=["both", *targets.SLUGS], default="both")
    parser.add_argument("--budget", type=workflow.positive,
                        help="absolute account and problem ceiling per claim")
    parser.add_argument("--daily-budget", type=workflow.positive,
                        help="checkout-wide token ceiling for the current UTC day")
    parser.add_argument("--no-budget", action="store_true", help="ignore saved token ceilings for this invocation")
    parser.add_argument("--live", action="store_true", help="authorize metered reviews and Lean attempts")
    args = parser.parse_args(argv)
    if args.no_budget and (args.budget or args.daily_budget):
        parser.error("--no-budget cannot be combined with token ceilings")
    keys = targets.SLUGS if args.claim == "both" else [args.claim]
    tex = (HERE / "draft.tex").read_text()
    verify.emd()
    verify.kerr()
    publication.compile_tex(tex)
    ledger = workflow.script(ROOT, "ledger")
    limits = ("Uncapped" if args.no_budget else
              f"Daily ceiling {args.daily_budget or 'if saved'}, per claim {args.budget or 'if saved'}")
    print(f"{limits}. Up to {len(tasks.REVIEWS)} paper checks, one target review and one Lean turn per claim.")
    if not args.live:
        for key in keys:
            prepare(ROOT, ledger, key, tex)
        print("Preflight only. No workers, budget changes or target approvals.")
        return 0
    (ROOT / ".mitty").mkdir(exist_ok=True)
    with workflow.lock(ROOT):
        plans = [prepare(ROOT, ledger, key, tex) for key in keys]
        try:
            return run_live(ROOT, ledger, plans, tex, args)
        finally:
            ledger.status()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, sqlite3.Error, subprocess.SubprocessError) as error:
        sys.exit(f"Stopped: {error}")
