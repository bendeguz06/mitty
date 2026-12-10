"""Scratch harness (NOT evidence). Render candidate steps with mitty.kernel.proof_body and check them
against the literal target statement; premises are stubbed with sorry.
Usage: harness.py <name> [steps.json]   (target from ../../lean/<name>.target.json)"""
import json, os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.join(ROOT, "problems", "kerr-newman-polar-view-size-inequalities", "lean")
sys.path.insert(0, ROOT)
from mitty import kernel  # noqa

FP = {}
for f in os.listdir(LEAN):
    if f.endswith(".target.json"):
        t = json.load(open(os.path.join(LEAN, f)))
        FP[t["id"]] = t


def fingerprint(tid):
    out = subprocess.run([os.path.join(ROOT, ".venv/bin/python"), "-m", "mitty", "research", "show", tid],
                         cwd=ROOT, capture_output=True, text=True).stdout
    return json.loads(out)["fingerprint"]


def check(name, steps):
    tgt = json.load(open(os.path.join(LEAN, name + ".target.json")))
    src = ["import Mathlib.Analysis.SpecialFunctions.Pow.Real", "set_option autoImplicit false", ""]
    steps = [re.sub(r"LEMMA:([a-z0-9-]+)", lambda mm: "Mitty_%s.result" % fingerprint(mm.group(1)), x) for x in steps]
    body = "\n".join(steps)
    for p in sorted(set(re.findall(r"Mitty_([0-9a-f]{64})\.result", body))):
        for tid, t in FP.items():
            if fingerprint(tid) == p:
                src += [f"theorem Mitty_{p}.result : {t['statement']} := sorry", ""]
    src += [f"theorem main : {tgt['statement']} := " + kernel.proof_body(steps), "#print axioms main"]
    path = os.path.join(HERE, "scratch", f"Scratch_{name}.lean")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write("\n".join(src) + "\n")
    t0 = time.time()
    r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"),
                       capture_output=True, text=True)
    out = (r.stdout + r.stderr)
    print(f"[{time.time()-t0:.1f}s] rc={r.returncode}")
    print(out[-5000:])
    return r.returncode == 0 and "sorry" not in out.replace("declaration uses 'sorry'", "") and "error" not in out


if __name__ == "__main__":
    name = sys.argv[1]
    sf = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, name + ".steps.json")
    check(name, json.load(open(sf)))
