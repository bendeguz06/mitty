"""Scratch file (not evidence): each target proved with its generated steps; premises are sorry'd stand-ins."""
import json, sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')))
from mitty.kernel import proof_body
import gen
FILES = {'ID': 'sharp-identity', 'NN': 'sharp-nonneg', 'POLY': 'sharp-poly', 'LB': 'sharp-lambda-bound',
         'SQID': 'sharp-sqrt-id', 'SQB': 'sharp-sqrt-bound', 'ENTID': 'sharp-entropy-id', 'ENT': 'sharp-entropy',
         'COMB': 'sharp-combine', 'PI': 'sharp-pi', 'LR': 'lambda-rewrite', 'HGM': 'horizon-ge-mass'}
src = ["import Mathlib.Analysis.SpecialFunctions.Pow.Real"]
for k, f in FILES.items():
    src.append(f"theorem SI_{k} : {gen.stmt(f)} := sorry")
for name in sys.argv[1].split(','):
    steps = gen.render(gen.ALL[name](), {k: f"SI_{k}" for k in FILES})
    src.append(f"theorem T_{name.replace('-','_')} : {gen.stmt(name)} := " + proof_body(steps))
open(sys.argv[2], 'w').write("\n".join(src) + "\n")
