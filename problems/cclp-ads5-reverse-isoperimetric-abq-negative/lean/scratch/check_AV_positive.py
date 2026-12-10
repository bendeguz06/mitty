"""Is A > 0 and V > 0 implied by r+ > 0, g > 0, a^2 g^2 < 1, b^2 g^2 < 1, abq < 0, B(r+^2) >= 0 (outer horizon)?
r+ = 1 by scaling (r+, a, b, q, 1/g) -> (l r+, l a, l b, l^2 q, l/g); A ~ N/(Xa Xb), V ~ W/(Xa^2 Xb^2) with
N = (1+a^2)(1+b^2)+abq, W = (1+a^2)(1+b^2)[3 + s(1-2G) + pG(G-2)] - 2abq[-2 + s(G-1) + 2pG] + q^2[s - 2pG],
s = a^2+b^2, p = a^2 b^2, G = g^2. WLOG a, b > 0, q < 0 (signs (a,b,q)->(-a,-b,q), (a,-b,-q) preserve everything).
W is a convex quadratic in q (coefficient s - 2pG = a^2 Xb + b^2 Xa > 0), so its minimum over the admissible
q-interval [-(ab + sqrt H), min(0, sqrt H - ab)) (H = 1 + G(2+s)) is at the clipped vertex: we evaluate exactly there.
Random scan, mpmath 60 digits. Run from repo root.
"""
import random
import mpmath as mp

mp.mp.dps = 60
random.seed(5)
minW_rel = mp.inf
minN_rel = mp.inf
worst = None
n_ok = 0
for it in range(200000):
    G = mp.mpf(10) ** random.uniform(-8, 8)
    mode = random.random()
    u = mp.mpf(random.random()) if mode < 0.5 else 1 - mp.mpf(10) ** random.uniform(-12, 0)
    v = mp.mpf(random.random()) if random.random() < 0.5 else mp.mpf(10) ** random.uniform(-12, 0)
    if random.random() < 0.3:
        v = 1 - mp.mpf(10) ** random.uniform(-12, 0)
    a = mp.sqrt(u / G); b = mp.sqrt(v / G)
    if a == 0 or b == 0:
        continue
    s = a*a + b*b; p = a*a*b*b
    H = 1 + G*(2 + s)
    qlo = -(a*b + mp.sqrt(H)); qhi = min(mp.mpf(0), mp.sqrt(H) - a*b)
    if qhi <= qlo:
        continue
    K0 = (1 + a*a)*(1 + b*b)*(3 + s*(1 - 2*G) + p*G*(G - 2))
    K1 = -2*a*b*(-2 + s*(G - 1) + 2*p*G)
    K2 = s - 2*p*G
    qs = -K1/(2*K2)
    cands = [qlo, qhi, min(max(qs, qlo), qhi)]
    for qq in cands + [qlo + (qhi - qlo)*mp.mpf(random.random())]:
        if not (qlo <= qq <= qhi) or qq >= 0:
            qq = min(qq, qhi*(1 - mp.mpf(10)**-40)) if qhi < 0 else min(qq, -mp.mpf(10)**-50)
        W = K0 + K1*qq + K2*qq*qq
        N = (1 + a*a)*(1 + b*b) + a*b*qq
        scale = (1 + s)**3 + qq*qq*s  # crude normalisation
        if W/scale < minW_rel:
            minW_rel = W/scale; worst = (G, u, v, qq, W)
        if N/((1 + a*a)*(1 + b*b)) < minN_rel:
            minN_rel = N/((1 + a*a)*(1 + b*b))
    n_ok += 1
print("samples:", n_ok)
print("min W/scale:", mp.nstr(minW_rel, 10), " at G,u=ag^2... ,v,q,W =", [mp.nstr(t, 8) for t in worst])
print("min N/((1+a^2)(1+b^2)):", mp.nstr(minN_rel, 10))
