"""Fetch a context, write candidate (fingerprint, offer, premises referenced by Mitty_<fp>.result in
steps), run `research verify`; save <name>.context.json, <name>.candidate.json, <name>.verify.json.
Steps may reference premises as LEMMA:<target-id>.  Usage: run.py <name> "<query>" [limit]"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PY = os.path.join(ROOT, ".venv/bin/python")
name, query = sys.argv[1:3]
if query.startswith("@"):
    LD = os.path.join(ROOT, "problems/kerr-newman-polar-view-size-inequalities/lean")
    want = query[1:].split(",")
    parts = []
    for f in os.listdir(LD):
        if f.endswith(".target.json"):
            t = json.load(open(os.path.join(LD, f)))
            if t["id"] in want:
                parts.append(t["original"] + " " + t["statement"])
    query = " ".join(parts)
limit = sys.argv[3] if len(sys.argv) > 3 else "8"
tid = json.load(open(os.path.join(ROOT, "problems/kerr-newman-polar-view-size-inequalities/lean", name + ".target.json")))["id"]
def show(t):
    return json.loads(subprocess.run([PY, "-m", "mitty", "research", "show", t], cwd=ROOT, capture_output=True, text=True).stdout)
fp = show(tid)["fingerprint"]
steps = json.load(open(os.path.join(HERE, name + ".steps.json")))
steps = [re.sub(r"LEMMA:([a-z0-9-]+)", lambda m: "Mitty_%s.result" % show(m.group(1))["fingerprint"], s) for s in steps]
ctx = subprocess.run([PY, "-m", "mitty", "research", "context", tid, fp, "--query", query, "--limit", limit],
                     cwd=ROOT, capture_output=True, text=True)
open(os.path.join(HERE, name + ".context.json"), "w").write(ctx.stdout + ctx.stderr)
c = json.loads(ctx.stdout)
offered = [p["name"] for p in c["premises"]]
print("offered:", offered)
prem = sorted(set(re.findall(r"Mitty_([0-9a-f]{64})\.result", " ".join(steps))))
for p in prem:
    if "Mitty_%s.result" % p not in offered:
        print("WARNING: premise not offered:", p)
offered_ids = {p.get("name"): p.get("id") for p in c["premises"]}
ids = [offered_ids.get("Mitty_%s.result" % p, p) for p in prem]
cand = {"fingerprint": fp, "offer": c["offer"], "premises": ids, "steps": steps}
cpath = os.path.join(HERE, name + ".candidate.json")
json.dump(cand, open(cpath, "w"), indent=1)
v = subprocess.run([PY, "-m", "mitty", "research", "verify", tid, cpath], cwd=ROOT, capture_output=True, text=True)
open(os.path.join(HERE, name + ".verify.json"), "w").write(v.stdout + v.stderr)
try:
    d = json.loads(v.stdout)
    print(d.get("status"), d.get("axioms"), d.get("used_premises"))
except Exception:
    print((v.stdout + v.stderr)[-3000:])
