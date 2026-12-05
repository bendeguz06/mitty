"""Context -> candidate -> verify for one PART B2 target. Saves <name>.context.json, .candidate.json, .verify.json
(failures kept as <name>.verify.failN.json). Usage (from repo root): run.py <name> "<query>" """
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PY = os.path.join(ROOT, ".venv/bin/python")
sys.path.insert(0, HERE)
import gen
name, query = sys.argv[1], sys.argv[2]
tid = gen.tgt(name)['id']; fp = gen.fps()[name]
steps = json.load(open(os.path.join(HERE, name + ".steps.json")))
prem = sorted(set(re.findall(r"Mitty_([0-9a-f]{64})\.result", " ".join(steps))))
if not os.environ.get("NOAPPEND"): query = query + " " + " ".join(f"Mitty_{p}.result" for p in prem)
c = subprocess.run([PY, "-m", "mitty", "research", "context", tid, fp, "--query", query, "--limit", "16"],
                   cwd=ROOT, capture_output=True, text=True)
open(os.path.join(HERE, name + ".context.json"), "w").write(c.stdout)
if c.returncode:
    open(os.path.join(HERE, name + ".context.err"), "w").write(c.stderr); print("CONTEXT FAILED", c.stderr[-2000:]); sys.exit(1)
cj = json.loads(c.stdout)
offered = json.dumps(cj.get("premises", []))
for p in prem:
    if p not in offered: print("WARNING premise not offered:", p)
cand = {"fingerprint": cj["fingerprint"], "offer": cj["offer"], "premises": prem, "steps": steps}
json.dump(cand, open(os.path.join(HERE, name + ".candidate.json"), "w"), indent=1)
v = subprocess.run([PY, "-m", "mitty", "research", "verify", tid, os.path.join(HERE, name + ".candidate.json")],
                   cwd=ROOT, capture_output=True, text=True)
out = v.stdout + ("" if not v.stderr else "\n" + v.stderr)
if v.returncode:
    n = 1
    while os.path.exists(os.path.join(HERE, f"{name}.verify.fail{n}.json")): n += 1
    open(os.path.join(HERE, f"{name}.verify.fail{n}.json"), "w").write(out); print("FAILED", out[-3000:])
else:
    open(os.path.join(HERE, name + ".verify.json"), "w").write(out)
    try: d = json.loads(v.stdout); print("OK", d.get("status"), d.get("axioms"))
    except Exception: print("OK?", out[-1500:])
