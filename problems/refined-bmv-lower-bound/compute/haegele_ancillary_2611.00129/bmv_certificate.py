"""Exact certificate for the polynomial inequality R_n(X,Y) >= 0 on 0 <= X <= Y <= 1, n = 3 or 4.
Usage:  python3 bmv_certificate.py 3     (case (n,m) = (3,3), word sum S_{6,3})
        python3 bmv_certificate.py 4     (case (n,m) = (4,3), word sum S_{7,3})
Pure Python 3 (fractions), no external packages; all arithmetic is exact.
Polynomials in (X,Y) are dicts {(i,j): Fraction} meaning sum c * X^i * Y^j.
Variables: x = X^k, y = Y^k with k = 1 for n = 3 and k = 3 for n = 4 (cube roots)."""
import sys
from fractions import Fraction as Fr
from math import comb

n = int(sys.argv[1]) if len(sys.argv) > 1 else 4
assert n in (3, 4)
k_ = 1 if n % 3 == 0 else 3          # x = X^k_
N = comb(n + 2, 2)                    # number of compositions of n into 3 parts

def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v != 0}

def mul(p, q):
    r = {}
    for (i, j), v in p.items():
        for (k, l), w in q.items():
            r[(i + k, j + l)] = r.get((i + k, j + l), 0) + v * w
    return {k: v for k, v in r.items() if v != 0}

def mono(c, i, j):
    return {(i, j): Fr(c)}

def Fcube(e1, e2, e3):
    """Delta(P^k,Q^k,R^k) for monomials P,Q,R given by exponent pairs, where
    Delta(x,y,z) = h_n(x,y,z)/N - (xyz)^(n/3)."""
    f = {}
    for i in range(n + 1):
        for j in range(n + 1 - i):
            l = n - i - j
            e = (k_ * (i * e1[0] + j * e2[0] + l * e3[0]), k_ * (i * e1[1] + j * e2[1] + l * e3[1]))
            f = add(f, {e: Fr(1, N)})
    c = k_ * n // 3
    e = (c * (e1[0] + e2[0] + e3[0]), c * (e1[1] + e2[1] + e3[1]))
    return add(f, {e: Fr(1)}, -1)

X, Y, ONE = (1, 0), (0, 1), (0, 0)
u   = Fcube(X, X, ONE)      # F(x,x,1)
v   = Fcube(Y, Y, ONE)      # F(y,y,1)
F0  = Fcube(X, Y, ONE)      # F(x,y,1)
Q   = add(mul(Fcube(Y, Y, X), Fcube(ONE, ONE, X)), mul(Fcube(X, X, Y), Fcube(ONE, ONE, Y)))
D   = add(mul(F0, F0), mul(u, v), -1)
uv  = add(u, v)
T   = add(mul(F0, uv), mul(mono(2, 0, 0), mul(u, v)))
P   = add(mul(Q, mul(T, T)), mul(mul(D, D), mul(uv, uv)), -1)

def div_linear(p, root_is_X):
    """exact division of p by (Y - X) (root_is_X=True) or by (1 - Y) (False)."""
    # write p as polynomial in Y with coefficients in X; synthetic division by (Y - c)
    deg = max(j for i, j in p)
    coef = [{} for _ in range(deg + 1)]
    for (i, j), w in p.items():
        coef[j][(i, 0)] = w
    c = {(1, 0): Fr(1)} if root_is_X else {(0, 0): Fr(1)}
    q = [None] * deg
    carry = {}
    for j in range(deg, 0, -1):
        carry = add(coef[j], mul(carry, c))
        q[j - 1] = carry
    rem = add(coef[0], mul(carry, c))
    assert not rem, "not divisible"
    out = {}
    for j, cj in enumerate(q):
        for (i, _), w in cj.items():
            out[(i, j)] = w
    if not root_is_X:            # p = (Y-1) q  ->  p/(1-Y) = -q
        out = {k: -w for k, w in out.items()}
    return out

R = P
for _ in range(2):
    R = div_linear(R, True)
    R = div_linear(R, False)
