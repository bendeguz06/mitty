"""Exact (Fraction) checks of the CCLP thermodynamic formulas.

Run: .venv/bin/python problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/exact_checks.py

Uses forward-mode automatic differentiation over Fractions (exact) on the 5 parameters
(r, a, b, q, g) to compute
  T  = (dM/dS)   at fixed Ja, Jb, Q, P
  V  = (dM/dP)   at fixed S, Ja, Jb, Q
from the CCLP charges (CCLP hep-th/0506029, CGKP 1012.2888 eq (3.37)):
  M  = pi m (2Xa+2Xb-XaXb)/(4Xa^2Xb^2) + pi q a b g^2 (Xa+Xb)/(2 Xa^2 Xb^2)
  Ja = pi (2 a m + q b (1+a^2 g^2)) / (4 Xa^2 Xb)
  Jb = pi (2 b m + q a (1+b^2 g^2)) / (4 Xb^2 Xa)
  Q  = sqrt3 pi q / (4 Xa Xb)          (we hold q/(Xa Xb) fixed; constant irrelevant)
  S  = pi^2 [(r^2+a^2)(r^2+b^2)+abq] / (2 Xa Xb r)
  P  = 3 g^2 / (4 pi)                  (D=5, G=1)
pi is carried as a formal symbol: every quantity is (rational) * pi^k, so we strip pi powers by hand.
"""
from fractions import Fraction as Fr
import random, sys

NV = 5  # r a b q g


class D:
    __slots__ = ("v", "d")

    def __init__(self, v, d=None):
        self.v = Fr(v)
        self.d = d if d is not None else [Fr(0)] * NV

    @staticmethod
    def var(v, i):
        d = [Fr(0)] * NV
        d[i] = Fr(1)
        return D(v, d)

    def _c(self, o):
        return o if isinstance(o, D) else D(o)

    def __add__(s, o):
        o = s._c(o); return D(s.v + o.v, [x + y for x, y in zip(s.d, o.d)])
    __radd__ = __add__

    def __neg__(s):
        return D(-s.v, [-x for x in s.d])

    def __sub__(s, o):
        return s + (-s._c(o))

    def __rsub__(s, o):
        return s._c(o) - s

    def __mul__(s, o):
        o = s._c(o); return D(s.v * o.v, [s.v * y + o.v * x for x, y in zip(s.d, o.d)])
    __rmul__ = __mul__

    def __truediv__(s, o):
        o = s._c(o)
        return D(s.v / o.v, [(x * o.v - s.v * y) / (o.v * o.v) for x, y in zip(s.d, o.d)])

    def __rtruediv__(s, o):
        return s._c(o) / s

    def __pow__(s, n):
        r = D(1)
        for _ in range(n):
            r = r * s
        return r


def solve(Mx, rhs):
    n = len(Mx)
    A = [row[:] + [rhs[i]] for i, row in enumerate(Mx)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c] != 0)
        A[c], A[p] = A[p], A[c]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c] / A[c][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]


def charges(r, a, b, q, g):
    Xa = 1 - a * a * g * g
    Xb = 1 - b * b * g * g
    m = ((r * r + a * a) * (r * r + b * b) * (1 + g * g * r * r) + q * q + 2 * a * b * q) / (r * r) / 2
    # pi-stripped: M/pi, Ja/pi, Jb/pi, Qhat, S/pi^2, P*pi
    M = m * (2 * Xa + 2 * Xb - Xa * Xb) / (4 * Xa * Xa * Xb * Xb) + q * a * b * g * g * (Xa + Xb) / (2 * Xa * Xa * Xb * Xb)
    Ja = (2 * a * m + q * b * (1 + a * a * g * g)) / (4 * Xa * Xa * Xb)
    Jb = (2 * b * m + q * a * (1 + b * b * g * g)) / (4 * Xb * Xb * Xa)
    Qh = q / (Xa * Xb)
    S = ((r * r + a * a) * (r * r + b * b) + a * b * q) / (2 * Xa * Xb * r)
    P = 3 * g * g / 4
    return M, Ja, Jb, Qh, S, P


