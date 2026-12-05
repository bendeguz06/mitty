#!/usr/bin/env python3
"""Streaming, parallel wrapper around verification_compute/vcheck.py (unmodified; its functions are reused via exec
with the trailing main() call stripped). Same checks as vcheck: every line proper on the literal XP; every k-subset T
covered, transported colouring verified. Memory: only cert strings kept; graphs built per item. Usage: vcheck_stream.py K file NPROC"""
import sys, math, itertools, os
from multiprocessing import Pool
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../verification_compute/vcheck.py")).read()
assert src.rstrip().endswith("main()")
exec(compile(src.rstrip()[:-6], "vcheck", "exec"))
k = int(sys.argv[1]); path = sys.argv[2]; NP = int(sys.argv[3]); n = 4*k+1
certs = {}
for line in open(path):
    line = line.strip()
    if not line: continue
    a, s = line.split()
    S = tuple(sorted(int(t) for t in a.split(",")))
    assert len(S) == k and len(set(S)) == k and all(1 <= t <= 2*k for t in S) and S not in certs
    certs[S] = s
units = [a for a in range(1, n) if math.gcd(a, n) == 1]
full = set(range(1, 2*k+1))
def red(t): t %= n; return min(t, n-t)
def check_line(S):
    col = decode(n, k, S, certs[S]); err = proper(n, k, build(n, k, S), col)
    return None if err is None else (S, err)
def check_subset(T):
    found = None
    for a in units:
        aT = tuple(sorted(red(a*t) for t in T))
        for comp in (False, True):
            U = tuple(sorted(full - set(aT))) if comp else aT
            if U in certs: found = (a, comp, U); break
        if found: break
    if not found: return ("UNCOVERED", T)
    a, comp, U = found
    colU = decode(n, k, U, certs[U]); ET = build(n, k, T); colT = {}
    for e in ET:
        u, v = tuple(e)
        img = frozenset({((a*u[0]) % n, (3-u[1]) if comp else u[1]), ((a*v[0]) % n, (3-v[1]) if comp else v[1])})
        if img not in colU: return ("not edge map", T)
        colT[e] = colU[img]
    err = proper(n, k, ET, colT)
    return None if err is None else (T, err)
if __name__ == "__main__":
    with Pool(NP) as p:
        bad = [r for r in p.imap_unordered(check_line, list(certs), 50) if r]
        if bad: print("FAIL lines", bad[:5]); sys.exit(1)
        print("k=%d n=%d: %d certificate lines, all proper %d-edge-colourings of the literal XP" % (k, n, len(certs), 2*k+1), flush=True)
        tot = 0
        for r in p.imap_unordered(check_subset, itertools.combinations(range(1, 2*k+1), k), 500):
            tot += 1
            if r: print("FAIL", r); sys.exit(1)
    print("k=%d: all %d subsets covered; transported colouring verified for each" % (k, tot))
