#!/usr/bin/env python3
"""Independent streaming checker for XP(2n,S) Class-1 certificates, k=10,11 (stdlib only; no code from
vcheck.py or the pipeline). Usage: ext_check.py K NPROC [--sample M] FILE [FILE ...]
Certificate line: "s1,...,sk STRING", STRING[i] = colour (base-62 digit) of the i-th edge in the order
  for x in 0..n-1: [(x,1)-(x+d,1) for d in sorted S] + [(x,2)-(x+d,2) for d in sorted Sbar] + [(x,1)-(x,2)].
Checks: (A) every line: S valid k-subset, no duplicate S, length n(2k+1), every decoded edge is an edge of XP(2n,S)
built from the pairwise definition d(x,y)=min(|x-y|,n-|x-y|), no edge twice, edge count = |E| (so edge set = E),
colours in 0..2k, each vertex sees 2k+1 distinct colours. (B) coverage: union over certified S of {red(aS), compl(red(aS))
: a unit} equals all C(2k,k) k-subsets (counted independently). (C) transport: for every (or a random sample of) k-subset T,
pull back a certified colouring along x->ax (+layer swap) and check it is a proper colouring of XP(T) built from scratch."""
import sys, math, itertools, random
from multiprocessing import Pool
ALPH = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
CV = {c: i for i, c in enumerate(ALPH)}
K = N = None
CERTS = {}

def d_(x, y, n):
    a = abs(x - y); return min(a, n - a)

def edgeset(n, k, S):
    """E of XP(2n,S) from the definition; vertex (x,l) encoded x+(l-1)*n; edge = (u,v) with u<v."""
    S = set(S); Sb = set(range(1, 2*k+1)) - S
    E = set()
    for x in range(n):
        for y in range(x+1, n):
            dd = d_(x, y, n)
            if dd in S: E.add((x, y))
            if dd in Sb: E.add((x+n, y+n))
        E.add((x, x+n))
    return E

def colouring(n, k, S, s):
    """decode -> dict edge->colour; raises on structural error"""
    S = sorted(S); Sb = sorted(set(range(1, 2*k+1)) - set(S)); D = 2*k+1
    if len(s) != n*D: raise ValueError("length")
    col = {}
    for i, ch in enumerate(s):
        x, j = divmod(i, D)
        if j < k: u, v = x, (x+S[j]) % n
        elif j < 2*k: u, v = x+n, (x+Sb[j-k]) % n + n
        else: u, v = x, x+n
        e = (min(u, v), max(u, v))
        if e in col: raise ValueError("dup edge")
        if ch not in CV: raise ValueError("bad char")
        col[e] = CV[ch]
    return col

def is_proper(n, k, E, col):
    if len(col) != len(E) or any(e not in E for e in col): return "edge set"
    if len(E) != n*(2*k+1): return "|E|"
    mask = [0]*(2*n)
    for (u, v), c in col.items():
        if not 0 <= c <= 2*k: return "range"
        b = 1 << c
        if mask[u] & b or mask[v] & b: return "clash"
        mask[u] |= b; mask[v] |= b
    full = (1 << (2*k+1)) - 1
    if any(m != full for m in mask): return "missing colour"
    return None

def init(k, certs):
    global K, N, CERTS
    K, N, CERTS = k, 4*k+1, certs

def chk_line(S):
    try:
        col = colouring(N, K, S, CERTS[S])
    except ValueError as ex:
        return (S, str(ex))
    r = is_proper(N, K, edgeset(N, K, S), col)
    return None if r is None else (S, r)

def red(t, n):
    t %= n; return min(t, n-t)

def chk_T(T):
    n, k = N, K; full = set(range(1, 2*k+1))
    for a in range(1, n):
        if math.gcd(a, n) != 1: continue
        aT = tuple(sorted(red(a*t, n) for t in T))
        for sw in (0, 1):
            U = tuple(sorted(full - set(aT))) if sw else aT
            if U in CERTS:
                colU = colouring(n, k, U, CERTS[U])
                def phi(v):
                    x, l = v % n, v // n
                    return (a*x) % n + n*(l ^ sw)
                ET = edgeset(n, k, T); colT = {}
                for (u, v) in ET:
                    p, q = phi(u), phi(v)
                    img = (min(p, q), max(p, q))
                    if img not in colU: return (T, "phi not edge map")
                    colT[(u, v)] = colU[img]
                r = is_proper(n, k, ET, colT)
                return None if r is None else (T, r)
    return (T, "uncovered")

def main():
    args = sys.argv[1:]
    k = int(args[0]); NP = int(args[1]); args = args[2:]
    sample = None
    if args[0] == "--sample": sample = int(args[1]); args = args[2:]
    n = 4*k+1
    certs = {}
    nlines = 0
    for path in args:
        with open(path) as f:
            for line in f:
                if not line.strip(): continue
                parts = line.split()
                if len(parts) != 2: print("FAIL parse", line[:60]); sys.exit(1)
                S = tuple(int(t) for t in parts[0].split(","))
                if len(S) != k or len(set(S)) != k or not all(1 <= t <= 2*k for t in S):
                    print("FAIL bad S", S); sys.exit(1)
                S = tuple(sorted(S))
                if S in certs: print("FAIL dup S", S); sys.exit(1)
                certs[S] = parts[1]; nlines += 1
    if nlines == 0: print("FAIL empty"); sys.exit(1)
    with Pool(NP, initializer=init, initargs=(k, certs)) as p:
        cnt = 0
        for r in p.imap_unordered(chk_line, list(certs), 64):
            cnt += 1
            if r: print("FAIL line", r); sys.exit(1)
    assert cnt == nlines
    print("k=%d n=%d: %d lines, all proper %d-edge-colourings of XP(%d,S)" % (k, n, nlines, 2*k+1, 2*n), flush=True)
    # coverage, independent count
    units = [a for a in range(1, n) if math.gcd(a, n) == 1]
    full = frozenset(range(1, 2*k+1)); cov = set()
    for S in certs:
        for a in units:
            aS = frozenset(red(a*t, n) for t in S)
            assert len(aS) == k
            cov.add(aS); cov.add(full - aS)
    total = sum(1 for _ in itertools.combinations(range(1, 2*k+1), k))
    assert total == math.comb(2*k, k)
    assert all(len(c) == k and c <= full for c in cov)
    print("k=%d: orbit union covers %d of %d k-subsets" % (k, len(cov), total), flush=True)
    if len(cov) != total: print("FAIL coverage"); sys.exit(1)
    del cov
    init(k, certs)
    Ts = itertools.combinations(range(1, 2*k+1), k)
    if sample is not None:
        rng = random.Random(20261205)
        allT = list(itertools.combinations(range(1, 2*k+1), k))
        Ts = rng.sample(allT, min(sample, len(allT)))
        Ts = list(certs)[:0] + Ts
    with Pool(NP, initializer=init, initargs=(k, certs)) as p:
        cnt = 0
        for r in p.imap_unordered(chk_T, Ts, 200):
            cnt += 1
            if r: print("FAIL transport", r); sys.exit(1)
    print("k=%d: transport verified for %d subsets%s" % (k, cnt, " (random sample)" if sample else " (all)"))
    print("PASS")

if __name__ == "__main__":
    main()
