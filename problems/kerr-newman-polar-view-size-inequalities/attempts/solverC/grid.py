# Adversarial numerical check of the literal X, Y, Z and of every intermediate inequality in solverC.md.
import numpy as np, itertools
rng = np.random.default_rng(0)
def check(m, a, q):
    A, Q = a*a, q*q
    roots = np.roots([1, -3*m, A + 2*Q, A*m])
    real = [z.real for z in roots if abs(z.imag) < 1e-7*m]
    r = max(real)
    # polish by Newton
    for _ in range(5):
        pv = r**3 - 3*m*r**2 + (A+2*Q)*r + A*m; dp = 3*r**2 - 6*m*r + (A+2*Q)
        if dp != 0: r -= pv/dp
    sm = np.sqrt(max(m*m - A - Q, 0.0))
    Rsh = np.sqrt((6*m*r**2 - 4*Q*r - 2*A*m)/(r - m)); Rph = np.sqrt(r*r + A); Rp = np.sqrt((m + sm)**2 + A)
    X = 3*np.sqrt(3)*m/Rsh; Y = Rsh/(np.sqrt(3)*Rph); Z = 2*Rph/(3*Rp)
    tol = 1e-9
    N = 16*m*r**2 - 18*m**2*r - 18*m**3 + Q*(r + 9*m)
    ok = dict(
        r_range = (2*m - tol*m <= r <= 3*m + tol*m),
        Qbound = Q <= r*(3*m - r)/2 + tol*m*m,
        coefneg = 4*r**2 - 9*m*r - 45*m**2 < 0,
        Npos = N > 0,
        Zsq = N >= 18*m*(r + m)*sm - 1e-8*m**3,
        X = X >= 1 - tol, Y = Y >= 1 - tol, Z = Z >= 1 - tol)
    return ok, (X, Y, Z, r)
bad = []; minv = [9, 9, 9]
pts = []
for m in [1.0, 0.37, 5.0]:
    n = 401
    for i, j in itertools.product(range(n), range(n)):
        lam, sig = i/(n-1), j/(n-1)
        a, q = m*lam*np.sqrt(1 - sig*sig), m*lam*sig
        pts.append((m, a, q)); pts.append((m, -a, -q))
    for t in np.linspace(0, np.pi/2, 2001):           # extremal edge
        pts.append((m, m*np.cos(t), m*np.sin(t)))
    for x in np.linspace(0, m, 2001):                   # a=0 / q=0 edges
        pts.append((m, x, 0.0)); pts.append((m, 0.0, x))
    for _ in range(20000):
        a, q = rng.uniform(-m, m, 2)
        if a*a + q*q <= m*m: pts.append((m, a, q))
    pts += [(m, 1e-6*m, 0), (m, 0, 1e-6*m), (m, 0, 0)]
for (m, a, q) in pts:
    ok, v = check(m, a, q)
    for k in range(3): minv[k] = min(minv[k], v[k])
    if not all(ok.values()): bad.append((m, a, q, [k for k, b in ok.items() if not b], v))
print("points:", len(pts), "failures:", len(bad), bad[:5])
print("min X,Y,Z:", minv)
print("Schwarzschild:", check(1.0, 0, 0)[1])
print("extremal Kerr:", check(1.0, 1.0, 0)[1], "extremal RN:", check(1.0, 0, 1.0)[1])
