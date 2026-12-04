"""Thermo-volumetric inequality (left step of eq. (48) of arXiv:2609.14108v1) for
singly-rotating asymptotically flat Myers-Perry black holes.

Uses the paper's eqs. (49),(50) (independently re-derived in volume_check.py):
  B1 := 16 pi M / ((D-2) A_{D-2}) = (r^2+a^2) r^{D-5}
  B2 := (D-1) V / A_{D-2}         = r^{D-1} (1+x)(1+x/(D-2)),   x = a^2/r^2
  B3 := A / A_{D-2}               = (r^2+a^2) r^{D-4}
Left inequality  B1^{1/(D-3)} >= B2^{1/(D-1)}  <=>  B1^{D-1} >= B2^{D-3}   (all positive)
Right inequality B2^{1/(D-1)} >= B3^{1/(D-2)}  <=>  B2^{D-2} >= B3^{D-1}
PII              B1^{1/(D-3)} >= B3^{1/(D-2)}  <=>  B1^{D-2} >= B3^{D-3}
Reduced form of left inequality: (1+x)^{2/(D-3)} >= 1 + x/(D-2), equivalently the integer polynomial
  P_D(x) := (D-2)^{D-3} (1+x)^2 - (D-2+x)^{D-3} >= 0.
Exact parts: Fraction/int arithmetic. Numerical parts: decimal module at 60 digits (prec), reported to 30.
Run: .venv/bin/python problems/myers-perry-single-spin-thermo-volumetric-inequality/compute/inequality.py
"""
from fractions import Fraction as Fr
from decimal import Decimal as Dec, getcontext
import json, math, os, time

getcontext().prec = 60
HERE = os.path.dirname(os.path.abspath(__file__))


def Bs(D, r, a):
    r = Fr(r); a = Fr(a)
    B1 = (r * r + a * a) * r ** (D - 5)
    A = (r * r + a * a) * r ** (D - 4)
    V = A * r / (D - 1) * (1 + a * a / ((D - 2) * r * r))
    B2 = (D - 1) * V
    B3 = A
    return B1, B2, B3


def exact_checks(D, r, a):
    B1, B2, B3 = Bs(D, r, a)
    left = B1 ** (D - 1) >= B2 ** (D - 3)
    right = B2 ** (D - 2) >= B3 ** (D - 1)
    pii = B1 ** (D - 2) >= B3 ** (D - 3)
    return dict(B1=B1, B2=B2, B3=B3, left_holds=left, RII_holds=right, PII_holds=pii)


def dec_root(q, n):
    q = Dec(q.numerator) / Dec(q.denominator)
    return (q.ln() / n).exp()


def decimal_values(D, r, a):
    B1, B2, B3 = Bs(D, r, a)
    return dec_root(B1, D - 3), dec_root(B2, D - 1), dec_root(B3, D - 2)


def P(D, x):  # exact, x Fraction
    return (D - 2) ** (D - 3) * (1 + x) ** 2 - (D - 2 + x) ** (D - 3)


def P_coeffs(D):
    # integer coefficients of P_D(x), low -> high
    n = D - 3
    c = [0] * (max(n, 2) + 1)
    for k in range(n + 1):
        c[k] -= math.comb(n, k) * (D - 2) ** (n - k)
    for k, b in enumerate((1, 2, 1)):
        c[k] += (D - 2) ** n * b
    return c


def f_dec(D, x):
    return Dec(2) / (D - 3) * (1 + x).ln() - (1 + x / (D - 2)).ln()


def threshold(D):
    """unique positive root x_D of f (D>=6): bisection in Decimal, then exact rational certification."""
    xstar = Dec(D - 1) / (D - 5)  # unique critical point of f (maximum)
    lo, hi = xstar, Dec(10)
    while f_dec(D, hi) > 0:
        hi *= 2
    for _ in range(400):
        mid = (lo + hi) / 2
        if f_dec(D, mid) > 0:
            lo = mid
        else:
            hi = mid
    x = (lo + hi) / 2
    # exact certification: rational brackets 1e-30 apart
    s = Dec(10) ** -30
    qlo = Fr(str(x.quantize(s))) - Fr(1, 10 ** 30)
    qhi = qlo + Fr(2, 10 ** 30)
    cert = P(D, qlo) > 0 and P(D, qhi) < 0
    return x, qlo, qhi, cert


def horizon_and_T(D, r, a):
    """mu from Delta(r_+)=0 with Delta = r^2 + a^2 - mu r^{5-D}; pi*T exact; uniqueness of root for D>=6."""
    r = Fr(r); a = Fr(a)
    mu = r ** (D - 5) * (r * r + a * a)
    piT = ((D - 3) * r * r + (D - 5) * a * a) / (4 * r * (r * r + a * a))
    return mu, piT


