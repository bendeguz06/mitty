"""Offline simulation of mitty.premises local ranking; greedy query search so required premises are offered. Run from repo root: python <this> <target-id> <dep-id,dep-id,...>"""
import json, sqlite3, sys
sys.path.insert(0, '.')
from mitty.premises import tokens
from mitty.research import proposition
db = sqlite3.connect('.mitty/research.sqlite3'); db.row_factory = sqlite3.Row
tgt = sys.argv[1]; deps = sys.argv[2].split(',')
row = db.execute("SELECT record, fingerprint FROM targets WHERE id=? ORDER BY revision DESC LIMIT 1", (tgt,)).fetchone()
rec = json.loads(row['record']); fp = row['fingerprint']
G = tokens(proposition(rec))
T = {}
for r in db.execute("SELECT targets.record, fingerprint FROM declarations JOIN targets USING(fingerprint)"):
    if r['fingerprint'] == fp: continue
    o = json.loads(r['record']); T[(o["id"], r["fingerprint"])] = tokens(proposition(o) + " " + o['original'])
deps = [k for k in T if k[0] in deps]; cand = set().union(*[T[d] for d in deps]) - G
def rank(q):
    terms = G | q
    sc = sorted(((-len(terms & t), i[1], i) for i, t in T.items())); sc = [(a, c) for a, b, c in sc]
    return sc
def worst(q):
    sc = rank(q); pos = {i: k for k, (_, i) in enumerate(sc)}
    return max(pos[d] for d in deps)
q = set()
best = worst(q)
improved = True
while improved:
    improved = False
    for t in sorted(cand - q):
        w = worst(q | {t})
        if w < best:
            best, bt, improved = w, t, True
    if improved: q.add(bt)
print(best, " ".join(sorted(q)))
for x in rank(q)[:12]: print(x)
