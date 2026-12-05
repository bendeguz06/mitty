"""Greedy offline search for a context query that ranks the needed local premises in the top K
(mirrors the token-overlap ranking; read-only on the store). Usage: qsearch.py <target-fp> <K> <id>..."""
import sqlite3, json, sys, os
sys.path.insert(0, os.getcwd())
from mitty.premises import tokens
from mitty.research import proposition
db = sqlite3.connect("file:.mitty/research.sqlite3?mode=ro", uri=True)
fp, K, need = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
recs = {}; base = None
for r, f in db.execute("SELECT targets.record, fingerprint FROM declarations JOIN targets USING(fingerprint)"):
    o = json.loads(r)
    if f == fp: base = tokens(proposition(o)); continue
    recs[o["id"]] = tokens(proposition(o) + " " + o["original"])
if base is None:
    o = json.loads(db.execute("SELECT record FROM targets WHERE fingerprint=?", (fp,)).fetchone()[0]); base = tokens(proposition(o))
def worst(q):
    terms = base | q
    sc = sorted(((len(terms & v), k) for k, v in recs.items()), reverse=True)
    rank = {k: i for i, (s, k) in enumerate(sc)}
    return max(rank[n] for n in need), sc
cand = set().union(*[recs[n] for n in need]) - base
q = set()
while True:
    w, _ = worst(q)
    if w < K: break
    best = min(cand - q, key=lambda t: worst(q | {t})[0])
    if worst(q | {best})[0] >= w and len(q) > 40: break
    q.add(best)
w, sc = worst(q)
print("worst rank", w); print(" ".join(sorted(q)))
for s, k in sc[:K + 2]: print(s, k)
