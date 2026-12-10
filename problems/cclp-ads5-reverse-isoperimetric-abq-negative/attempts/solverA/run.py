"""context -> candidate -> verify. Usage: run.py <name> [query] [dep,dep]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib
ROOT = lib.ROOT
PY = os.path.join(ROOT, ".venv", "bin", "python")
ENV = dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"])


def cli(*args):
    return subprocess.run([PY, "-m", "mitty", "research", *args], cwd=ROOT, capture_output=True, text=True, env=ENV)


def main(name, query, deps):
    tgt = json.load(open(os.path.join(lib.LEAN, name + ".target.json")))
    fp = lib.FP[name]
    r = cli("context", tgt["id"], fp, "--query", query, "--limit", "16")
    ctxf = os.path.join(HERE, name + ".context.json")
    if r.returncode:
        open(os.path.join(HERE, name + ".context_error.txt"), "w").write(r.stdout + r.stderr)
        print("CONTEXT FAILED", r.stderr[-2000:]); sys.exit(1)
    open(ctxf, "w").write(r.stdout)
    ctx = json.loads(r.stdout)
    offered = {p["id"] for p in ctx["premises"] if p.get("source") == "Mitty"}
    missing = [d for d in deps if lib.FP[d] not in offered]
    if missing:
        print("NOT OFFERED:", missing); sys.exit(2)
    steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
    cand = {"fingerprint": fp, "offer": ctx["offer"], "premises": [lib.FP[d] for d in deps], "steps": steps}
    cf = os.path.join(HERE, name + ".candidate.json")
    json.dump(cand, open(cf, "w"), indent=1)
    r = cli("verify", tgt["id"], cf)
    out = r.stdout if r.returncode == 0 else json.dumps({"returncode": r.returncode, "stdout": r.stdout[-5000:],
                                                          "stderr": r.stderr[-5000:]}, indent=1)
    open(os.path.join(HERE, name + ".verify.json"), "w").write(out)
    if r.returncode == 0:
        ev = json.loads(r.stdout)
        print(name, "VERIFY rc=0", ev.get("status"), ev.get("axioms"), "used", ev.get("used_premises"))
    else:
        print(name, "FAILED", r.stdout[-1500:], r.stderr[-1500:])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "polynomial identity", 
         sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] else [])
