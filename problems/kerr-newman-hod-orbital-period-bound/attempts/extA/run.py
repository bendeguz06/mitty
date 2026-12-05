"""Fetch context, build candidate from <name>.steps.json, run `research verify`.
Usage (repo root): run.py <name> <target-id> <fp> "<query>"
Saves <name>.context.json, <name>.candidate.json, <name>.verify.json (failures: <name>.verify.failN.json)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PY = os.path.join(ROOT, ".venv/bin/python")
name, tid, fp, query = sys.argv[1:5]
env = dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"])
ctx = subprocess.run([PY, "-m", "mitty", "research", "context", tid, fp, "--query", query, "--limit", "16"],
                     cwd=ROOT, capture_output=True, text=True, env=env)
open(os.path.join(HERE, name + ".context.json"), "w").write(ctx.stdout + ctx.stderr)
c = json.loads(ctx.stdout)
offered = [p["name"] for p in c["premises"]]
print("offered:", offered)
steps = json.load(open(os.path.join(HERE, name + ".steps.json")))
body = " ".join(steps)
prem = sorted(set(re.findall(r"Mitty_([0-9a-f]{64})\.result", body)))
for p in prem:
    if "Mitty_%s.result" % p not in offered:
        print("WARNING: premise not offered:", p)
cand = {"fingerprint": fp, "offer": c["offer"], "premises": prem, "steps": steps}
cpath = os.path.join(HERE, name + ".candidate.json")
json.dump(cand, open(cpath, "w"), indent=1)
v = subprocess.run([PY, "-m", "mitty", "research", "verify", tid, cpath], cwd=ROOT, capture_output=True,
                   text=True, env=env)
out = v.stdout + v.stderr
try:
    d = json.loads(v.stdout)
    ok = d.get("status") == "verified locally" and v.returncode == 0
except Exception:
    d, ok = None, False
if ok:
    open(os.path.join(HERE, name + ".verify.json"), "w").write(out)
else:
    k = 1
    while os.path.exists(os.path.join(HERE, f"{name}.verify.fail{k}.json")):
        k += 1
    open(os.path.join(HERE, f"{name}.verify.fail{k}.json"), "w").write(out)
print("rc", v.returncode, (d or {}).get("status"), (d or {}).get("axioms"), (d or {}).get("used_premises")) if ok else print("rc", v.returncode, out[-2500:])
