"""Local scratch harness (NOT evidence): render candidate steps with mitty.kernel.proof_body and
check them against the target statement, with premises stubbed as `Mitty_<fp>.result := sorry`.
Usage: harness.py <name>  (reads <name>.candidate.json in this dir; target from lean/*.target.json)
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.join(ROOT, "problems", "kerr-newman-hod-orbital-period-bound", "lean")
sys.path.insert(0, ROOT)
from mitty import kernel  # noqa

def fp(target_file):
    out = subprocess.run([os.path.join(ROOT, ".venv/bin/python"), "-m", "mitty", "research", "fingerprint",
                          target_file], cwd=ROOT, capture_output=True, text=True).stdout
    m = re.search(r"[0-9a-f]{64}", out)
    return m.group(0)

def targets():
    res = {}
    for f in os.listdir(LEAN):
        if f.endswith(".target.json"):
            t = json.load(open(os.path.join(LEAN, f)))
            res[t["id"]] = (t, os.path.join(LEAN, f))
    return res

def main(name, tfile=None, steps_file=None):
    T = targets()
    cand = json.load(open(steps_file or os.path.join(HERE, name + ".candidate.json")))
    tgt = json.load(open(tfile or os.path.join(LEAN, name + ".target.json")))
    src = ["import Mathlib.Analysis.SpecialFunctions.Pow.Real", "import Mathlib.Analysis.SpecialFunctions.Sqrt",
           "set_option autoImplicit false", ""]
    body = "\n".join(cand["steps"])
    for tid, (t, f) in T.items():
        if tid == tgt["id"]:
            continue
        p = fp(f)
        if ("Mitty_" + p) in body:
            src += [f"def Target_{p}.goal : Prop := {t['statement']}",
                    f"theorem Mitty_{p}.result : Target_{p}.goal := sorry", ""]
    src += [f"def G : Prop := {tgt['statement']}", "theorem main : G := " + kernel.proof_body(cand["steps"]),
            "#print axioms main"]
    path = os.path.join(ROOT, "mitty", "environment", "Scratch_solverA2.lean")
    open(path, "w").write("\n".join(src) + "\n")
    r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"),
                       capture_output=True, text=True)
    print(r.stdout[-6000:], r.stderr[-3000:])

if __name__ == "__main__":
    main(*sys.argv[1:])
