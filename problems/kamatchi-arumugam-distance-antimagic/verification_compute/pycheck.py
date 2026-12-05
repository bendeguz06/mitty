"""Pure-stdlib checker (independent of both C programs): lines '<graph6> l1,...,ln'.
Checks twin-freeness, permutation of 1..n, pairwise distinct open-neighbourhood sums."""
import sys
def s6(s):
    n = ord(s[1]) - 63; bits = []
    for ch in s[2:]:
        v = ord(ch) - 63; bits += [(v >> (5 - k)) & 1 for k in range(6)]
    k = max(1, (n - 1).bit_length())
    N = [set() for _ in range(n)]; v = 0; t = 0
    while t + k + 1 <= len(bits):
        b = bits[t]; x = int(''.join(map(str, bits[t + 1:t + 1 + k])), 2); t += k + 1
        if b: v += 1
        if x >= n or v >= n: break
        if x > v: v = x
        else: N[x].add(v); N[v].add(x)
    return n, N
def g6(s):
    if s[0] == ':': return s6(s)
    n = ord(s[0]) - 63; bits = []
    for ch in s[1:]:
        v = ord(ch) - 63; bits += [(v >> (5 - k)) & 1 for k in range(6)]
    N = [set() for _ in range(n)]; t = 0
    for j in range(1, n):
        for i in range(j):
            if bits[t]: N[i].add(j); N[j].add(i)
            t += 1
    return n, N
tot = bad = 0
for line in sys.stdin:
    p = line.split()
    if len(p) < 2 or p[1] in ('T', 'COUNT'): continue
    tot += 1
    n, N = g6(p[0]); f = list(map(int, p[1].split(',')))
    ok = sorted(f) == list(range(1, n + 1))
    ok = ok and len({frozenset(x) for x in N}) == n
    ok = ok and len({sum(f[v] for v in N[u]) for u in range(n)}) == n
    if not ok: bad += 1; print("BAD", line.strip())
print("pycheck lines", tot, "bad", bad, file=sys.stderr)
