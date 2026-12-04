"""Replay mitty.research.verify's build path (no database, no freeze): separate frozen target
modules, Mitty_<fp>.result declarations, kernel.proof_body rendering, kernel.audit."""
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from mitty import research, kernel
lean_dir = Path(sys.argv[2])
recs = {}
for f in lean_dir.glob("*.target.json"):
    r = json.loads(f.read_text()); recs[r["id"]] = r
chain = json.loads((lean_dir / "chain.steps.json").read_text())
fps = {i: research.proposed(r) for i, r in recs.items()}
with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp); done = {}
    for c in chain:
        rec = recs[c["target"]]; fp = fps[c["target"]]
        steps = c["steps"]
        for k, v in fps.items():
            steps = [s.replace(f"<FP:{k}>", v) for s in steps]
        research.build_target(d, fp, rec)
        fm, _ = research.target_module(fp, rec)
        mod = "Mitty_" + fp; name = mod + ".result"
        src = research.header([fm, *("Mitty_" + fps[p] for p in c["premises"])])
        src += f"theorem {name} : {fm}.goal := {kernel.proof_body(steps)}\n"
        imports = list(rec["imports"]) + [m for p in c["premises"] for m in recs[p]["imports"]]
        paths = research.paths_for(imports)
        kernel.lean(d, mod, src, paths, True)
        rep = kernel.audit(d, mod, name, paths)
        print(c["target"], fp, "steps=%d" % len(steps), "axioms=", rep["axioms"],
              "mitty_deps=", [x for x in rep["direct"] if x.startswith("Mitty_")])
