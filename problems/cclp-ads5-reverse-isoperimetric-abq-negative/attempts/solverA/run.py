"""Obtain context (optionally fresh), write candidate, run `research verify`. Usage: run.py <name> [--fresh "query"]"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen  # noqa
ROOT = gen.ROOT
PY = os.path.join(ROOT, ".venv", "bin", "python")
ENV = dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"])


def cli(*args):
    return subprocess.run([PY, "-m", "mitty", "research", *args], cwd=ROOT, capture_output=True, text=True, env=ENV)


def main(name, fresh=None):
    tgt = json.load(open(os.path.join(gen.LEAN, name + ".target.json")))
    fp = gen.FP[name]
    ctxf = os.path.join(HERE, name + ".context.json")
    if fresh is not None:
        if fresh == "auto":
            fresh = " ".join(json.load(open(os.path.join(gen.LEAN, d + ".target.json")))["statement"] + " " +
                             json.load(open(os.path.join(gen.LEAN, d + ".target.json")))["original"]
                             for d in gen.DEPS.get(name, []))
        r = cli("context", tgt["id"], fp, "--query", fresh, "--limit", "16")
        if r.returncode:
            print(r.stderr)
            sys.exit(1)
        open(ctxf, "w").write(r.stdout)
    ctx = json.load(open(ctxf))
    offered = {p["id"] for p in ctx["premises"] if p.get("source") == "Mitty"}
    need = [gen.FP[d] for d in gen.DEPS.get(name, [])]
    missing = [d for d in gen.DEPS.get(name, []) if gen.FP[d] not in offered]
    if missing:
        print("NOT OFFERED:", missing, "offered:", [p["name"] for p in ctx["premises"]])
        sys.exit(2)
    steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
    cand = {"fingerprint": fp, "offer": ctx["offer"], "premises": need, "steps": steps}
    cf = os.path.join(HERE, name + ".candidate.json")
    json.dump(cand, open(cf, "w"), indent=1)
    r = cli("verify", tgt["id"], cf)
    out = r.stdout if r.returncode == 0 else json.dumps({"returncode": r.returncode, "stdout": r.stdout[-5000:],
                                                          "stderr": r.stderr[-5000:]}, indent=1)
    open(os.path.join(HERE, name + ".verify.json"), "w").write(out)
    if r.returncode == 0:
        ev = json.loads(r.stdout)
        print(name, "VERIFIED", ev.get("status"), ev.get("axioms"), "used_premises", ev.get("used_premises"))
    else:
        print(name, "FAILED", r.stderr[-1500:])


if __name__ == "__main__":
    fresh = sys.argv[3] if len(sys.argv) > 3 and sys.argv[2] == "--fresh" else None
    main(sys.argv[1], fresh)
