"""Local scratch harness (NOT evidence). Premises stubbed with sorry. Lean file written to $SCRATCH (default /tmp).
Usage: harness.py <name> [<name> ...]"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen  # noqa (solverE)
sys.path.insert(0, gen.ROOT)
from mitty import kernel  # noqa
ROOT = gen.ROOT
FP2F = {v: k for k, v in gen.FP.items()}


def main(names):
    src = ["import Mathlib.Analysis.SpecialFunctions.Pow.Real", "import Mathlib.Topology.Order.IntermediateValue", "set_option autoImplicit false", ""]
    done = set()
    for k, name in enumerate(names):
        steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
        tgt = json.load(open(os.path.join(gen.LEAN, name + ".target.json")))
        body = "\n".join(steps)
        for p in sorted(set(re.findall(r"Mitty_([0-9a-f]{64})", body))):
            if p in done:
                continue
            done.add(p)
            t = json.load(open(os.path.join(gen.LEAN, FP2F[p] + ".target.json")))
            src += [f"def Target_{p}.goal : Prop := {t['statement']}",
                    f"theorem Mitty_{p}.result : Target_{p}.goal := sorry", ""]
        src += [f"def G{k} : Prop := {tgt['statement']}", f"theorem main{k} : G{k} := " + kernel.proof_body(steps),
                f"#print axioms main{k}", ""]
    path = os.path.join(os.environ.get("SCRATCH", "/tmp"), "Scratch_knsizeE.lean")
    open(path, "w").write("\n".join(src) + "\n")
    r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"),
                       capture_output=True, text=True,
                       env=dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"]))
    print(r.stdout[-8000:], r.stderr[-3000:])


if __name__ == "__main__":
    main(sys.argv[1:])
