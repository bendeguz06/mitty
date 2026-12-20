"""Independent exact symbolic confirmation of the probe argument (ORCHESTRATOR 3b'' confirm-cas).

All formulas for A and V are typed in from statement.md (CGKP (3.37)-(3.38)), with r+ = r kept general.
Run: .venv/bin/python problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/confirm/symbolic_checks.py
"""
import time
import sympy as sp

t0 = time.time()
r, a, b, q, g, lam = sp.symbols('r a b q g lam', real=True)
pi = sp.pi
ok_all = True


def check(name, expr):
    global ok_all
    z = sp.simplify(sp.expand(expr)) if expr != 0 else 0
    good = (z == 0)
    ok_all &= good
    print(f"[{'OK' if good else 'FAIL'}] {name}" + ("" if good else f"  residual = {z}"))
    return good


# ---------- source formulas (statement.md), r+ = r general ----------
Xia = 1 - a**2 * g**2
Xib = 1 - b**2 * g**2
A_src = 2 * pi**2 * ((r**2 + a**2) * (r**2 + b**2) + a * b * q) / (Xia * Xib * r)
V_src = (pi**2 * (r**2 + a**2) * (r**2 + b**2)
         * (3 * r**2 + (a**2 + b**2) * (1 - 2 * g**2 * r**2) + a**2 * b**2 * g**2 * (g**2 * r**2 - 2))
         / (6 * Xia**2 * Xib**2 * r**2)
         - pi**2 * a * b * q * (-2 * r**2 + (a**2 + b**2) * (g**2 * r**2 - 1) + 2 * a**2 * b**2 * g**2)
         / (3 * Xia**2 * Xib**2 * r**2)
         + pi**2 * q**2 * (a**2 + b**2 - 2 * a**2 * b**2 * g**2) / (6 * Xia**2 * Xib**2 * r**2))

# R exactly as CGKP (4.2), D = 5: A_{D-2} = A_3 = 2 pi^(2) / Gamma(2)
D = 5
A3 = 2 * pi**sp.Rational(D - 1, 2) / sp.gamma(sp.Rational(D - 1, 2))
print("A_3 =", sp.simplify(A3))
assert sp.simplify(A3 - 2 * pi**2) == 0
# R^12 = ((D-1)V/A3)^{12/(D-1)} (A3/A)^{12/(D-2)} = (4V/A3)^3 (A3/A)^4
R12 = (sp.Integer(D - 1) * V_src / A3)**3 * (A3 / A_src)**4
check("R^12 == (2V/pi^2)^3 (2pi^2/A)^4  (normalization, D=5)",
      sp.together(R12 - (2 * V_src / pi**2)**3 * (2 * pi**2 / A_src)**4))

# ---------- scaling invariance: (r,a,b,q,1/g) -> (lam r, lam a, lam b, lam^2 q, lam/g) ----------
sub = {r: lam * r, a: lam * a, b: lam * b, q: lam**2 * q, g: g / lam}
check("R^12 scale invariant", sp.together(R12.xreplace(sub) - R12))
# Use it: R^12(r,a,b,q,g) = R^12(1, a/r, b/r, q/r^2, g r)
sub1 = {r: 1, a: a / r, b: b / r, q: q / r**2, g: g * r}
check("R^12(r,..) == R^12(1, a/r, b/r, q/r^2, g r)", sp.together(R12.xreplace(sub1) - R12))
# Also check the domain conditions transform: a g, b g invariant; abq -> lam^4 abq (sign kept).

# ---------- probe's objects at r+ = 1 ----------
G = sp.symbols('G', real=True)  # G = g^2
Xa = 1 - G * a**2
Xb = 1 - G * b**2
al = 1 + a**2
be = 1 + b**2
s = a**2 + b**2
P = a**2 * b**2
N = al * be + a * b * q
W_probe = al * be * (3 + s * (1 - 2 * G) + P * G * (G - 2)) - 2 * a * b * q * (-2 + s * (G - 1) + 2 * P * G) + q**2 * (s - 2 * P * G)

A1 = A_src.subs(r, 1).subs(g**2, G).subs(g, sp.sqrt(G))
V1 = V_src.subs(r, 1).subs(g**2, G).subs(g, sp.sqrt(G))
check("Step0: A/(2pi^2) == N/(Xa Xb)  (r+=1)", sp.together(A1 / (2 * pi**2) - N / (Xa * Xb)))
check("Step0: 2V/pi^2 == W/(3 Xa^2 Xb^2) (r+=1)", sp.together(2 * V1 / pi**2 - W_probe / (3 * Xa**2 * Xb**2)))
R12_1 = R12.subs(r, 1).subs(g**2, G).subs(g, sp.sqrt(G))
check("Step0: R^12 == W^3/(27 N^4 Xa^2 Xb^2)", sp.together(R12_1 - W_probe**3 / (27 * N**4 * Xa**2 * Xb**2)))

