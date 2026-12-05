"""Scratch file (not evidence): all targets as theorems; premises replaced by sorry'd stand-ins."""
import json, sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')))
from mitty.kernel import proof_body
import gen_all
T = {k: json.load(open(f"../../lean/{f}.target.json"))['statement'] for k, f in
     [('CI','core-identity'),('CN','core-nonneg'),('CINEQ','core-ineq'),('LR','lambda-rewrite'),('MB','mass-bound'),('HGM','horizon-ge-mass'),('EM','entropy-mass')]}
stand = {k: f"SI_{k}" for k in T}
src = ["import Mathlib.Analysis.SpecialFunctions.Pow.Real"]
for k, st in T.items():
    src.append(f"theorem SI_{k} : {st} := sorry")
which = sys.argv[1].split(',')
for name in which:
    st = json.load(open(f"../../lean/{name}.target.json"))['statement']
    steps = gen_all.render(gen_all.ALL[name](), stand)
    src.append(f"theorem T_{name.replace('-','_')} : {st} := " + proof_body(steps))
open(sys.argv[2], 'w').write("\n".join(src) + "\n")
