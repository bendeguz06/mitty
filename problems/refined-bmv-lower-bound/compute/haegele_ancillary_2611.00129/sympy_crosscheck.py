"""Independent cross-check of the certificate with the computer-algebra system SymPy.

Usage:  python3 sympy_crosscheck.py 3      (case (n,m) = (3,3))
        python3 sympy_crosscheck.py 4      (case (n,m) = (4,3); about 15 minutes)

The script rebuilds, with SymPy's own polynomial arithmetic and independently of
bmv_certificate.py, the polynomial P_n of Section 4, divides it by (Y-X)^2 (1-Y)^2,
determines the orders omega_0, omega_1 of the zeros of R_n at (0,0) and (1,1),
forms the three chart polynomials of Lemma 7 by symbolic substitution, and prints
the smallest Bernstein coefficient on each box.  If bmv_certificate.py is in the
same folder, it also compares R_n coefficient by coefficient.
Requires: Python 3, sympy.
"""
import sys
import os
from fractions import Fraction
from math import comb
from sympy import symbols, Rational, binomial, expand, Poly, div, cancel

n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
assert n in (3, 4)
k = 1 if n == 3 else 3            # x = X^k, y = Y^k
N = binomial(n + 2, 2)
X, Y, a, b, s, t, r = symbols('X Y a b s t r')


def Delta(P, Q, R):
    """Delta(P^k, Q^k, R^k) with Delta(x,y,z) = h_n(x,y,z)/N - (xyz)^(n/3)."""
    h = sum((P ** k) ** c1 * (Q ** k) ** c2 * (R ** k) ** (n - c1 - c2)
            for c1 in range(n + 1) for c2 in range(n + 1 - c1))
    return expand(h / N - (P * Q * R) ** (k * n // 3))


dx, dy, D0 = Delta(X, X, 1), Delta(Y, Y, 1), Delta(X, Y, 1)
Q = expand(Delta(Y, Y, X) * Delta(1, 1, X) + Delta(X, X, Y) * Delta(1, 1, Y))
D = expand(D0 ** 2 - dx * dy)
Tp = expand(D0 * (dx + dy) + 2 * dx * dy)
P = Poly(expand(Q * Tp ** 2 - D ** 2 * (dx + dy) ** 2), X, Y)
print(f"n = {n}: total degree of P_n = {P.total_degree()}")

R, rem = div(P, Poly(expand((Y - X) ** 2 * (1 - Y) ** 2), X, Y))
assert rem.is_zero, "P_n is not divisible by (Y-X)^2 (1-Y)^2"
print(f"P_n = (Y-X)^2 (1-Y)^2 R_n;  total degree of R_n = {R.total_degree()}, nonzero coefficients = {len(R.terms())}")

om0 = min(sum(m) for m, _ in R.terms())
Rab = Poly(expand(R.as_expr().subs({X: 1 - a - b, Y: 1 - b}, simultaneous=True)), a, b)
om1 = min(sum(m) for m, _ in Rab.terms())
print(f"omega_0 (zero at (0,0)) = {om0},  omega_1 (zero at (1,1), in a=Y-X, b=1-Y) = {om1}")

# optional comparison with the pure-Python certificate
here = os.path.dirname(os.path.abspath(__file__))
cert = os.path.join(here, "bmv_certificate.py")
if os.path.exists(cert):
    src = open(cert).read()
    g = {}
    argv, sys.argv = sys.argv, ["bmv_certificate.py", str(n)]
    exec(src[:src.index('print("n ="')], g)
    sys.argv = argv
    mine = {m: c for m, c in R.terms()}
    same = set(mine) == set(g["R"]) and all(
        Rational(g["R"][m].numerator, g["R"][m].denominator) == mine[m] for m in mine)
    print("R_n identical to the one built by bmv_certificate.py:", same)


def bernstein_min(expr, u, v, u0, u1, v0, v1):
    """Smallest tensor-product Bernstein coefficient of expr(u,v) on [u0,u1] x [v0,v1]."""
    p = Poly(expand(expr.subs({u: u0 + (u1 - u0) * u, v: v0 + (v1 - v0) * v}, simultaneous=True)), u, v)
    du, dv = p.degree(u), p.degree(v)
    c = [[Fraction(0)] * (dv + 1) for _ in range(du + 1)]
    for (i, j), w in p.terms():
        c[i][j] = Fraction(int(w.p), int(w.q))
    # b_I = sum_{i<=I} C(I,i)/C(du,i) a_i, first in u, then in v
    c = [[sum(Fraction(comb(I, i), comb(du, i)) * c[i][j] for i in range(I + 1)) for j in range(dv + 1)]
         for I in range(du + 1)]
    c = [[sum(Fraction(comb(J, j), comb(dv, j)) * row[j] for j in range(J + 1)) for J in range(dv + 1)]
         for row in c]
    return min(min(row) for row in c)


half = Rational(1, 2)
charts = [
    ("I   (s,t) in [0,1/2]x[0,1],  R/s^omega_1",
     cancel(Rab.as_expr().subs({a: s * t, b: s * (1 - t)}, simultaneous=True) / s ** om1), s, t, (0, half, 0, 1)),
    ("II  (r,Y) in [0,1]x[0,1/2],  R(rY,Y)/Y^omega_0",
     cancel(R.as_expr().subs(X, r * Y) / Y ** om0), r, Y, (0, 1, 0, half)),
    ("III (X,Y) in [0,1/2]x[1/2,1], R", R.as_expr(), X, Y, (0, half, half, 1)),
]
ok = True
for name, e, u, v, box in charts:
    m = bernstein_min(e, u, v, *box)
    ok &= m > 0
    print(f"chart {name}: smallest Bernstein coefficient = {m} = {float(m):.6e}")
print("ALL BERNSTEIN COEFFICIENTS POSITIVE" if ok else "FAILED")
