"""Replay research.verify's build path without DB/freeze (scratch, not evidence).
usage: replay.py REPO LEAN_DIR STEPS_JSON [only_target ...]"""
import json, sys, tempfile, time
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from mitty import research, kernel
lean_dir = Path(sys.argv[2]); chain = json.loads(Path(sys.argv[3]).read_text())
only = set(sys.argv[4:])
recs = {}
for f in lean_dir.glob("*.target.json"):
    r = json.loads(f.read_text()); recs[r["id"]] = r
fps = {i: research.proposed(r) for i, r in recs.items()}
d = Path("/tmp/claude-1000/s/124272585738/scratchpad/chain/build"); d.mkdir(exist_ok=True)
built = set()
def build(tid):
    if tid in built: return
    t = time.time(); research.build_target(d, fps[tid], recs[tid]); built.add(tid)
    print("built target", tid, "%.1fs" % (time.time() - t), flush=True)
for c in chain:
    tid = c["target"]
    if only and tid not in only:
        continue
    rec = recs[tid]; fp = fps[tid]
    steps = c["steps"]
    for k, v in fps.items():
        steps = [s.replace(f"<FP:{k}>", v) for s in steps]
    build(tid)
    fm, _ = research.target_module(fp, rec)
    mod = "Mitty_" + fp; name = mod + ".result"
    src = research.header([fm, *("Mitty_" + fps[p] for p in c["premises"])])
    src += f"theorem {name} : {fm}.goal := {kernel.proof_body(steps)}\n"
    imports = list(rec["imports"]) + [m for p in c["premises"] for m in recs[p]["imports"]]
    paths = research.paths_for(imports)
    t = time.time()
    try:
        kernel.lean(d, mod, src, paths, True)
        rep = kernel.audit(d, mod, name, paths)
        print("OK", tid, fp[:12], "steps=%d" % len(steps), "%.1fs" % (time.time() - t), "axioms=", rep["axioms"],
              "mitty_deps=", [x for x in rep["direct"] if x.startswith("Mitty_")], flush=True)
    except Exception as e:
        print("FAIL", tid, "%.1fs" % (time.time() - t), str(e)[:3000], flush=True)
