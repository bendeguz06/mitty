"""Cross-check statement.md's V and A against CGKP arXiv:1012.2888v1 eqs (3.8), (3.37)-(3.39), using
V = -(16 pi/(D-2)) Theta  (CGKP v1 eq (4.3) relation V' = -16pi/(D-2) Theta', applied to Theta), D = 5, Lambda = -6 g^2.
Transcribed from the v1 PDF (pages 11, 14):
  Theta0*Lambda = m A3/(8 pi Xa Xb) (1/Xa + 1/Xb + (D-3)/2 - (D-2)/(1+g^2 r^2))       (3.8)
  Theta = Theta0 - abq pi/(16 Xa^2 Xb^2 r^2) [2r^2 + a^2 + b^2 - g^2 (r^2(a^2+b^2) + 2a^2b^2)]
          - pi q^2 (a^2+b^2-2a^2b^2g^2)/(32 Xa^2 Xb^2 r^2)                               (3.39)
  2m = [(r^2+a^2)(r^2+b^2)(1+g^2r^2) + q^2 + 2abq]/r^2                                    (3.38)
  S = pi^2 [(r^2+a^2)(r^2+b^2)+abq]/(2 Xa Xb r)                                           (3.37)
Run: .venv/bin/python .../compute/confirm/source_crosscheck.py
"""
import sympy as sp
r, a, b, q, g = sp.symbols('r a b q g', positive=True)
pi = sp.pi
D = 5
Xa, Xb = 1 - a**2*g**2, 1 - b**2*g**2
A3 = 2*pi**2
Lam = -sp.Rational((D-1)*(D-2), 2)*g**2
m = ((r**2+a**2)*(r**2+b**2)*(1+g**2*r**2) + q**2 + 2*a*b*q)/(2*r**2)
Theta0 = m*A3/(8*pi*Xa*Xb)*(1/Xa + 1/Xb + sp.Rational(D-3, 2) - (D-2)/(1+g**2*r**2))/Lam
Theta = (Theta0 - a*b*q*pi/(16*Xa**2*Xb**2*r**2)*(2*r**2 + a**2 + b**2 - g**2*(r**2*(a**2+b**2) + 2*a**2*b**2))
         - pi*q**2*(a**2+b**2-2*a**2*b**2*g**2)/(32*Xa**2*Xb**2*r**2))
V_cgkp = -16*pi/(D-2)*Theta
S_cgkp = pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(2*Xa*Xb*r)

A_stmt = 2*pi**2*((r**2+a**2)*(r**2+b**2) + a*b*q)/(Xa*Xb*r)
V_stmt = (pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2 + (a**2+b**2)*(1-2*g**2*r**2) + a**2*b**2*g**2*(g**2*r**2-2))/(6*Xa**2*Xb**2*r**2)
          - pi**2*a*b*q*(-2*r**2 + (a**2+b**2)*(g**2*r**2-1) + 2*a**2*b**2*g**2)/(3*Xa**2*Xb**2*r**2)
          + pi**2*q**2*(a**2+b**2-2*a**2*b**2*g**2)/(6*Xa**2*Xb**2*r**2))
print("A_stmt - 4 S_cgkp == 0 :", sp.simplify(A_stmt - 4*S_cgkp) == 0)
d = sp.factor(sp.together(V_stmt - V_cgkp))
print("V_stmt - V_cgkp       =", d)

# Reading 2: Theta0 is the Kerr-AdS value as a function of r+ (m -> m0, the q = 0 horizon mass parameter).
m0 = (r**2+a**2)*(r**2+b**2)*(1+g**2*r**2)/(2*r**2)
Theta0b = m0*A3/(8*pi*Xa*Xb)*(1/Xa + 1/Xb + sp.Rational(D-3, 2) - (D-2)/(1+g**2*r**2))/Lam
Theta_b = Theta - Theta0 + Theta0b
V_b = -16*pi/(D-2)*Theta_b
print("Reading 2 (Theta0 with q=0 mass): V_stmt - V_cgkp =", sp.factor(sp.together(V_stmt - V_b)))

# Reading 2 differs from V_stmt only in the q-independent Kerr-AdS piece (by a factor 3/2), so the v1 (3.8)/(3.39)
# q-terms agree with statement.md exactly. Compare the q=0 piece with the published-CGKP Kerr-AdS formula
#   V = r A/(D-1) [1 + (1+g^2 r^2)/((D-2) r^2) sum_i a_i^2/Xi_i]   (CGKP published eq. for odd-D Kerr-AdS)
V_kads = r*A_stmt.subs(q, 0)/4*(1 + (1+g**2*r**2)/(3*r**2)*(a**2/Xa + b**2/Xb))
print("V_stmt(q=0) - V_KerrAdS(published form) =", sp.simplify(V_stmt.subs(q, 0) - V_kads))
print("V0 from v1 (3.8) reading / V_stmt(q=0) =", sp.simplify((-16*pi/(D-2)*Theta0b)/V_stmt.subs(q, 0)))
