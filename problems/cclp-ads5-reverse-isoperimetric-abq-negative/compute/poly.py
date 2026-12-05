"""Tiny exact multivariate polynomial arithmetic (dict exponent-tuple -> Fraction) and the
reduced RII polynomial F.

With r+ = 1 (scaling), N = (1+a^2)(1+b^2)+abq = A Xa Xb/(2 pi^2),
W = 3 Xa^2 Xb^2 * (2V/pi^2), so
   R^12 = (2V/pi^2)^3 / (A/2pi^2)^4 = W^3 / (27 N^4 Xa^2 Xb^2),
   R >= 1  <=>  F := W^3 - 27 N^4 Xa^2 Xb^2 >= 0   (given W>0, N>0).
Variables: (a, b, q, G) with G = g^2.
"""
from fractions import Fraction as Fr

VARS = ("a", "b", "q", "G")
NV = len(VARS)


def P(d):
    return {k: Fr(v) for k, v in d.items() if v != 0}


def const(c):
    return P({(0,) * NV: c})


def var(i):
    e = [0] * NV; e[i] = 1
    return P({tuple(e): 1})


def add(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, 0) + v
    return {k: v for k, v in r.items() if v != 0}


def scal(c, p):
    return {k: c * v for k, v in p.items() if c * v != 0}


def mul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}


def pw(p, n):
    r = const(1)
    for _ in range(n):
        r = mul(r, p)
    return r


def ev(p, vals):
    tot = Fr(0)
    for k, v in p.items():
        t = v
        for x, e in zip(vals, k):
            if e:
                t *= Fr(x) ** e
        tot += t
    return tot


a, b, q, G = (var(i) for i in range(NV))
one = const(1)
a2 = mul(a, a); b2 = mul(b, b)
s = add(a2, b2); p = mul(a2, b2); abq = mul(mul(a, b), q)
Xa = add(one, scal(-1, mul(G, a2)))
Xb = add(one, scal(-1, mul(G, b2)))
N = add(mul(add(one, a2), add(one, b2)), abq)
W = add(
    mul(mul(add(one, a2), add(one, b2)),
        add(const(3), mul(s, add(one, scal(-2, G))), mul(mul(p, G), add(G, const(-2))))),
    scal(-2, mul(abq, add(const(-2), mul(s, add(G, const(-1))), scal(2, mul(p, G))))),
    mul(mul(q, q), add(s, scal(-2, mul(p, G)))),
)
F = add(pw(W, 3), scal(-27, mul(pw(N, 4), mul(pw(Xa, 2), pw(Xb, 2)))))
# horizon (corrected, r+=1): H := 1 + G(2 + a^2 + b^2) - (ab+q)^2 >= 0
H = add(one, mul(G, add(const(2), s)), scal(-1, pw(add(mul(a, b), q), 2)))
