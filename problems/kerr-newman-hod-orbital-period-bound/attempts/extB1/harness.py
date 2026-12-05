"""Local scratch harness (NOT evidence). Renders steps with mitty.kernel.proof_body and checks them against
the frozen target statement; premises stubbed as `Mitty_<fp>.result : Target_<fp>.goal := sorry`.
Usage: harness.py <name> [<name> ...]   (reads steps/<name>.json; target from lean/ext-<name>.target.json)
Several names are checked in ONE Lean process."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.join(ROOT, "problems", "kerr-newman-hod-orbital-period-bound", "lean")
sys.path.insert(0, ROOT)
from mitty import kernel  # noqa
FPS = {}
for line in open(os.path.join(LEAN, "EXT_PLAN.md")):
    m = re.match(r"\| (ext-[a-z0-9-]+) \| (\S+) \| ([0-9a-f]{64}) \|", line)
    if m: FPS[m.group(3)] = m.group(1)
ANA = ["Mathlib.Analysis.SpecialFunctions.Pow.Real", "Mathlib.Analysis.SpecialFunctions.Sqrt",
       "Mathlib.Analysis.Calculus.LocalExtr.Basic", "Mathlib.Analysis.Calculus.Deriv.Pow",
       "Mathlib.Topology.Order.IntermediateValue", "Mathlib.Topology.Order.Compact"]
def main(names):
    src = ["import " + i for i in ANA] + ["set_option autoImplicit false", ""]
    done = set()
    for k, name in enumerate(names):
        steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
        tgt = json.load(open(os.path.join(LEAN, "ext-" + name + ".target.json")))
        body = "\n".join(steps)
        for p in sorted(set(re.findall(r"Mitty_([0-9a-f]{64})", body))):
            if p in done: continue
            done.add(p)
            t = json.load(open(os.path.join(LEAN, FPS[p] + ".target.json")))
            src += [f"def Target_{p}.goal : Prop := {t['statement']}",
                    f"theorem Mitty_{p}.result : Target_{p}.goal := sorry", ""]
        src += [f"def G{k} : Prop := {tgt['statement']}", f"theorem main{k} : G{k} := " + kernel.proof_body(steps),
                f"#print axioms main{k}", ""]
    path = os.path.join(ROOT, "mitty", "environment", "Scratch_extB1.lean")
    open(path, "w").write("\n".join(src) + "\n")
    r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"),
                       capture_output=True, text=True, env=dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"]))
    print(r.stdout[-8000:], r.stderr[-3000:])
if __name__ == "__main__":
    main(sys.argv[1:])
