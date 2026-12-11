"""Heuristic sanity check (exact rationals): R^12 >= 1 on the source domain, computed DIRECTLY from the
statement.md formulas for A and V (pi^2 factored out exactly), with r+ NOT scaled to 1.
Independent code path: does not use u, v, w; only compares against the probe's lower bound at the end.

Domain sampled: r>0, g>0, a^2 g^2<1, b^2 g^2<1, abq<0, corrected outer-horizon condition
  r^4[1+g^2(2r^2+a^2+b^2)] >= (ab+q)^2, A>0.  Also records whether the typo'd T>=0 holds.
Several sampling regimes, incl. near-ultraspinning (a g -> 1), near-extremal (horizon boundary), small a,b.
Run: .venv/bin/python .../compute/confirm/random_exact.py [N_per_regime] [seed]
"""
import sys, time, random, json
from fractions import Fraction as F

t0 = time.time()
NPER = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 12345
rng = random.Random(SEED)


def rat(x, den=10**9):
    return F(round(x * den), den)


def A_over_pi2(r, a, b, q, g):  # A / pi^2
    Xia, Xib = 1 - a * a * g * g, 1 - b * b * g * g
    return 2 * ((r * r + a * a) * (r * r + b * b) + a * b * q) / (Xia * Xib * r)


def V_over_pi2(r, a, b, q, g):  # V / pi^2, typed from statement.md
    Xia, Xib = 1 - a * a * g * g, 1 - b * b * g * g
    D = Xia**2 * Xib**2 * r * r
    g2, r2, s, P = g * g, r * r, a * a + b * b, a * a * b * b
    t1 = (r2 + a * a) * (r2 + b * b) * (3 * r2 + s * (1 - 2 * g2 * r2) + P * g2 * (g2 * r2 - 2)) / (6 * D)
    t2 = -a * b * q * (-2 * r2 + s * (g2 * r2 - 1) + 2 * P * g2) / (3 * D)
    t3 = q * q * (s - 2 * P * g2) / (6 * D)
    return t1 + t2 + t3


def R12(r, a, b, q, g):
    A = A_over_pi2(r, a, b, q, g)
    V = V_over_pi2(r, a, b, q, g)
    # R^12 = (4V/(2pi^2))^3 (2pi^2/A)^4 = (2V/pi^2)^3 (2/(A/pi^2))^4
    return (2 * V)**3 * F(2)**4 / A**4, A, V


def LB(r, a, b, q):
    al, be = r * r + a * a, r * r + b * b
    N = al * be + a * b * q
    return 1 + q * q * ((a * a + b * b) * r * r * N * N + a * a * b * b * q * q * r**4) / N**4


def sample(regime):
    while True:
        r = rat(10 ** rng.uniform(-1.5, 1.5))
        g = rat(10 ** rng.uniform(-2, 2))
        L = 1 / g
        if regime == "generic":
            a = rat(rng.uniform(-1, 1) * float(L))
            b = rat(rng.uniform(-1, 1) * float(L))
        elif regime == "ultraspin":
            a = rat((1 - 10 ** rng.uniform(-8, -1)) * float(L) * rng.choice([-1, 1]))
            b = rat(rng.uniform(-1, 1) * float(L))
        elif regime == "both_ultraspin":
            a = rat((1 - 10 ** rng.uniform(-8, -1)) * float(L) * rng.choice([-1, 1]))
            b = rat((1 - 10 ** rng.uniform(-8, -1)) * float(L) * rng.choice([-1, 1]))
        elif regime == "small_ab":
            a = rat(10 ** rng.uniform(-6, -1) * float(r) * rng.choice([-1, 1]), 10**15)
            b = rat(10 ** rng.uniform(-6, -1) * float(r) * rng.choice([-1, 1]), 10**15)
        elif regime == "b_small":
            a = rat(rng.uniform(-1, 1) * float(L))
            b = rat(10 ** rng.uniform(-6, -1) * float(r) * rng.choice([-1, 1]), 10**15)
        if a == 0 or b == 0 or a * a * g * g >= 1 or b * b * g * g >= 1:
            continue
        h2 = r**4 * (1 + g * g * (2 * r * r + a * a + b * b))
        h = float(h2) ** 0.5  # float only for sampling; the domain test below is exact
        # pick t = ab+q in [-h, h], biased to the extremal boundary half the time
        if rng.random() < 0.5:
            t = rng.uniform(-h, h)
        else:
            t = rng.choice([-1, 1]) * h * (1 - 10 ** rng.uniform(-10, -1))
        q = rat(t - float(a * b), 10**12)
        if q == 0 or a * b * q >= 0:
            continue
        if (a * b + q)**2 > h2:  # exact corrected horizon condition
            continue
        return r, a, b, q, g


out = {"seed": SEED, "n_per_regime": NPER, "regimes": {}}
viol = []
for regime in ["generic", "ultraspin", "both_ultraspin", "small_ab", "b_small"]:
    minR = None; minarg = None; nA = 0; nV = 0; lbfail = 0; typo_ok = 0
    for _ in range(NPER):
        r, a, b, q, g = sample(regime)
        val, A, V = R12(r, a, b, q, g)
        if A <= 0:
            nA += 1
            continue
        if V <= 0:
            nV += 1
        if r**4 * (1 + g * g * (r * r + a * a + b * b)) >= (a * b + q)**2:
            typo_ok += 1
        lb = LB(r, a, b, q)
        if val < lb:
            lbfail += 1
        if val < 1:
            viol.append([str(x) for x in (r, a, b, q, g)])
        if minR is None or val < minR:
            minR = val; minarg = (r, a, b, q, g)
    rec = {"A_nonpos": nA, "V_nonpos": nV, "R12_below_probe_LB": lbfail, "typo_T_also_ok": typo_ok,
           "min_R12_minus_1": float(minR - 1), "min_R12_exact_positive": minR - 1 > 0,
           "argmin": [str(x) for x in minarg]}
    out["regimes"][regime] = rec
    print(regime, json.dumps({k: (v if k != 'argmin' else [float(F(x)) for x in v]) for k, v in rec.items()}))
out["violations_R12_lt_1"] = viol
print("violations R^12 < 1:", len(viol))
print(f"runtime {time.time() - t0:.1f}s")
json.dump(out, open(__file__.replace('.py', f'_seed{SEED}.json'), 'w'), indent=1, default=str)
