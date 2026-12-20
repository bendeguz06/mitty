"""Model-free research preparation and retrieval from the checkout's evidence."""
import json
import os
import re
import sqlite3
from contextlib import closing
import subprocess
import sys
from pathlib import Path

from . import algebra
from .kernel import digest


def terms(text):
    return set(re.findall(r"[a-z]{4,}", text.lower())) - {
        "this", "that", "with", "from", "which", "have", "show", "bound", "problem", "statement",
        "frac", "left", "right", "arxiv", "https", "over", "sqrt", "math", "then", "where", "case"}


def priority(root, record, prefer_prepared=False):
    """N x T plus a small bonus for sourced numerical claims. Demo reductions only count on request."""
    score = record.get("N", 0) * record.get("T", 0)
    scout = record.get("scout_record", {})
    if prefer_prepared and (root / "examples/algebra" / (record["slug"] + ".json")).is_file():
        score += 1
    if scout.get("source") and re.search(r"numer|plot|inequal|analyt", str(scout.get("statement")), re.I):
        score += .1
    return round(score, 4)


def related(root, records, slug, text):
    query = terms(slug + " " + text)
    hits = []
    for other, r in records.items():
        if other == slug or r.get("status") not in {
                "SOLVED_FORMAL", "SOLVED_INFORMAL", "PARTIAL", "STALLED", "KNOWN_RESULT", "ALREADY_SOLVED"}:
            continue
        summary = r.get("result_summary") or r.get("citation") or (r.get("history") or [{}])[-1].get("note", "")
        keywords = terms(other + " " + str(summary))
        overlap = query & keywords
        if len(overlap) < 2 or not overlap & terms(other):
            continue
        directory = root / "problems" / other
        paths = [path for path in ("lemmas.md", "compute/report.md", "lit_check.md", "writeup.tex",
                                   "workers/explore.json", "workers/rounds.json") if (directory / path).is_file()]
        hits.append({"slug": other, "status": r["status"], "shared": sorted(overlap)[:10],
                     "score": len(overlap) / max(1, len(keywords))**.5,
                     "summary": str(summary)[:460], "evidence": paths})
    return sorted(hits, key=lambda item: (-item["score"], item["slug"]))[:3]


def lemma_hints(root, slug, text):
    """Retrieve small historical hints, leaving premise acceptance to research.verify."""
    store = root / ".mitty/research.sqlite3"
    if not store.is_file():
        return []
    query = terms(slug + " " + text)
    with closing(sqlite3.connect(store.as_uri() + "?mode=ro", uri=True)) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE name='declarations'").fetchone():
            return []
        hits = []
        for fp, raw in db.execute("SELECT fingerprint,record FROM targets JOIN declarations USING(fingerprint)"):
            rec = json.loads(raw)
            if rec["problem"] == slug or rec["problem"] == rec["id"]:
                continue
            overlap = query & terms(rec["id"] + " " + rec["original"])
            if len(overlap) >= 2 and overlap & terms(rec["problem"]):
                hits.append({"id": rec["id"], "fingerprint": fp, "shared": sorted(overlap),
                             "description": rec["original"][:350]})
        return sorted(hits, key=lambda h: (-len(h["shared"]), h["id"]))[:3]


def read_goals(root, problem, text, rec, override=None):
    if override:
        data = json.loads(override.read_text())
        if isinstance(data, list):
            return {"goals": data}
        if not isinstance(data, dict) or "goals" not in data:
            raise ValueError("Expected a JSON array or an object containing goals")
        return data
    saved = root / ".mitty/local" / problem.name / "input.json"
    if saved.exists():
        data = json.loads(saved.read_text())
        if data["hash"] == digest(text):
            return data["spec"]
    example = root / "examples/algebra" / (problem.name + ".json")
    if example.is_file():
        data = json.loads(example.read_text())
        source = rec.get("scout_record", {}).get("statement", "")
        if source and digest(source) == data["statement_hash"] and source.strip() in text:
            return data
    # Parse only explicit single-line claims, never guess the domain of a TeX problem.
    match = re.fullmatch(r"([^=<>\n]+)(>=|=)([^=<>\n]+)", text.strip())
    if match:
        lhs, relation, rhs = match.groups()
        return {"goals": [{"lhs": lhs, "relation": relation, "rhs": rhs}]}
    return {"goals": []}


