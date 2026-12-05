"""Local scratch harness (NOT evidence): kernel.proof_body rendering of <name>.steps.json against the frozen
statement of lean/ext-<name>.target.json, premises stubbed as sorry. Usage: harness.py name"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.join(HERE, "..", "..", "lean")
sys.path.insert(0, ROOT); sys.path.insert(0, HERE)
from mitty import kernel
import gen
name = sys.argv[1]
steps = json.load(open(os.path.join(HERE, name + ".steps.json")))
if len(sys.argv) > 2: steps = steps[:int(sys.argv[2])] + ["exact True.intro"]
t = gen.tgt(name)
src = [f"import {i}" for i in t['imports']] + ["import Mathlib.Analysis.Calculus.LocalExtr.Basic", "import Mathlib.Analysis.Calculus.Deriv.Pow", "import Mathlib.Topology.Order.IntermediateValue", "import Mathlib.Topology.Order.Compact", ""]
body = "\n".join(steps)
for k, fp in gen.fps().items():
    if k != name and f"Mitty_{fp}.result" in body:
        src += [f"theorem Mitty_{fp}.result : {gen.stmt(k)} := sorry"]
src += [f"theorem main : {t['statement']} := " + kernel.proof_body(steps), "#print axioms main"]
path = os.path.join(ROOT, "mitty", "environment", "Scratch_extB2.lean")
open(path, "w").write("\n".join(src) + "\n")
r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"), capture_output=True, text=True)
print(r.stdout[-8000:], r.stderr[-3000:])
