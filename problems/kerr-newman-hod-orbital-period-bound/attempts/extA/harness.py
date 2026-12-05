"""Local scratch check (NOT evidence): premises stubbed with sorry. Usage: harness.py <name>"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.join(HERE, "..", "..", "lean")
sys.path.insert(0, ROOT)
from mitty import kernel  # noqa
sys.path.insert(0, HERE)
import gen  # noqa
name = sys.argv[1]
steps = json.load(open(os.path.join(HERE, name + ".steps.json")))
tg = json.load(open(os.path.join(LEAN, "ext-" + name + ".target.json")))
src = ["import " + i for i in tg["imports"]] + ["set_option autoImplicit false", ""]
body = "\n".join(steps)
fp2file = {v: k for k, v in gen.FP.items()}
for key, fp in gen.FP.items():
    if "Mitty_" + fp in body:
        f = [n for n, kk in gen.FILES.items() if kk == key][0]
        st = json.load(open(os.path.join(LEAN, "ext-" + f + ".target.json")))["statement"]
        src += [f"theorem Mitty_{fp}.result : {st} := sorry", ""]
src += [f"theorem main : {tg['statement']} := " + kernel.proof_body(steps), "#print axioms main"]
path = os.path.join(ROOT, "mitty", "environment", "Scratch_extA.lean")
open(path, "w").write("\n".join(src) + "\n")
env = dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"])
r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"),
                   capture_output=True, text=True, env=env)
print(r.stdout[-5000:], r.stderr[-2000:])
