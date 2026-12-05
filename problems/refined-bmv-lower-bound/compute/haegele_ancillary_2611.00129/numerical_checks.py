"""Numerical consistency checks (not part of the proof); requires numpy.
(1) Word sums S_{n+3,3} for (n,3) = (3,3), (4,3), d = 3: the identity of Proposition 2 and the inequality
    (1/C(n+3,3)) Tr S_{n+3,3}(A,B) >= Tr (A^{n/3} B)^3.
(2) d = 2, all n,m <= 5: (1/C(n+m,m)) Tr S_{n+m,m}(A,B) >= Tr (A^{n/m} B)^m  (Proposition 1)."""
import itertools
from math import comb
import numpy as np

rng = np.random.default_rng(2026)

def psd(d, s=1.0):
    M = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    return (M @ M.conj().T) * s

def mpow(A, s):
    w, V = np.linalg.eigh(A)
    return (V * np.maximum(w, 0) ** s) @ V.conj().T

def word_avg(A, B, n, m):
    p = n + m; tot = 0
    for pos in itertools.combinations(range(p), m):
        W = np.eye(len(A), dtype=complex)
        for k in range(p):
            W = W @ (B if k in pos else A)
        tot += np.trace(W)
    return (tot / comb(p, m)).real

def Delta(x, y, z, n):
    h = sum(x ** i * y ** j * z ** (n - i - j) for i in range(n + 1) for j in range(n + 1 - i))
    return h / comb(n + 2, 2) - (x * y * z) ** (n / 3)

for n in (3, 4):
    err = 0; worst = np.inf
    for _ in range(300):
        A = psd(3, rng.choice([.3, 1, 3])); B = psd(3, rng.choice([.3, 1, 3]))
        lhs = word_avg(A, B, n, 3); ev = np.trace(np.linalg.matrix_power(mpow(A, n / 3) @ B, 3)).real
        a, V = np.linalg.eigh(A); Bt = V.conj().T @ B @ V
        rhs = sum(3 * Bt[i, i].real * abs(Bt[i, k]) ** 2 * Delta(a[i], a[i], a[k], n)
                  for i in range(3) for k in range(3) if i != k)
        rhs += 6 * (Bt[0, 1] * Bt[1, 2] * Bt[2, 0]).real * Delta(a[0], a[1], a[2], n)
        err = max(err, abs((lhs - ev) - rhs) / abs(lhs)); worst = min(worst, (lhs - ev) / abs(lhs))
    print(f"(1) n={n}: max rel. error of identity {err:.1e};  min (avg - evenly spread)/avg = {worst:.3e}")

worst = np.inf
for _ in range(200):
    A = psd(2, rng.choice([.3, 1, 3])); B = psd(2, rng.choice([.3, 1, 3]))
    for n in range(1, 6):
        for m in range(1, 6):
            lhs = word_avg(A, B, n, m)
            ev = np.trace(np.linalg.matrix_power(mpow(A, n / m) @ B, m)).real
            worst = min(worst, (lhs - ev) / abs(lhs))
print(f"(2) d=2: min (avg - evenly spread)/avg over n,m<=5: {worst:.3e}")