def experiments(db, root, goals):
    if not isinstance(goals, list) or len(goals) > 16:
        raise ValueError("Supply up to 16 algebra goals")
    if not goals:
        return []
    version = [Path(algebra.__file__).read_text(), Path(algebra.__file__).with_name("identities.py").read_text()]
    key = digest([version, goals])
    db.execute("CREATE TABLE IF NOT EXISTS experiments(key TEXT PRIMARY KEY, evidence TEXT NOT NULL)")
    row = db.execute("SELECT evidence FROM experiments WHERE key=?", (key,)).fetchone()
    if row:
        return json.loads(row[0])
    python = root / ".venv/bin/python"
    # Run from the checkout so relative paths and the module search path never depend on the caller's cwd.
    package = str(Path(algebra.__file__).resolve().parents[1])
    env = {**os.environ, "PYTHONPATH": os.pathsep.join(filter(None, [package, os.environ.get("PYTHONPATH")]))}
    proc = subprocess.run([str(python if python.exists() else sys.executable), "-m", "mitty.algebra"],
                          text=True, input=json.dumps(goals), capture_output=True, timeout=20,
                          cwd=root, env=env)
    if proc.returncode:
        raise ValueError("Local algebra failed. Check SymPy and simplify the goals. " + proc.stderr[-350:])
    results = json.loads(proc.stdout)
    with db:
        db.execute("INSERT OR REPLACE INTO experiments VALUES (?,?)", (key, proc.stdout))
    return results


def prepare(db, root, records, problem, text, override=None):
    slug = problem.name
    rec = records.get(slug, {})
    spec = read_goals(root, problem, text, rec, override)
    checks = experiments(db, root, spec["goals"])
    matches = related(root, records, slug, text)
    lemmas = lemma_hints(root, slug, text)
    directory = root / ".mitty/local" / slug
    directory.mkdir(parents=True, exist_ok=True)
    if override:
        (directory / "input.json").write_text(json.dumps({"hash": digest(text), "spec": spec}))
    report = {"slug": slug, "status": "UNVERIFIED", "input_hash": digest(text),
              "argument": spec.get("argument", ""), "checks": checks, "related": matches, "lemmas": lemmas,
              "source": rec.get("scout_record", {}).get("source", "")}
    (directory / "report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n")
    (directory / "goals.json").write_text(json.dumps(spec["goals"], indent=2) + "\n")
    summary = [f"# {slug}", "UNVERIFIED · local exploration · zero worker tokens",
               str(report["source"]), str(report["argument"]), "## Algebra"]
    for i, item in enumerate(checks, 1):
        goal = item["goal"]
        name = goal.get("name", f"Goal {i}") if isinstance(goal, dict) else f"Goal {i}"
        summary.append(f"**{name}** — {item['result']}\n\n```json\n{json.dumps(item, ensure_ascii=False)}\n```")
    if not checks:
        summary.append("No machine-readable reduction. Supply --algebra FILE to test a precise claim.")
    summary.append("## Related evidence")
    for hit in matches:
        summary.append(f"- {hit['slug']} ({hit['status']}) — {hit['summary']} See " + ", ".join(hit["evidence"]))
    if lemmas:
        summary.append("## Historical Lean hints · check hypotheses before reuse")
        for hit in lemmas:
            summary.append(f"- `{hit['id']}` — {hit['description']} (fingerprint `{hit['fingerprint']}`)")
    (directory / "report.md").write_text("\n\n".join(summary) + "\n")
    passed = sum(r["result"] == "certified reduction" for r in checks)
    result = f"{passed}/{len(checks)} reductions certified" if checks else "no encoded algebra"
    print(f"{slug} | local | {result} | {len(matches)} related records"
          f" | 0 model tokens | {directory / 'report.md'}")
    return report


def brief(report):
    """Send only useful reductions and short, attributed hints to a solver."""
    out = {}
    if report["checks"]:
        out["reductions"] = [{k: v for k, v in r.items() if k in {"goal","result","point","value","requires"}}
                             for r in report["checks"]]
        out["argument_to_check"] = report["argument"]
    if report["related"]:
        out["related_hints_only"] = [[h["slug"], h["status"], h["summary"][:260]] for h in report["related"][:2]]
    if report["lemmas"]:
        out["historical_lemma_hint"] = report["lemmas"][0]["description"]
    while out:
        packet = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
        if len(packet) <= 3000:
            return packet
        out.popitem()
    return ""


def programme(root, reports):
    if not reports:
        return
    lines = ["# Local research programme", "These reductions and links still require source and proof review."]
    for report in reports:
        lines.append(f"## [{report['slug']}]({report['slug']}/report.md)")
        lines.append(str(report["source"]))
        lines.append(report["argument"] or "No prepared analytical argument.")
        for item in report["checks"]:
            goal = item["goal"]
            name = goal.get("name", "Expression") if isinstance(goal, dict) else "Unsupported goal"
            lines.append(f"- {name} — {item['result']} ({item.get('certificate', {}).get('method', 'inspect report')})")
    path = root / ".mitty/local/programme.md"
    path.write_text("\n\n".join(lines) + "\n")
    print(f"Programme: {path}")
