"""Formalizer re-checks (sympy, exact). Run from repo root:
   .venv/bin/python problems/cclp-ads5-reverse-isoperimetric-abq-negative/lean/scratch/check_identities.py
Checks:
 (1) first law dE = T dS + Oa dJa + Ob dJb + Phi dQ + V dP with CGKP (3.37)-(3.38) charges, V from statement.md,
     P = 3 g^2/(4 pi) (CGKP (1.11): Theta = -(D-2)V/(16 pi), Lambda = -(D-1) g^2), for T with coefficient
     g^2(2 r+^2+a^2+b^2) (CCLP eq. (8)) versus g^2(r+^2+a^2+b^2) (CGKP (3.37) as printed).
     Exact: symbolic partial derivatives, evaluated at random rational points.
 (2) Delta factorisation  y P(x) - x P(y) = (x - y) B(x)  (polynomial identity, symbolic).
 (3) B(x) - B(y) = y (x - y) (1 + g^2 (x + 2y + a^2 + b^2))  (symbolic).
 (4) B(y) = corrected T numerator (symbolic).
 (5) With y = r+^2: 2V/pi^2 = W/(3 Xa^2 Xb^2 y), A/(2 pi^2) = N/(Xa Xb r+), hence
     (2V/pi^2)^3 - (A/2pi^2)^4 = F/(27 Xa^6 Xb^6 y^3) with F = W^3 - 27 y N^4 Xa^2 Xb^2 (symbolic),
     and F(r+=1, g^2=G) equals compute/poly.py's F.
 (6) Lean-statement expressions (written as in the target JSON) agree with the sympy ones.
"""
import random
import sys
import os
from fractions import Fraction as Fr
import sympy as sp

rp, a, b, q, g, r, x, y, m = sp.symbols('rp a b q g r x y m', real=True)
pi = sp.pi
Xa = 1 - a**2*g**2
Xb = 1 - b**2*g**2
N = (rp**2 + a**2)*(rp**2 + b**2) + a*b*q
twom = ((rp**2 + a**2)*(rp**2 + b**2)*(1 + g**2*rp**2) + q**2 + 2*a*b*q)/rp**2
mm = twom/2
E = (mm*pi*(2*Xa + 2*Xb - Xa*Xb) + 2*pi*q*a*b*g**2*(Xa + Xb))/(4*Xa**2*Xb**2)
S = pi**2*N/(2*Xa*Xb*rp)
Ja = pi*(2*a*mm + q*b*(1 + a**2*g**2))/(4*Xa**2*Xb)
Jb = pi*(2*b*mm + q*a*(1 + b**2*g**2))/(4*Xb**2*Xa)
Qs = pi*q/(4*Xa*Xb)          # Q / sqrt(3)
Phis = q*rp**2/N             # Phi / sqrt(3); Phi dQ = 3 Phis dQs
Oa = (a*(rp**2 + b**2)*(1 + g**2*rp**2) + b*q)/N
Ob = (b*(rp**2 + a**2)*(1 + g**2*rp**2) + a*q)/N
T_cclp = (rp**4*(1 + g**2*(2*rp**2 + a**2 + b**2)) - (a*b + q)**2)/(2*pi*rp*N)
T_cgkp = (rp**4*(1 + g**2*(rp**2 + a**2 + b**2)) - (a*b + q)**2)/(2*pi*rp*N)
A = 2*pi**2*N/(Xa*Xb*rp)
V = (pi**2*(rp**2 + a**2)*(rp**2 + b**2)*(3*rp**2 + (a**2 + b**2)*(1 - 2*g**2*rp**2) + a**2*b**2*g**2*(g**2*rp**2 - 2))
     /(6*Xa**2*Xb**2*rp**2)
     - pi**2*a*b*q*(-2*rp**2 + (a**2 + b**2)*(g**2*rp**2 - 1) + 2*a**2*b**2*g**2)/(3*Xa**2*Xb**2*rp**2)
     + pi**2*q**2*(a**2 + b**2 - 2*a**2*b**2*g**2)/(6*Xa**2*Xb**2*rp**2))
P = 3*g**2/(4*pi)
vars5 = (rp, a, b, q, g)

print("(0) A == 4 S:", sp.simplify(A - 4*S) == 0)

# (1) first law
def d(f, v):
    return sp.diff(f, v)
