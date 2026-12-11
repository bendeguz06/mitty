"""Independent first-law check that statement.md's V is the thermodynamic volume V = (dE/dP)_{S,J_a,J_b,Q}.
Data: CGKP arXiv:1012.2888v1 eq (3.37)-(3.38) (= CCLP), with T corrected to g^2(2r^2+a^2+b^2) (tested both).
P = -Lambda/(8 pi) = 3 g^2/(4 pi) (D=5, Lambda = -6 g^2).  Checks that the 1-form
   dE - T dS - Om_a dJ_a - Om_b dJ_b - Phi dQ - V dP
vanishes identically in the coordinates (r, a, b, q, g) (m eliminated by (3.38)), exactly at random rational points.
Run: .venv/bin/python .../compute/confirm/first_law_check.py
"""
import random
import sympy as sp
r, a, b, q, g = sp.symbols('r a b q g', positive=True)
pi, s3 = sp.pi, sp.sqrt(3)
Xa, Xb = 1 - a**2*g**2, 1 - b**2*g**2
m = ((r**2+a**2)*(r**2+b**2)*(1+g**2*r**2) + q**2 + 2*a*b*q)/(2*r**2)
den = (r**2+a**2)*(r**2+b**2) + a*b*q
E = (m*pi*(2*Xa + 2*Xb - Xa*Xb) + 2*pi*q*a*b*g**2*(Xa + Xb))/(4*Xa**2*Xb**2)
S = pi**2*den/(2*Xa*Xb*r)
Ja = pi*(2*a*m + q*b*(1 + a**2*g**2))/(4*Xa**2*Xb)
Jb = pi*(2*b*m + q*a*(1 + b**2*g**2))/(4*Xb**2*Xa)
Q = s3*pi*q/(4*Xa*Xb)
T_fix = (r**4*(1 + g**2*(2*r**2 + a**2 + b**2)) - (a*b + q)**2)/(2*pi*r*den)
T_typo = (r**4*(1 + g**2*(r**2 + a**2 + b**2)) - (a*b + q)**2)/(2*pi*r*den)
Phi = s3*q*r**2/den
Oa = (a*(r**2+b**2)*(1+g**2*r**2) + b*q)/den
Ob = (b*(r**2+a**2)*(1+g**2*r**2) + a*q)/den
P = -(-6*g**2)/(8*pi)   # P = -Lambda/(8 pi), Lambda = -(D-1)(D-2) g^2/2 = -6 g^2  =>  P = 3 g^2/(4 pi)
V_stmt = (pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2 + (a**2+b**2)*(1-2*g**2*r**2) + a**2*b**2*g**2*(g**2*r**2-2))/(6*Xa**2*Xb**2*r**2)
          - pi**2*a*b*q*(-2*r**2 + (a**2+b**2)*(g**2*r**2-1) + 2*a**2*b**2*g**2)/(3*Xa**2*Xb**2*r**2)
          + pi**2*q**2*(a**2+b**2-2*a**2*b**2*g**2)/(6*Xa**2*Xb**2*r**2))
X = [r, a, b, q, g]
rng = random.Random(3)
for T, name in [(T_fix, "T corrected (2r^2)"), (T_typo, "T as printed (r^2)")]:
    bad = 0
    for _ in range(15):
        pt = {r: sp.Rational(rng.randint(1, 40), rng.randint(1, 20)), a: sp.Rational(rng.randint(-9, 9), 37),
              b: sp.Rational(rng.randint(-9, 9), 41), q: sp.Rational(rng.randint(-50, 50), 13), g: sp.Rational(rng.randint(1, 30), 31)}
        for x in X:
            comp = (sp.diff(E, x) - T*sp.diff(S, x) - Oa*sp.diff(Ja, x) - Ob*sp.diff(Jb, x) - Phi*sp.diff(Q, x) - V_stmt*sp.diff(P, x)).subs(pt)
            if sp.nsimplify(sp.simplify(comp)) != 0:
                bad += 1
    print(f"{name}: nonzero 1-form components at 15 random rational points x 5 directions: {bad}")
