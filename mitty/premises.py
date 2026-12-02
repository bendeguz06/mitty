"""Bounded, deterministic premise selection for a frozen goal."""
import json
import re
import tempfile
from pathlib import Path

from . import kernel
from .research import current, header, paths_for, proposition


def tokens(text):
    return set(re.findall(r"[a-z0-9]+|[=≤≥<>+*∧∨→]", text.lower()))


def imported_theorems(record, query, limit):
    paths = paths_for(record["imports"])
    if not paths:
        return []
    # Search the declarations in the actual elaborated import closure.
    words = sorted(w for w in tokens(query) if w.isalnum() and len(w) > 1)
    source = header(["Lean", *record["imports"]]) + """
open Lean Elab Command Meta
run_cmd liftTermElabM do
  let env ← getEnv
  let words : List String := WORDS
  let mut hits : Array (Nat × Name × Name) := #[]
  for (name, _) in env.constants.toList do
    unless (getOriginalConstKind? env name matches some .thm) do continue
    let some idx := env.getModuleIdxFor? name | continue
    let mod := env.allImportedModuleNames[idx.toNat]!
    unless [`Mathlib, `PhysLean].contains mod.getRoot do continue
    let label := name.toString.toLower
    let score := (words.filter fun w => (label.splitOn w).length > 1).length
    if score > 0 then hits := hits.push (score, name, mod)
  let sorted := hits.qsort fun a b =>
    if a.1 == b.1 then a.2.1.toString < b.2.1.toString else a.1 > b.1
  let mut found := #[]
  for (score, n, mod) in sorted do
    if found.size >= LIMIT then break
    let (_, audit) := ((CollectAxioms.collect n).run env).run {}
    unless audit.axioms.all (fun a => [`propext, `Quot.sound, `Classical.choice].contains a) do continue
    let ty ← ppExpr (← getConstInfo n).type
    found := found.push <| Json.mkObj [
      ("score", toJson score), ("name", toJson n.toString), ("module", toJson mod.toString),
      ("statement", toJson ty.pretty), ("axioms", toJson (audit.axioms.map Name.toString)),
      ("dependencies", toJson (audit.visited.toList.map Name.toString))]
  IO.println (Json.arr found).compress
""".replace("WORDS", json.dumps(words)).replace("LIMIT", str(limit))
    with tempfile.TemporaryDirectory() as tmp:
        results = json.loads(kernel.lean(Path(tmp), "Search", source, paths))
    pins = kernel.pinned_packages()
    for hit in results:
        physics = hit["module"].split(".")[0] == "PhysLean"
        hit.update(source="Physlib" if physics else "Mathlib",
                   revision=pins["PhysLean" if physics else "mathlib"],
                   status="pinned imported theorem", environment=kernel.environment(record["imports"]))
    return results


def context(db, target, fingerprint, query="", limit=8):
    if not 1 <= limit <= 16:
        raise ValueError("Premise limit must be between 1 and 16")
    fp, record = current(db, target, fingerprint)
    goal = proposition(record)
    terms = tokens(goal + " " + query)
    local = []
    for row in db.execute("SELECT targets.record, declarations.name, declarations.module, fingerprint "
                          "FROM declarations JOIN targets USING(fingerprint)"):
        if row["fingerprint"] == fp:
            continue
        other = json.loads(row["record"])
        if kernel.physics_imports(other["imports"]) and not kernel.physics_imports(record["imports"]):
            continue
        statement = proposition(other)
        score = len(terms & tokens(statement + " " + other["original"]))
        if score:
            local.append({"name": row["name"], "module": row["module"], "id": row["fingerprint"],
                          "statement": statement, "problem": other["problem"], "source": "Mitty",
                          "score": score, "status": "verified locally"})
    # Give an exact statement match priority; break equal scores deterministically.
    results = local + imported_theorems(record, query or goal, limit)
    normalized = " ".join(goal.split())
    results.sort(key=lambda r: (" ".join(r["statement"].split()) != normalized, -r["score"], r["name"]))
    offered = results[:limit]
    receipt = kernel.digest([fp, offered])
    db.execute("BEGIN IMMEDIATE")
    with db:
        current(db, target, fp)
        db.execute("INSERT OR IGNORE INTO offers VALUES (?,?,?)", (receipt, fp, json.dumps(offered)))
    # Keep full imported dependency evidence in the receipt. Solvers need a bounded context.
    brief = [{k: v for k, v in hit.items() if k not in ("dependencies", "environment")} for hit in offered]
    return {"fingerprint": fp, "target": record, "goal": goal, "offer": receipt, "premises": brief}