def formulas(r, a, b, q, g):
    """Statement formulas, pi stripped: A/pi^2, V/pi^2, T*pi (statement), T*pi (with 2 r^2)."""
    Xa = 1 - a * a * g * g; Xb = 1 - b * b * g * g
    s = a * a + b * b; p = a * a * b * b
    A = 2 * ((r * r + a * a) * (r * r + b * b) + a * b * q) / (Xa * Xb * r)
    V = ((r*r+a*a)*(r*r+b*b)*(3*r*r + s*(1-2*g*g*r*r) + p*g*g*(g*g*r*r-2)) / (6*Xa**2*Xb**2*r*r)
         - a*b*q*(-2*r*r + s*(g*g*r*r-1) + 2*p*g*g) / (3*Xa**2*Xb**2*r*r)
         + q*q*(s - 2*p*g*g) / (6*Xa**2*Xb**2*r*r))
    den = 2 * r * ((r*r+a*a)*(r*r+b*b) + a*b*q)
    T_stmt = (r**4 * (1 + g*g*(r*r + s)) - (a*b+q)**2) / den
    T_fix = (r**4 * (1 + g*g*(2*r*r + s)) - (a*b+q)**2) / den
    return A, V, T_stmt, T_fix


def rnd():
    return Fr(random.randint(-40, 40), random.randint(1, 23))


def main():
    random.seed(1)
    ok_A = ok_V = ok_Tfix = ok_Tstmt = ok_hor = 0
    N = 40
    for t in range(N):
        while True:
            r = abs(rnd()) + Fr(1, 7); g = abs(rnd()) / 3 + Fr(1, 11)
            a = rnd() / 5; b = rnd() / 5; q = rnd()
            if a*a*g*g < 1 and b*b*g*g < 1 and a*b*q != 0:
                break
        x = [D.var(v, i) for i, v in enumerate((r, a, b, q, g))]
        M, Ja, Jb, Qh, S, P = charges(*x)
        # Jacobian of (S,Ja,Jb,Qh,P) wrt params, then dM in those coords
        J = [S.d, Ja.d, Jb.d, Qh.d, P.d]
        JT = [[J[i][k] for i in range(5)] for k in range(5)]  # JT * c = gradM
        c = solve(JT, M.d)  # dM = c0 dS + c1 dJa + c2 dJb + c3 dQh + c4 dP
        # pi bookkeeping: T = (pi M')/(pi^2 S') -> T*pi = c0 ; V = pi M'/(P*pi / pi) = pi^2 * c4
        A, V, Ts, Tf = formulas(r, a, b, q, g)
        ok_V += (c[4] == V)
        ok_Tfix += (c[0] == Tf)
        ok_Tstmt += (c[0] == Ts)
        ok_A += (4 * S.v == A)
        # horizon: largest root of Delta(x)=P(x)/x - P(y)/y (x=r^2) iff B(y)>=0 ; check via factorisation
        y = r * r; s = a*a + b*b
        def Pp(xx):
            return (xx + a*a) * (xx + b*b) * (1 + g*g*xx) + q*q + 2*a*b*q
        for _ in range(3):
            xx = abs(rnd()) + Fr(1, 3)
            lhs = Pp(xx) / xx - Pp(y) / y
            Bx = g*g*xx*y*(xx + y + s) + xx*y - (a*b + q)**2
            rhs = (xx - y) * Bx / (xx * y)
            ok_hor += (lhs == rhs)
    print(f"points={N}")
    print(f"A = 4S matches: {ok_A}/{N}")
    print(f"V(statement) == dM/dP|S,J,Q : {ok_V}/{N}")
    print(f"T(statement, coefficient g^2(r^2+a^2+b^2)) == dM/dS : {ok_Tstmt}/{N}")
    print(f"T(corrected, coefficient g^2(2r^2+a^2+b^2)) == dM/dS : {ok_Tfix}/{N}")
    print(f"Delta factorisation identity: {ok_hor}/{3*N}")


if __name__ == "__main__":
    main()
