"""Fully independent of nauty and of C: enumerate ALL labelled graphs on n<=6 vertices
(2^(n choose 2)), and check: G has a distance antimagic labelling  <=>  G is twin-free.
Also counts unlabelled twin-free graphs via canonical form (min over n! relabellings)."""
import itertools, sys
for n in range(1, int(sys.argv[1]) + 1):
    pairs = list(itertools.combinations(range(n), 2))
    perms = list(itertools.permutations(range(1, n + 1)))
    vperms = list(itertools.permutations(range(n)))
    canon_tf = set(); bad = 0
    for mask in range(1 << len(pairs)):
        E = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        N = [set() for _ in range(n)]
        for a, b in E: N[a].add(b); N[b].add(a)
        twin = any(N[u] == N[v] for u in range(n) for v in range(u + 1, n))
        good = any(len({sum(f[x] for x in N[u]) for u in range(n)}) == n for f in perms)
        if good == twin: bad += 1
        if not twin:
            canon_tf.add(min(tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in E)) for p in vperms))
    print(n, "unlabelled twin-free", len(canon_tf), "mismatches(DAL<=>twin-free)", bad)