assert add(mul(mul(mul(add(mono(1,0,1),mono(-1,1,0)),add(mono(1,0,1),mono(-1,1,0))),
               mul(add(mono(1,0,0),mono(-1,0,1)),add(mono(1,0,0),mono(-1,0,1)))), R), P, -1) == {}
print("n =", n, " deg P =", max(i + j for i, j in P), " deg R =", max(i + j for i, j in R), " terms R:", len(R))

# ---------- Bernstein coefficients on a box ----------
def grid(p):
    n = max(i for i, j in p); m = max(j for i, j in p)
    g = [[Fr(0)] * (m + 1) for _ in range(n + 1)]
    for (i, j), w in p.items():
        g[i][j] = Fr(w)
    return g

def shift(a, t0, h):                      # coefficients of p(t0 + h s) in s
    b = list(a); n = len(b) - 1
    for k in range(n):
        for i in range(n - 1, k - 1, -1):
            b[i] += t0 * b[i + 1]
    return [b[i] * h ** i for i in range(n + 1)]

def bern(a):                              # power basis on [0,1] -> Bernstein basis
    n = len(a) - 1
    return [sum(Fr(comb(k, i), comb(n, i)) * a[i] for i in range(k + 1)) for k in range(n + 1)]

def bernstein_min(p, u0, u1, v0, v1):
    g = grid(p)
    cols = [bern(shift([g[i][j] for i in range(len(g))], u0, u1 - u0)) for j in range(len(g[0]))]
    g = [[cols[j][i] for j in range(len(cols))] for i in range(len(g))]
    g = [bern(shift(row, v0, v1 - v0)) for row in g]
    return min(min(row) for row in g)

# ---------- the three charts ----------
# Region II (Y <= 1/2):  X = r Y,  R(rY, Y) / Y^L  on  (r,Y) in [0,1] x [0,1/2],  L = lowest degree of R
L = min(i + j for i, j in R)
print("lowest total degree of R (order of the zero at (0,0)):", L)
C1 = {}
for (i, j), w in R.items():
    C1[(i, i + j - L)] = C1.get((i, i + j - L), 0) + w
# Region III (X <= 1/2 <= Y): R itself on (X,Y) in [0,1/2] x [1/2,1]
# Region I (X >= 1/2): a = Y - X, b = 1 - Y, a = s t, b = s (1-t); R / s^md on (s,t) in [0,1/2] x [0,1]
g = grid(R)
g = [shift(row, Fr(1), Fr(1)) for row in g]                                   # Y -> 1 + Y'
cols = [shift([g[i][j] for i in range(len(g))], Fr(1), Fr(1)) for j in range(len(g[0]))]  # X -> 1 + X'
g = [[cols[j][i] for j in range(len(cols))] for i in range(len(g))]
AB = {}
for i, row in enumerate(g):                 # X' = -(a+b), Y' = -b
    for j, w in enumerate(row):
        if w == 0: continue
        for k in range(i + 1):
            key = (k, i - k + j)
            AB[key] = AB.get(key, 0) + (-1) ** (i + j) * comb(i, k) * w
AB = {k: w for k, w in AB.items() if w != 0}
md = min(i + j for i, j in AB)
print("order of the zero of R at (1,1) in (a,b):", md)
ST = {}
for (p_, q_), w in AB.items():
    for l in range(q_ + 1):
        key = (p_ + q_ - md, p_ + l)
        ST[key] = ST.get(key, 0) + w * comb(q_, l) * (-1) ** l
ST = {k: w for k, w in ST.items() if w != 0}

h = Fr(1, 2)
res = [("II : (r,Y) in [0,1]x[0,1/2], R(rY,Y)/Y^L", bernstein_min(C1, Fr(0), Fr(1), Fr(0), h)),
       ("III: (X,Y) in [0,1/2]x[1/2,1], R(X,Y)   ", bernstein_min(R, Fr(0), h, h, Fr(1))),
       ("I  : (s,t) in [0,1/2]x[0,1], R/s^md     ", bernstein_min(ST, Fr(0), h, Fr(0), Fr(1)))]
for name, mn in res:
    print(name, " smallest Bernstein coefficient =", mn, "=", float(mn), " positive:", mn > 0)
print("CERTIFIED" if all(mn > 0 for _, mn in res) else "FAILED")