def main():
    t0 = time.time()
    out = {}
    # 1. headline counterexample D=6, r+=1, a=10
    D, r, a = 6, 1, 10
    ex = exact_checks(D, r, a)
    B1, B2, B3 = ex["B1"], ex["B2"], ex["B3"]
    print("=== D=6, r_+=1, a=10 (x=100) ===")
    print(f"B1 = 16piM/((D-2)A_4) = {B1}, B2 = (D-1)V/A_4 = {B2}, B3 = A/A_4 = {B3}")
    print(f"left (thermo-volumetric): B1^5 = {B1**5}  vs  B2^3 = {B2**3}; holds? {ex['left_holds']}")
    print(f"RII: B2^4 = {B2**4} vs B3^5 = {B3**5}; holds? {ex['RII_holds']}")
    print(f"PII: B1^4 = {B1**4} vs B3^3 = {B3**3}; holds? {ex['PII_holds']}")
    L, Mi, R = decimal_values(D, r, a)
    print(f"decimal: LHS = {L:.40f}\n         MID = {Mi:.40f}\n         RHS = {R:.40f}")
    print(f"R_PII = LHS/RHS = {L/R:.30f}, R_RII = MID/RHS = {Mi/R:.30f}")
    mu, piT = horizon_and_T(D, r, a)
    print(f"mu = {mu} > 0, pi*T = {piT} > 0, M/A_4 = {B1*(D-2)}/(16 pi) > 0")
    out["headline"] = dict(D=D, r_plus=r, a=a, B1=str(B1), B2=str(B2), B3=str(B3),
                           B1_pow5=B1 ** 5, B2_pow3=B2 ** 3,
                           left_holds=ex["left_holds"], RII_holds=ex["RII_holds"], PII_holds=ex["PII_holds"],
                           mu=str(mu), piT=str(piT))
    # D=6 closed form threshold: P_6(x) = -x (x^2 - 52 x - 80) -> x_6 = 26 + 6 sqrt 21
    print("P_6 coefficients (low->high):", P_coeffs(6), " => x_6 = 26 + 6*sqrt(21) =",
          f"{Dec(26) + 6 * Dec(21).sqrt():.30f}")
    print("P_7 coefficients (low->high):", P_coeffs(7), " => x_7 = 15 exactly; P_7(15) =", P(7, Fr(15)))
    # 2. thresholds D=6..12 (and up to 20)
    print("\n=== thresholds x_D (left inequality fails iff x > x_D), D=6..20 ===")
    print("D | x_D (30 digits) | a/r_+ = sqrt(x_D) | cert | x_EM=(D-3)/(D-5) | rational violation point a (r_+=1)")
    out["thresholds"] = []
    for D in range(6, 21):
        x, qlo, qhi, cert = threshold(D)
        sx = x.sqrt()
        a_int = int(sx) + 1  # integer a with a^2 > x_D
        ex = exact_checks(D, 1, a_int)
        mu, piT = horizon_and_T(D, 1, a_int)
        assert piT > 0 and mu > 0
        print(f"{D:2d} | {x:.30f} | {sx:.30f} | {cert} | {Fr(D-3, D-5)} | a={a_int}: left_holds={ex['left_holds']}, RII={ex['RII_holds']}, PII={ex['PII_holds']}")
        out["thresholds"].append(dict(D=D, x_D=f"{x:.30f}", a_over_r=f"{sx:.30f}", bracket=[str(qlo), str(qhi)],
                                      bracket_certified_exact=cert, P_coeffs=P_coeffs(D),
                                      violation_point=dict(r_plus=1, a=a_int, left_holds=ex["left_holds"],
                                                           RII_holds=ex["RII_holds"], PII_holds=ex["PII_holds"])))
        # sanity: also just below threshold it holds
        a_below = Fr(int(sx * 1000) - 1, 1000)
        assert exact_checks(D, 1, a_below)["left_holds"]
    # 3. D=4,5 : grid scan (exact) + polynomial argument
    print("\n=== D=4,5 ===")
    print("P_4 coeffs:", P_coeffs(4), " P_5 coeffs:", P_coeffs(5), "(all nonneg => P>=0 for x>=0)")
    bad = 0; cnt = 0
    for D in (4, 5):
        for num in range(0, 2001):
            for den in (1, 7, 100):
                x = Fr(num, den)
                if D == 4 and x > 1:
                    continue  # Kerr: r_+ outer horizon needs a <= r_+
                cnt += 1
                if P(D, x) < 0:
                    bad += 1
    print(f"exact scan of {cnt} rational x values (D=4: x in [0,1], D=5: x in [0,2000]): violations = {bad}")
    out["D45_scan"] = dict(points=cnt, violations=bad)
    # 4. RII and PII over a grid for D=6..12 (exact)
    badR = 0; n = 0
    for D in range(6, 13):
        for num in range(0, 3001, 3):
            for den in (1, 10):
                x = Fr(num, den)
                n += 1
                # reduced RII: (1+x/(D-2))^{D-2} >= 1+x ; PII: (1+x)^{1/(D-3)} >= (1+x)^{1/(D-2)}
                if (1 + x / (D - 2)) ** (D - 2) < 1 + x:
                    badR += 1
    print(f"RII reduced form checked exactly at {n} points D=6..12: violations = {badR}")
    out["RII_scan"] = dict(points=n, violations=badR)
    with open(os.path.join(HERE, "results.json"), "w") as fh:
        json.dump(out, fh, indent=1, default=str)
    print(f"\nruntime {time.time()-t0:.2f}s; wrote results.json")


if __name__ == "__main__":
    main()
