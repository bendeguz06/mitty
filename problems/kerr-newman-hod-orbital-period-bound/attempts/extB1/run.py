"""Context + candidate + verify for one target (run from anywhere).
Usage: run.py <name> "<query words>"
Writes <name>.context.json, <name>.candidate.json, <name>.verify.json; on failure renames them with .failN."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PY = os.path.join(ROOT, ".venv/bin/python")
ENV = dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"])
name, query = sys.argv[1], sys.argv[2]
tgt = json.load(open(os.path.join(ROOT, "problems/kerr-newman-hod-orbital-period-bound/lean", "ext-" + name + ".target.json")))
tid = tgt["id"]
show = json.loads(subprocess.run([PY, "-m", "mitty", "research", "show", tid], cwd=ROOT, capture_output=True, text=True, env=ENV).stdout)
fp = show["fingerprint"]
steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
prem = sorted(set(re.findall(r"Mitty_([0-9a-f]{64})\.result", " ".join(steps))))
q = query + " " + " ".join(prem)
ctx = subprocess.run([PY, "-m", "mitty", "research", "context", tid, fp, "--query", q, "--limit", "16"],
                     cwd=ROOT, capture_output=True, text=True, env=ENV)
P = lambda s: os.path.join(HERE, name + s)
open(P(".context.json"), "w").write(ctx.stdout)
if ctx.returncode:
    open(P(".context.err"), "w").write(ctx.stderr); print("CONTEXT FAILED", ctx.stderr[-2000:]); sys.exit(1)
c = json.loads(ctx.stdout)
offered = [p.get("name") for p in c.get("premises", [])]
for p in prem:
    if "Mitty_%s.result" % p not in offered: print("WARNING premise not offered:", p, offered)
cand = {"fingerprint": fp, "offer": c["offer"], "premises": prem, "steps": steps}
json.dump(cand, open(P(".candidate.json"), "w"), indent=1)
v = subprocess.run([PY, "-m", "mitty", "research", "verify", tid, P(".candidate.json")], cwd=ROOT, capture_output=True, text=True, env=ENV)
open(P(".verify.json"), "w").write(v.stdout)
try:
    d = json.loads(v.stdout); ok = v.returncode == 0
except Exception:
    d = None; ok = False
if ok:
    print(name, "VERIFIED", d.get("status"), d.get("axioms"))
else:
    k = 1
    while os.path.exists(P(f".fail{k}.verify.json")): k += 1
    for s in (".context.json", ".candidate.json", ".verify.json"):
        os.replace(P(s), P(f".fail{k}" + s))
    open(P(f".fail{k}.verify.err"), "w").write(v.stderr)
    print(name, "FAILED", (v.stdout + v.stderr)[-3000:])
