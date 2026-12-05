"""Exact rational checks of every algebraic identity used in solverB.md.
Stdlib only.  Run: .venv/bin/python check_identities.py"""
import random
from fractions import Fraction as F
random.seed(12345)
def rq(lo=-5, hi=5):
    return F(random.randint(lo*1000, hi*1000), random.randint(1, 997))
N_TRIALS = 3000
cnt = {}
def ok(name, cond):
    assert cond, name
    cnt[name] = cnt.get(name, 0) + 1

def Pfun(x, r, a, g): return r*r*(x*x - r*r - a*a) - g*(x - a)**2
for _ in range(N_TRIALS):
    M, a, Q, r, x, p, u, e, ap = (rq() for _ in range(9))
    if r == 0 or p == 0: continue
    g = 2*M*r - Q*Q
    Delta = r*r - 2*M*r + a*a + Q*Q
    # I0: r^2 * LHS(4) at T = 2 p x equals -4 p^2 P(x)   (p stands for pi)
    T = 2*p*x
    lhs4 = -(1 - g/r**2)*T**2 - 4*p*a*g/r**2*T + 4*p**2*(r*r + a*a + a*a*g/r**2)
    ok('I0 eq4 <-> P', r*r*lhs4 == -4*p*p*Pfun(x, r, a, g))
    # I0b: P expanded form (r^2-g)x^2 + 2 a g x - (r^4 + a^2 r^2 + a^2 g)
    ok('I0b P expanded', Pfun(x, r, a, g) == (r*r - g)*x*x + 2*a*g*x - (r**4 + a*a*r*r + a*a*g))
    # I1: discriminant/4
    ok('I1 disc', (a*g)**2 + (r*r - g)*(r**4 + a*a*r*r + a*a*g) == r**4*Delta)
    # I4: P = P_e - e (x-a)^2 where Q^2 = M^2 - a^2 - e, g_e = 2Mr - M^2 + a^2
    Q2 = M*M - a*a - e; g2 = 2*M*r - Q2; ge = 2*M*r - M*M + a*a
    ok('I4 P=Pe-e(x-a)^2', Pfun(x, r, a, g2) == Pfun(x, r, a, ge) - e*(x - a)**2)
    # I2,I3: with r = M + u
    rr = M + u; ge = 2*M*rr - M*M + a*a; b = M - a
    ok('ge formula', ge == M*M + 2*M*u + a*a)
    X = rr + M
    ok('I2 Pe(r+M)', Pfun(X, rr, a, ge) == -b*b*(2*u*u + 2*u*b + 2*M*u + b*b))
    dPe = 2*(rr*rr - ge)*X + 2*a*ge
    ok('I3 Pe\'(r+M)', dPe == 2*u*(rr*rr - b*b) + 2*a*b*b)
    ok('lead coeff Pe', rr*rr - ge == u*u - a*a)
    ok('Pe(2M)', Pfun(2*M, rr, a, ge) == -b**4 - 4*M*b*b*u - (2*M*M + a*a)*u*u - 4*M*u**3 - u**4)
    ok('Pe(0)', Pfun(0, rr, a, ge) == -(rr**4 + a*a*rr*rr + a*a*ge))
    # I7: P_{a'}(x) - P_a(x), y = x - a
    y = x - a
    ok('I7 a-difference', Pfun(x, r, ap, g) - Pfun(x, r, a, g) ==
       (ap - a)*(2*(g*y - a*r*r) - (r*r + g)*(ap - a)))
    # I8: r * P_r/2 - P = s y^2 - r^4, s = M r - Q^2
    Pr_half = r*(x*x - 2*r*r - a*a) - M*(x - a)**2
    ok('I8 Pr def', 2*Pr_half == 2*r*x*x - 4*r**3 - 2*a*a*r - 2*M*(x - a)**2)
    ok('I8 critical', r*Pr_half - Pfun(x, r, a, g) == (M*r - Q*Q)*y*y - r**4)
    ok('s+Mr=g', (M*r - Q*Q) + M*r == g)
    # I5, I6: closed form x1 = N/D with sqrtDelta = S rational: choose Q^2 accordingly
    S = abs(rq())
    Q2 = S*S - r*r + 2*M*r - a*a; g = 2*M*r - Q2
    ok('Delta=S^2', r*r - 2*M*r + a*a + Q2 == S*S)
    Nn = r**4 + a*a*(r*r + g); D = r*r*S + a*g
    ok('I6', (r*r - g)*Nn == (r*r*S - a*g)*D)
    ok('I6b', (r*r - g)*Nn == r**4*S*S - a*a*g*g)
    if D != 0:
        x1 = Nn/D
        ok('I5 P(N/D)=0', Pfun(x1, r, a, g) == 0)
        ok('Px at x1', 2*(r*r - g)*x1 + 2*a*g == 2*r*r*S)
        if r*r != g:
            x2 = (a*g + r*r*S)/(g - r*r)
            ok('other root', Pfun(x2, r, a, g) == 0)
            ok('x1 alt form', x1 == (r*r*S - a*g)/(r*r - g))
    # I9 horizon: Delta = 0 => g = r^2 + a^2, N = (r^2+a^2)^2, D = a(r^2+a^2)
    Q2 = -r*r + 2*M*r - a*a; g = 2*M*r - Q2
    ok('I9 g', g == r*r + a*a)
    ok('I9 N', r**4 + a*a*(r*r + g) == (r*r + a*a)**2)
    ok('I9 y-term', 2*(g*(r*r/a if a else 0) - a*r*r) == (2*r**4/a if a else 0) or a == 0)
    # extremal Kerr closed form: a=M, Q=0, root x = r + M
    g = 2*M*r
    ok('extremal Kerr root', Pfun(r + M, r, M, g) == 0)
for k, v in cnt.items(): print(f'{k:22s} {v} exact checks passed')
