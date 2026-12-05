"""Exact low-order structure of F in (a,b) at fixed (q,G): homogeneous parts of degree 0..4 in (a,b)."""
from poly import F
from collections import defaultdict
parts=defaultdict(dict)
for k,v in F.items():
    d=k[0]+k[1]
    parts[d][k]=v
for d in range(0,5):
    print(f"--- degree {d} in (a,b):")
    by=defaultdict(dict)
    for k,v in sorted(parts[d].items()):
        by[(k[0],k[1])][(k[2],k[3])]=v
    for ab,cs in sorted(by.items()):
        print(f"  a^{ab[0]} b^{ab[1]} :", " + ".join(f"({c})q^{e[0]}G^{e[1]}" for e,c in sorted(cs.items())))
