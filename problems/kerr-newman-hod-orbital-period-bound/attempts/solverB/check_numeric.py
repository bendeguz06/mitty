"""Floating-point sanity checks (stdlib only):
 (1) Theorem A: every positive root of P has x >= r+M (random, incl. ergoregion);
 (2) P_r formula vs finite difference;
 (3) m(a,Q)=min_r x1(r) decreasing in a and in |Q| (M=1 grid);
 (4) at the interior minimiser, (x-a)^2 (Mr-Q^2) = r^4."""
import math, random
random.seed(7)
def roots(r, a, Q2, M=1.0):
    g = 2*M*r - Q2; c2 = r*r - g; c1 = 2*a*g; c0 = -(r**4 + a*a*r*r + a*a*g)
    if abs(c2) < 1e-14: return [-c0/c1] if c1 else []
    d = c1*c1 - 4*c2*c0
    if d < 0: return []
    return [(-c1 + s*math.sqrt(d))/(2*c2) for s in (1, -1)]
worst = 1e9; n_ergo = 0
for _ in range(300000):
    a = random.uniform(-1, 1); Q2 = random.random()*(1 - a*a)
    rp = 1 + math.sqrt(1 - a*a - Q2); r = rp + random.random()**4*6 + 1e-12
    pos = [x for x in roots(r, a, Q2) if x > 0]
    if r*r < 2*r - Q2: n_ergo += 1
    for x in pos: worst = min(worst, (x - (r + 1))/(r + 1))
print('(1) min relative (x-(r+M))/(r+M) over positive roots:', worst, '; ergoregion samples:', n_ergo)
def P(x, r, a, Q2, M=1.0): g = 2*M*r - Q2; return r*r*(x*x - r*r - a*a) - g*(x - a)**2
def Pr(x, r, a, Q2, M=1.0): return 2*r*x*x - 4*r**3 - 2*a*a*r - 2*M*(x - a)**2
err = 0
for _ in range(1000):
    x, r, a, Q2 = (random.uniform(0.5, 3) for _ in range(4)); h = 1e-5
    err = max(err, abs((P(x, r+h, a, Q2) - P(x, r-h, a, Q2))/(2*h) - Pr(x, r, a, Q2)))
print('(2) max |finite diff - P_r|:', err)
def x1(r, a, Q2, M=1.0):
    g = 2*M*r - Q2; D = r*r - 2*M*r + a*a + Q2
    return (r**4 + a*a*(r*r + g))/(r*r*math.sqrt(max(D, 0)) + a*g)
def m(a, Q2):
    rp = 1 + math.sqrt(max(1 - a*a - Q2, 0)); lo, hi = rp, rp + 6
    if a == 0: lo = rp + 1e-9
    for _ in range(200):  # golden section (x1 unimodal numerically)
        c = lo + (hi - lo)*0.382; d = lo + (hi - lo)*0.618
        if x1(c, a, Q2) < x1(d, a, Q2): hi = d
        else: lo = c
    r = (lo + hi)/2; return x1(r, a, Q2), r
n = 40; bad = 0; crit = 0
for i in range(n + 1):
    for j in range(n + 1):
        a = i/n; Q = j/n
        if a*a + Q*Q > 1: continue
        v, r = m(a, Q*Q)
        if j > 0 and v > m(a, ((j-1)/n)**2)[0] + 1e-9: bad += 1
        if i > 0 and v > m((i-1)/n, Q*Q)[0] + 1e-9: bad += 1
        rp = 1 + math.sqrt(max(1 - a*a - Q*Q, 0))
        if r > rp + 1e-4: crit = max(crit, abs((v - a)**2*(r - Q*Q) - r**4)/r**4)
print('(3) monotonicity violations on grid:', bad)
print('(4) max rel. error of (x-a)^2 (Mr-Q^2) = r^4 at interior minimisers:', crit)
print('    m(1,0)=', m(1, 0)[0], ' m(0,0)=', m(0, 0)[0], '(expect 2 and 3*sqrt3=', 3*math.sqrt(3), ')')
