"""Offline (read-only) local premise scores for a query, mirroring mitty/premises.py context()."""
import sqlite3, json, sys, os
sys.path.insert(0, os.getcwd())
from mitty.premises import tokens
from mitty.research import proposition
db = sqlite3.connect("file:.mitty/research.sqlite3?mode=ro", uri=True); db.row_factory = sqlite3.Row
fp = sys.argv[1]; q = sys.argv[2]
rec = json.loads(db.execute("SELECT record FROM targets WHERE fingerprint=?", (fp,)).fetchone()[0])
terms = tokens(proposition(rec) + " " + q)
res = []
for row in db.execute("SELECT targets.record, declarations.name, fingerprint FROM declarations JOIN targets USING(fingerprint)"):
    if row["fingerprint"] == fp: continue
    o = json.loads(row["record"])
    s = len(terms & tokens(proposition(o) + " " + o["original"]))
    res.append((s, o["id"], row["fingerprint"][:8]))
for r in sorted(res, reverse=True)[:22]: print(r)
