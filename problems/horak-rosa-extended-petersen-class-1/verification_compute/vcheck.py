#!/usr/bin/env python3
"""Independent verifier for XP(2n,S) Class-1 certificates (stdlib only).
Does not import any pipeline code. Usage: vcheck.py K [--partial]
 - builds XP(2n,S) from the literal arXiv:2411.10046 definition (all vertex pairs)
 - decodes each certificate line, checks the decoded edge list is exactly E (each edge once),
   colours in 0..2k, proper at every vertex
 - for EVERY k-subset T of {1..2k}: finds g in G=<units mod n, complement> with g(T) certified,
   then TRANSPORTS the certified colouring back along the explicit vertex map and checks it is a
   proper (2k+1)-edge-colouring of XP(2n,T) built from scratch (no reliance on an isomorphism lemma).
"""
import sys, itertools, math
ALPH = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"

def dist(x, y, n):
    a = abs(x - y); return min(a, n - a)

def build(n, k, S):
    S = set(S); Sb = set(range(1, 2*k+1)) - S
    E = set()
    for x in range(n):
        for y in range(x+1, n):
            d = dist(x, y, n)
            if d in S: E.add(frozenset({(x,1),(y,1)}))
            if d in Sb: E.add(frozenset({(x,2),(y,2)}))
        E.add(frozenset({(x,1),(x,2)}))
    return E

def decode(n, k, S, s):
    S = sorted(S); Sb = sorted(set(range(1, 2*k+1)) - set(S))
    order = []
    for x in range(n):
        for d in S: order.append(((x,1),((x+d)%n,1)))
        for d in Sb: order.append(((x,2),((x+d)%n,2)))
        order.append(((x,1),(x,2)))
    if len(order) != len(s): raise ValueError("length mismatch %d vs %d" % (len(order), len(s)))
    col = {}
    for (u,v), c in zip(order, s):
        e = frozenset({u,v})
        if len(e) != 2: raise ValueError("loop")
        if e in col: raise ValueError("duplicate edge")
        ci = ALPH.index(c)
        col[e] = ci
    return col

def proper(n, k, E, col):
    if set(col) != E: return "edge set mismatch"
    if any(not (0 <= c <= 2*k) for c in col.values()): return "colour out of range"
    seen = {}
    for e, c in col.items():
        for v in e:
            st = seen.setdefault(v, set())
            if c in st: return "clash at %s" % (v,)
            st.add(c)
    if len(seen) != 2*n: return "vertex count"
    for v, st in seen.items():
        if len(st) != 2*k+1: return "degree"
    return None

def main():
    k = int(sys.argv[1]); partial = "--partial" in sys.argv
    n = 4*k+1
    path = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else \
        "../compute/run2/certs/k%d.txt" % k
    certs = {}
    for line in open(path):
        line = line.strip()
        if not line: continue
        a, s = line.split()
        S = tuple(sorted(int(t) for t in a.split(",")))
        assert len(S) == k and len(set(S)) == k and all(1 <= t <= 2*k for t in S), S
        assert S not in certs, "dup line"
        E = build(n, k, S)
        col = decode(n, k, S, s)
        err = proper(n, k, E, col)
        if err: print("FAIL cert", S, err); sys.exit(1)
        certs[S] = col
    print("k=%d n=%d: %d certificate lines, all proper (2k+1)=%d-edge-colourings of the literal XP" % (k, n, len(certs), 2*k+1))
    if partial: return
    units = [a for a in range(1, n) if math.gcd(a, n) == 1]
    full = set(range(1, 2*k+1))
    def red(t): t %= n; return min(t, n-t)
    total = 0
    for T in itertools.combinations(range(1, 2*k+1), k):
        total += 1
        found = None
        for a in units:
            aT = tuple(sorted(red(a*t) for t in T))
            for comp in (False, True):
                U = tuple(sorted(full - set(aT))) if comp else aT
                if U in certs: found = (a, comp, U); break
            if found: break
        if not found: print("UNCOVERED", T); sys.exit(1)
        a, comp, U = found
        # vertex map phi: XP(T) -> XP(U), (x,l) -> (a x, l) then layer swap if comp.
        def phi(v):
            x, l = v; return ((a*x) % n, (3-l) if comp else l)
        ET = build(n, k, T)
        colU = certs[U]
        colT = {}
        for e in ET:
            u, v = tuple(e)
            img = frozenset({phi(u), phi(v)})
            if img not in colU: print("map not an edge map", T, U); sys.exit(1)
            colT[e] = colU[img]
        err = proper(n, k, ET, colT)
        if err: print("FAIL transported", T, err); sys.exit(1)
    print("k=%d: all %d = C(%d,%d) k-subsets covered; transported colouring verified for each" % (k, total, 2*k, k))

main()