# Step 1 bracket identities
check("Step1 XaXb == 1 - Gs + G^2 P", Xa * Xb - (1 - G * s + G**2 * P))
check("Step1 al Xb", al * Xb - (1 + a**2 - G * b**2 - G * P))
check("Step1 be Xa", be * Xa - (1 + b**2 - G * a**2 - G * P))
check("Step1 (i)", Xa * Xb + al * Xb + be * Xa - (3 + s * (1 - 2 * G) + P * G * (G - 2)))
check("Step1 (ii)", -(al * Xb + be * Xa) - (-2 + s * (G - 1) + 2 * P * G))
check("Step1 (iii)", a**2 * Xb + b**2 * Xa - (s - 2 * P * G))
Xq = al**2 + (al * b + a * q)**2
Yq = be**2 + (be * a + b * q)**2
u = al * be * Xa * Xb
v = Xb * Xq
w = Xa * Yq
check("Step1 intermediate W form", W_probe - (al * be * Xa * Xb + Xb * (al**2 * be + 2 * al * a * b * q + a**2 * q**2)
                                            + Xa * (al * be**2 + 2 * be * a * b * q + b**2 * q**2)))
check("Step1 al^2 be == al^2 + (al b)^2", al**2 * be - (al**2 + (al * b)**2))
check("Step1 W == u+v+w", W_probe - (u + v + w))

# Step 2: AM-GM certificate (u+v+w)^3 - 27uvw = (1/2) S sum (x-y)^2 + 3[u(v-w)^2+v(w-u)^2+w(u-v)^2]
U, Vv, Ww = sp.symbols('U V W')
S = U + Vv + Ww
cert = sp.Rational(1, 2) * S * ((U - Vv)**2 + (Vv - Ww)**2 + (Ww - U)**2) + 3 * (U * (Vv - Ww)**2 + Vv * (Ww - U)**2 + Ww * (U - Vv)**2)
check("Step2 AM-GM certificate", S**3 - 27 * U * Vv * Ww - cert)
check("Step2 uvw == Xa^2 Xb^2 * al be Xq Yq", u * v * w - Xa**2 * Xb**2 * al * be * Xq * Yq)

# Step 3 polynomial identity
check("Step3 al be Xq Yq - N^4 == q^2[(a^2+b^2)N^2 + a^2b^2q^2]", al * be * Xq * Yq - N**4 - q**2 * (s * N**2 + P * q**2))
for (aa, bb, qq, val) in [(1, 1, -1, 19), (2, 1, -3, 1044), (1, 2, 1, 724)]:
    lhs = (al * be * Xq * Yq - N**4).subs({a: aa, b: bb, q: qq})
    print(f"   hand check (a,b,q)=({aa},{bb},{qq}): {lhs} (probe says {val}) {'OK' if lhs == val else 'MISMATCH'}")
    ok_all &= (lhs == val)

# Full chain as one exact identity:
# 27 N^4 Xa^2 Xb^2 (R^12 - 1) = [W^3 - 27uvw] + 27 Xa^2 Xb^2 q^2 (sN^2 + Pq^2)
chain = (W_probe**3 - 27 * N**4 * Xa**2 * Xb**2) - (cert.subs({U: u, Vv: v, Ww: w}) + 27 * Xa**2 * Xb**2 * q**2 * (s * N**2 + P * q**2))
check("Full certificate: W^3 - 27N^4Xa^2Xb^2 == certAMGM(u,v,w) + 27Xa^2Xb^2 q^2(sN^2+Pq^2)", chain)

# Hand-check value of W from probe
pt = {a: sp.Rational(1, 2), b: sp.Rational(3, 10), q: sp.Rational(-2, 5), G: 1}
print("   W at (0.5,0.3,-0.4,G=1):", W_probe.subs(pt), "=", sp.N(W_probe.subs(pt), 12), " u+v+w:", (u + v + w).subs(pt))

# Equality case at a=b=0
check("a=b=0: u=v=w=1", (u - 1).subs({a: 0, b: 0}) + 0)
check("a=b=0: v=1", (v - 1).subs({a: 0, b: 0}))
check("a=b=0: w=1", (w - 1).subs({a: 0, b: 0}))
check("a=b=0: R^12 == 1 for all q,G", sp.together(R12_1.subs({a: 0, b: 0}) - 1))
# q = 0: u - v = al Xb (be Xa - al be) = al be Xb * (Xa - al) = -al be Xb a^2 (1+G)
check("q=0: u - v == -al be Xb a^2 (1+G)", (u - v).subs(q, 0) + al * be * Xb * a**2 * (1 + G))
check("q=0: u - w == -al be Xa b^2 (1+G)", (u - w).subs(q, 0) + al * be * Xa * b**2 * (1 + G))

