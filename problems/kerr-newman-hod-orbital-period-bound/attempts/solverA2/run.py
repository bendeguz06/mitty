"""Fetch a fresh context, patch the candidate (fingerprint, offer, premises = fingerprints referenced in
steps), run `research verify`, save <name>.context.json / <name>.verify.json.
Usage: run.py <name> <target-id> "<query>"   (run from the repo root)"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PY = os.path.join(ROOT, ".venv/bin/python")
name, tid, query = sys.argv[1:4]
show = json.loads(subprocess.run([PY, "-m", "mitty", "research", "show", tid], cwd=ROOT,
                                 capture_output=True, text=True).stdout)
fp = show["fingerprint"]
ctx = subprocess.run([PY, "-m", "mitty", "research", "context", tid, fp, "--query", query, "--limit", "16"],
                     cwd=ROOT, capture_output=True, text=True)
open(os.path.join(HERE, name + ".context.json"), "w").write(ctx.stdout + ctx.stderr)
c = json.loads(ctx.stdout)
offered = [p["name"] for p in c["premises"]]
print("offered:", offered)
cpath = os.path.join(HERE, name + ".candidate.json")
cand = json.load(open(cpath))
body = " ".join(cand["steps"])
cand["fingerprint"] = fp
cand["offer"] = c["offer"]
cand["premises"] = sorted(set(re.findall(r"Mitty_([0-9a-f]{64})\.result", body)))
for p in cand["premises"]:
    if "Mitty_%s.result" % p not in offered:
        print("WARNING: premise not offered:", p)
json.dump(cand, open(cpath, "w"), indent=1)
v = subprocess.run([PY, "-m", "mitty", "research", "verify", tid, cpath], cwd=ROOT, capture_output=True, text=True)
open(os.path.join(HERE, name + ".verify.json"), "w").write(v.stdout + v.stderr)
try:
    d = json.loads(v.stdout)
    print(d.get("status"), d.get("axioms"), d.get("used_premises"))
except Exception:
    print((v.stdout + v.stderr)[-3000:])