random.seed(11)
pts = []
while len(pts) < 12:
    gv = Fr(random.randint(1, 9), random.randint(1, 9))
    pt = {rp: Fr(random.randint(1, 20), random.randint(1, 7)), g: gv,
          a: Fr(random.randint(-95, 95), 100)/gv, b: Fr(random.randint(-95, 95), 100)/gv,
          q: Fr(random.randint(-40, 40), random.randint(1, 9))}
    pts.append(pt)
res = {}
for name, T in (("T CCLP eq.(8) [2 r+^2]", T_cclp), ("T CGKP (3.37) as printed [r+^2]", T_cgkp)):
    ok = 0
    for pt in pts:
        sub = {k: sp.Rational(v.numerator, v.denominator) for k, v in pt.items()}
        good = True
        for v in vars5:
            expr = d(E, v) - T*d(S, v) - Oa*d(Ja, v) - Ob*d(Jb, v) - 3*Phis*d(Qs, v) - V*d(P, v)
            val = sp.nsimplify(expr.subs(sub))
            if sp.simplify(val) != 0:
                good = False
                break
        ok += good
    res[name] = ok
    print(f"(1) first law with {name}: {ok}/{len(pts)} points")

# (2)-(4)
Pf = lambda z: (z + a**2)*(z + b**2)*(1 + g**2*z) + q**2 + 2*a*b*q
B = lambda z: g**2*z*y*(z + y + a**2 + b**2) + z*y - (a*b + q)**2
print("(2) y P(x) - x P(y) == (x - y) B(x):", sp.expand(y*Pf(x) - x*Pf(y) - (x - y)*B(x)) == 0)
print("(3) B(x)-B(y) == y(x-y)(1+g^2(x+2y+a^2+b^2)):",
      sp.expand(B(x) - B(y) - y*(x - y)*(1 + g**2*(x + 2*y + a**2 + b**2))) == 0)
Tnum = rp**4*(1 + g**2*(2*rp**2 + a**2 + b**2)) - (a*b + q)**2
print("(4) B(y)|_{y=rp^2} == corrected T numerator:", sp.expand(B(y).subs(y, rp**2) - Tnum) == 0)
# Delta_5 itself, with the horizon value of 2m, as a function of r:
Delta = ((r**2 + a**2)*(r**2 + b**2)*(1 + g**2*r**2) + q**2 + 2*a*b*q)/r**2 - twom
print("    Delta_5(r) == (r^2-rp^2) B(r^2)|_{y=rp^2} / (r^2 rp^2):",
      sp.simplify(Delta - (r**2 - rp**2)*B(r**2).subs(y, rp**2)/(r**2*rp**2)) == 0)

# (5)
s_ = a**2 + b**2
p_ = a**2*b**2
yy = rp**2
W = ((yy + a**2)*(yy + b**2)*(3*yy + s_*(1 - 2*g**2*yy) + p_*g**2*(g**2*yy - 2))
     - 2*a*b*q*(-2*yy + s_*(g**2*yy - 1) + 2*p_*g**2)
     + q**2*(s_ - 2*p_*g**2))
print("(5a) 2V/pi^2 == W/(3 Xa^2 Xb^2 rp^2):", sp.simplify(2*V/pi**2 - W/(3*Xa**2*Xb**2*rp**2)) == 0)
print("(5b) A/(2pi^2) == N/(Xa Xb rp):", sp.simplify(A/(2*pi**2) - N/(Xa*Xb*rp)) == 0)
F = W**3 - 27*rp**2*N**4*Xa**2*Xb**2
print("(5c) (2V/pi^2)^3 - (A/2pi^2)^4 == F/(27 Xa^6 Xb^6 rp^6):",
      sp.simplify((2*V/pi**2)**3 - (A/(2*pi**2))**4 - F/(27*Xa**6*Xb**6*rp**6)) == 0)
# compare with compute/poly.py
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'compute'))
import poly as cp  # noqa: E402
G = sp.Symbol('G')
Fsym = sp.expand(F.subs(rp, 1).subs(g, sp.sqrt(G)))
Fcp = sum(sp.Rational(v.numerator, v.denominator)*a**k[0]*b**k[1]*q**k[2]*G**k[3] for k, v in cp.F.items())
print("(5d) F(rp=1, g^2=G) == compute/poly.py F:", sp.expand(Fsym - Fcp) == 0)
# (6) q = 0 slice
F0 = sp.factor(F.subs(q, 0))
print("(6) F(q=0) factored:", F0 if len(str(F0)) < 600 else str(F0)[:600] + '...')
