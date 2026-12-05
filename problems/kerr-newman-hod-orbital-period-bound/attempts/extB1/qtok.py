"""Print distinctive tokens of the needed premises (read-only on the research store)."""
import sqlite3, json, sys, os
sys.path.insert(0, os.getcwd())
from mitty.premises import tokens
from mitty.research import proposition
db = sqlite3.connect("file:.mitty/research.sqlite3?mode=ro", uri=True)
recs = {}
for (r,) in db.execute("SELECT record FROM targets"):
    o = json.loads(r); recs[o["id"]] = tokens(proposition(o) + " " + o["original"])
need = sys.argv[1:]
others = set().union(*[v for k, v in recs.items() if k not in need])
for n in need: print(n, sorted(recs[n] - others))
