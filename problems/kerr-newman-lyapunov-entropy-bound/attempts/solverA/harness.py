"""Local scratch harness (not evidence): render steps with kernel.proof_body against a target statement."""
import json, sys, subprocess, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../..')))
from mitty.kernel import proof_body
target, steps, out = sys.argv[1], sys.argv[2], sys.argv[3]
t = json.load(open(target)); s = json.load(open(steps))
pre = sys.argv[4] if len(sys.argv) > 4 else ""
src = "import " + "\nimport ".join(t["imports"]) + "\n" + pre + f"\ntheorem result : {t['statement']} := " + proof_body(s) + "\n#print axioms result\n"
open(out, "w").write(src)
