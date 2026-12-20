"""Check that published worker judgments belong to this exact manuscript."""
import json

from .kernel import digest
from .tasks import REVIEWS


def check_paper(problem, record):
    if not record.get("paper_hash"):
        return  # older evidence has its own historical ledger checks
    source = (problem / "statement.md").read_text()
    tex = (problem / "writeup.tex").read_text()
    if digest([source, tex]) != record["paper_hash"]:
        raise ValueError("Statement or manuscript changed since review")
    history = {d["call_id"]: d for d in record.get("dispatches", []) if d.get("call_id") and not d.get("shadow")}
    ids = set()
    for stage in REVIEWS:
        review = json.loads((problem / "workers" / f"{stage}.json").read_text())
        call = review["call_id"]
        entry = history.get(call, {})
        expected = {"fidelity": "MATCHES" if record["settles_original"] else "PARTIAL",
                    "recheck": "NOVEL"}.get(stage, "CORRECT")
        if (call in ids or entry.get("pass") != stage or review["verdict"] != expected
                or entry.get("verdict") != expected or digest(review) != record["reviews"][stage]):
            raise ValueError("Missing or mismatched review for " + stage)
        ids.add(call)
    if digest((problem / "verification-workers.md").read_text()) != record["report_hash"]:
        raise ValueError("Verification report changed since review")
