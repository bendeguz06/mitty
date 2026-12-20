"""context -> candidate -> verify, saving everything under lean/formalize/.
Usage: run.py <name> [query] [dep,dep]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import fz
ROOT = fz.ROOT
PY = os.path.join(ROOT, ".venv", "bin", "python")
ENV = dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"])


def cli(*args):
    return subprocess.run([PY, "-m", "mitty", "research", *args], cwd=ROOT, capture_output=True, text=True, env=ENV)


def main(name, query, deps):
    tgt = json.load(open(os.path.join(fz.LEAN, name + ".target.json")))
    fp = fz.FP[name]
    r = cli("context", tgt["id"], fp, "--query", query, "--limit", "16")
    if r.returncode:
        open(os.path.join(HERE, name + ".context_error.txt"), "w").write(r.stdout + r.stderr)
        print("CONTEXT FAILED", r.stdout[-1500:], r.stderr[-1500:]); sys.exit(1)
    open(os.path.join(HERE, name + ".context.json"), "w").write(r.stdout)
    ctx = json.loads(r.stdout)
    offered = {p["id"] for p in ctx["premises"] if p.get("source") == "Mitty"}
    missing = [d for d in deps if fz.FP[d] not in offered]
    if missing:
        print("NOT OFFERED:", missing, [p["id"][:12] for p in ctx["premises"]]); sys.exit(2)
    steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
    cand = {"fingerprint": fp, "offer": ctx["offer"], "premises": [fz.FP[d] for d in deps], "steps": steps}
    cf = os.path.join(HERE, name + ".candidate.json")
    json.dump(cand, open(cf, "w"), indent=1)
    r = cli("verify", tgt["id"], cf)
    out = r.stdout if r.returncode == 0 else json.dumps({"returncode": r.returncode, "stdout": r.stdout[-5000:],
                                                          "stderr": r.stderr[-5000:]}, indent=1)
    vf = os.path.join(HERE, name + (".verify.json" if r.returncode == 0 else ".verify_failed.json"))
    open(vf, "w").write(out)
    if r.returncode == 0:
        ev = json.loads(r.stdout)
        print(name, "VERIFY rc=0", ev.get("status"), ev.get("axioms"), "used", ev.get("used_premises"))
    else:
        print(name, "FAILED", r.stdout[-1500:], r.stderr[-1500:])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "polynomial identity",
         sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] else [])
