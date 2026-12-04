"""Independent second code path (no reduction, no shared code with inequality.py).

Computes, in decimal at 80 digits with explicit pi and A_{D-2} = 2 pi^{(D-1)/2} / Gamma((D-1)/2)
(G = 1), the dimensionful quantities of singly-spinning Myers-Perry from the horizon equation:
   mu = r_+^{D-5} (r_+^2 + a^2)               (Delta(r_+) = 0)
   M  = (D-2) A_{D-2} mu / (16 pi)            (Myers-Perry 1986)
   A  = A_{D-2} r_+^{D-4} (r_+^2 + a^2)
   V  = r_+ A/(D-1) * (1 + a^2/((D-2) r_+^2)) (CGKP 2011, flat limit)
and evaluates the three members of eq. (48) of arXiv:2609.14108 literally.
Also verifies that Delta(r) = r^2 + a^2 - mu r^{5-D} has r_+ as its largest (D>=6: only) positive root
by a sign scan, and T > 0 from T = Delta'(r_+)/(4 pi (r_+^2+a^2)).
Also re-checks the counterexamples listed in results.json.
Run: .venv/bin/python problems/myers-perry-single-spin-thermo-volumetric-inequality/compute/independent_check.py
"""
from decimal import Decimal as Dec, getcontext
import json, os

getcontext().prec = 80
HERE = os.path.dirname(os.path.abspath(__file__))


def pi():
    # Machin formula
    def arctan_inv(n):
        x = Dec(1) / n; x2 = x * x; s = Dec(0); t = x; k = 1; sgn = 1
        while True:
            term = t / k
            if term < Dec(10) ** -90:
                break
            s += sgn * term; t *= x2; k += 2; sgn = -sgn
        return s
    return 4 * (4 * arctan_inv(5) - arctan_inv(239))


PI = pi()


def gamma_half(n2):
    """Gamma(n2/2) for positive integer n2, exact recursion."""
    if n2 == 1:
        return PI.sqrt()
    if n2 == 2:
        return Dec(1)
    return Dec(n2 - 2) / 2 * gamma_half(n2 - 2)


def sphere_area(D):
    return 2 * PI ** 0 * (PI.ln() * Dec(D - 1) / 2).exp() / gamma_half(D - 1)


def root(x, n):
    return (x.ln() / n).exp()


def members(D, rp, a):
    rp = Dec(rp); a = Dec(a); Ad = sphere_area(D)
    mu = rp ** (D - 5) * (rp * rp + a * a)
    M = (D - 2) * Ad * mu / (16 * PI)
    A = Ad * rp ** (D - 4) * (rp * rp + a * a)
    V = rp * A / (D - 1) * (1 + a * a / ((D - 2) * rp * rp))
    left = root(16 * PI * M / ((D - 2) * Ad), D - 3)
    mid = root((D - 1) * V / Ad, D - 1)
    right = root(A / Ad, D - 2)
    # horizon structure
    Delta = lambda r: r * r + a * a - mu * r ** (5 - D) if D >= 5 else None
    dDelta = 2 * rp - (5 - D) * mu * rp ** (4 - D)
    T = dDelta / (4 * PI * (rp * rp + a * a))
    return left, mid, right, M, T, Delta


def main():
    print("A_2 =", sphere_area(4), " (4 pi =", 4 * PI, ")")
    print("A_4 =", sphere_area(6), " (8 pi^2/3 =", 8 * PI ** 2 / 3, ")")
    l, m, r, M, T, Delta = members(6, 1, 10)
    print(f"D=6 r+=1 a=10: left={l:.45f}\n               mid ={m:.45f}\n               right={r:.45f}")
    print(f"  thermo-volumetric (left>=mid) holds? {l >= m};  RII (mid>=right)? {m >= r};  PII (left>=right)? {l >= r}")
    print(f"  M={M:.20f} > 0, T={T:.20f} > 0")
    # sign scan of Delta on (0, 50]: count sign changes
    pts = [Dec(k) / 1000 for k in range(1, 50001)]
    vals = [Delta(p) for p in pts]
    changes = [pts[i] for i in range(1, len(pts)) if (vals[i - 1] < 0) != (vals[i] < 0)]
    print(f"  Delta sign changes on (0,50] grid step 1e-3: {[str(c) for c in changes]} (expect one, at r=1)")
    res = json.load(open(os.path.join(HERE, "results.json")))
    allok = True
    for row in res["thresholds"]:
        D = row["D"]; vp = row["violation_point"]
        l, m, r, M, T, _ = members(D, vp["r_plus"], vp["a"])
        ok = (l < m) and (m >= r) and (l >= r) and T > 0 and M > 0
        allok &= ok
        print(f"  D={D:2d} r+=1 a={vp['a']}: left-mid = {l - m:+.6e}  (violation & RII & PII & T>0: {ok})")
    print("all listed counterexamples confirmed by independent path:", allok)


if __name__ == "__main__":
    main()
