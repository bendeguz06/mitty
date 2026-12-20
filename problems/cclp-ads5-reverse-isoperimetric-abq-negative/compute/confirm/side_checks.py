"""Side checks (sympy, exact): hypotheses usage, N>0 on the outer-horizon domain, GJN expansion.
Run: .venv/bin/python problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/confirm/side_checks.py
"""
import time
import sympy as sp

t0 = time.time()
a, b, q, G, eps, e5, x, s = sp.symbols('a b q G eps e5 x s', real=True)
Xa, Xb = 1 - G * a**2, 1 - G * b**2
al, be = 1 + a**2, 1 + b**2
N = al * be + a * b * q
Xq = al**2 + (al * b + a * q)**2
Yq = be**2 + (be * a + b * q)**2
u, v, w = al * be * Xa * Xb, Xb * Xq, Xa * Yq
W = u + v + w
R12 = W**3 / (27 * N**4 * Xa**2 * Xb**2)
LB = 1 + q**2 * ((a**2 + b**2) * N**2 + a**2 * b**2 * q**2) / N**4

# 1. GJN: a = b = eps, q = e5 (r+ = 1), any G.
ser_R = sp.series(R12.subs({a: eps, b: eps, q: e5}), eps, 0, 4).removeO()
ser_L = sp.series(LB.subs({a: eps, b: eps, q: e5}), eps, 0, 4).removeO()
print("R^12 series (a=b=eps,q=e5):", sp.factor(sp.expand(ser_R)))
print("LB   series (a=b=eps,q=e5):", sp.factor(sp.expand(ser_L)))
print("difference to O(eps^3):", sp.simplify(ser_R - ser_L))

# 2. N > 0 on the corrected outer-horizon domain (r+=1): |ab+q| <= h, h^2 = 1 + G(2+s), G a^2<1, G b^2<1.
# N = 1 + s + ab*t with t = ab+q, |t|<=h, so N >= 1 + s - |ab| h. Need (1+s)^2 > a^2 b^2 h^2.
# a^2 b^2 h^2 = a^2b^2 + a^2b^2 G (2+s); a^2 b^2 G < |ab| when ab != 0 (since G a^2 < 1, G b^2 < 1 => (G|ab|)^2 < 1).
# So suffices: (1+s)^2 - x^2 - x(2+s) > 0 for 0 <= x = |ab| <= s/2.
f = (1 + s)**2 - x**2 - x * (2 + s)
# substitute s = 2x + y, y >= 0, x >= 0
fy = sp.expand(f.subs(s, 2 * x + sp.Symbol('y')))
print("(1+s)^2 - x^2 - x(2+s) with s=2x+y:", fy, " (all coefficients >= 0 and constant 1 => >0 for x,y>=0)")
P = sp.Poly(fy, x, sp.Symbol('y'))
print("   all coeffs nonnegative:", all(c >= 0 for c in P.coeffs()))
# The probe writes 'a^2 b^2 G < ab'; correct form is '< |ab|' (ab may be negative). Harmless.

# 3. Which hypotheses: u,v,w >= 0 needs Xa >= 0 and Xb >= 0 (al,be,Xq,Yq > 0 always).
# Show the AM-GM step genuinely needs them: example with Xa,Xb < 0 (a^2 G > 1, b^2 G > 1) where R^12 < 1 or W<0.
pt = {a: 2, b: 2, q: -1, G: 1}
print("Out-of-domain example Xa,Xb<0 (a=b=2,q=-1,G=1): W =", W.subs(pt), " N =", N.subs(pt), " R^12 =", R12.subs(pt))
pt = {a: 2, b: sp.Rational(1, 10), q: -1, G: 1}
print("Out-of-domain example Xa<0<Xb (a=2,b=0.1,q=-1,G=1): W =", W.subs(pt), " N =", N.subs(pt), " Xa*Xb =", (Xa * Xb).subs(pt))
# N < 0 possible without horizon condition (e.g. huge |q| with abq<0): then A<0, R undefined.
pt = {a: sp.Rational(1, 2), b: sp.Rational(1, 2), q: -100, G: 1}
print("N at a=b=1/2, q=-100 (horizon violated):", N.subs(pt))
print(f"runtime {time.time() - t0:.1f}s")