# ---------- homogeneous (r+ restored) version of the decomposition ----------
# alpha=r^2+a^2, beta=r^2+b^2, Xa=1-g^2a^2, Xb=1-g^2b^2, N_r = alpha beta + abq
# Claim: 2V/pi^2 = W_r/(3 Xa^2 Xb^2 r^2) with W_r = alpha beta Xa Xb r^2 + Xb [alpha^2 r^2 + (alpha b + a q)^2]
#        + Xa [beta^2 r^2 + (beta a + b q)^2] (derived by scaling, then checked directly).
alr = r**2 + a**2
ber = r**2 + b**2
Xar = 1 - g**2 * a**2
Xbr = 1 - g**2 * b**2
Nr = alr * ber + a * b * q
ur = alr * ber * Xar * Xbr * r**2
vr = Xbr * (alr**2 * r**2 + (alr * b + a * q)**2)
wr = Xar * (ber**2 * r**2 + (ber * a + b * q)**2)
check("general r+: A/(2pi^2) == N_r/(Xa Xb r)", sp.together(A_src / (2 * pi**2) - Nr / (Xar * Xbr * r)))
check("general r+: 2V/pi^2 == (u+v+w)/(3 Xa^2 Xb^2 r^2)", sp.together(2 * V_src / pi**2 - (ur + vr + wr) / (3 * Xar**2 * Xbr**2 * r**2)))
check("general r+: R^12 == (u+v+w)^3 / (27 N^4 Xa^2 Xb^2 r^2)",
      sp.together(R12 - (ur + vr + wr)**3 / (27 * Nr**4 * Xar**2 * Xbr**2 * r**2)))
# exact general-r identity (homogeneous of degree 16 in weights a,b,r:1, q:2), obtained from the r+=1 identity by scaling:
# with Xq_r = al^2 r^2 + (al b + a q)^2, Yq_r = be^2 r^2 + (be a + b q)^2:  uvw/(Xa^2 Xb^2 r^2) = al be Xq_r Yq_r
Xqr = alr**2 * r**2 + (alr * b + a * q)**2
Yqr = ber**2 * r**2 + (ber * a + b * q)**2
check('general r+: u v w == Xa^2 Xb^2 r^2 * al be Xq_r Yq_r', ur * vr * wr - Xar**2 * Xbr**2 * r**2 * alr * ber * Xqr * Yqr)
check('general r+: al be Xq_r Yq_r - N^4 == q^2[(a^2+b^2) r^2 N^2 + a^2 b^2 q^2 r^4]', alr * ber * Xqr * Yqr - Nr**4 - q**2 * ((a**2 + b**2) * r**2 * Nr**2 + a**2 * b**2 * q**2 * r**4))
# So R^12 = (u+v+w)^3/(27 N^4 Xa^2Xb^2 r^2) >= uvw/(N^4 Xa^2 Xb^2 r^2) = al be Xq_r Yq_r/N^4 = 1 + q^2[s r^2 N^2 + P q^2 r^4]/N^4

# ---------- horizon factorization claim (statement.md; not used by the argument) ----------
rr, m = sp.symbols('rr m', real=True)
twom = ((r**2 + a**2) * (r**2 + b**2) * (1 + g**2 * r**2) + q**2 + 2 * a * b * q) / r**2
Delta = ((rr**2 + a**2) * (rr**2 + b**2) * (1 + g**2 * rr**2) + q**2 + 2 * a * b * q) / rr**2 - twom
fac_stmt = (a * b + q)**2 - rr**2 * r**2 - g**2 * rr**2 * r**2 * (a**2 + b**2 + rr**2 + r**2)
ratio = sp.factor(sp.together(Delta / ((rr**2 - r**2) * fac_stmt)))
print("   Delta_5 / ((rr^2 - r+^2) * factor) =", ratio)
# Corrected T: T_true ∝ r^4[1+g^2(2r^2+a^2+b^2)] - (ab+q)^2 equals -factor at rr=r
print("   -factor at rr=r+:", sp.factor(-fac_stmt.subs(rr, r)))
ok_all &= sp.simplify(ratio + 1 / (rr**2 * r**2)) == 0 or sp.simplify(ratio - 1 / (rr**2 * r**2)) == 0

print()
print("ALL SYMBOLIC CHECKS PASSED" if ok_all else "SOME CHECK FAILED")
print(f"runtime {time.time() - t0:.1f}s")
