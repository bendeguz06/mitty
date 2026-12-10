"""Scratch checks (NOT verification evidence) for kerr-newman-polar-view-size-inequalities targets.

Usage (repo root): .venv/bin/python problems/kerr-newman-polar-view-size-inequalities/lean/scratch/identity_checks.py

1. Source consistency (exact sympy): (4.4) xi = 0 <=> (4.5); (4.7) == sqrt(a^2 + eta) (2.26) modulo (4.5);
   Reissner-Nordstrom limit a = 0.
2. Every identity target: the literal Lean statement string is parsed and LHS - RHS is expanded to 0 exactly.
3. Numerics (mpmath, 40 digits): largest root of (4.5) vs (4.6); literal X, Y, Z of the parent vs the paper's
   (4.9)-(4.11) and the Kerr extremal values; X, Y, Z >= 1; radicands >= 0 and denominators > 0; every
   hypothesis/conclusion of the intermediate inequality targets at the same points; generic lemmas on random
   inputs satisfying their hypotheses.
"""
import json
import random
import re
from pathlib import Path

import mpmath as mp
import sympy as sp

HERE = Path(__file__).resolve().parent
ST = json.loads((HERE / "stmts.json").read_text())
m, a, q, r, s, d, x, b, c = sp.symbols("m a q r s d x b c")
SYMS = {"m": m, "a": a, "q": q, "r": r, "s": s, "d": d, "x": x, "b": b, "c": c}
fails = []


def check(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond:
        fails.append(msg)


def body(stmt):
    """Strip the leading '∀ vars : ℝ,' binder."""
    return re.sub(r"^∀ [^:]+ : ℝ, ", "", stmt)


def to_sympy(t):
    t = t.replace("Real.sqrt", "sqrt").replace("^", "**")
    return sp.sympify(t, locals={**SYMS, "sqrt": sp.sqrt})


# ---------- 1. source consistency ----------
P = lambda X: X**3 - 3*m*X**2 + (a**2 + 2*q**2)*X + a**2*m
xi = (2*r*(2*m*r - q**2) - (r + m)*(r**2 + a**2)) / (a*(r - m))
eta = (4*a**2*r**2*(m*r - q**2) - r**2*(r*(r - 3*m) + 2*q**2)**2) / (a**2*(r - m)**2)
N = 6*m*r**2 - 4*q**2*r - 2*a**2*m
check(sp.expand(-(2*r*(2*m*r - q**2) - (r + m)*(r**2 + a**2)) - P(r)) == 0, "(4.4): -numerator(xi) == cubic (4.5)")
num = sp.numer(sp.together((a**2 + eta)*(r - m) - N))
check(sp.rem(sp.Poly(sp.expand(num), r), sp.Poly(P(r), r)).is_zero, "(4.7) == a^2 + eta (2.26) modulo (4.5)")
rRN = (3*m + sp.sqrt(9*m**2 - 8*q**2))/2
diffRN = (N.subs(a, 0)/(r - m) - r**4/(r**2 - 2*m*r + q**2)).subs(r, rRN)
check(sp.simplify(diffRN.subs({m: 1, q: sp.Rational(1, 3)})) == 0 and sp.simplify(diffRN.subs({m: 2, q: sp.Rational(7, 5)})) == 0,
      "a = 0: (4.7)^2 == RN shadow radius^2 r^4/(r^2-2mr+q^2) at r = (3m+sqrt(9m^2-8q^2))/2")
check(sp.expand((r + m)*N - (4*r**2*(2*m*r - q**2) - 2*m*P(r))) == 0, "(r+m) N = 4 r^2 (2mr-q^2) - 2m p(r)")

# ---------- 2. identity targets, parsed from the literal statements ----------
for key in ["cubic-diff", "cubic-2m-id", "le3m-id", "y-id", "x-id", "w-id", "z-id", "horizon-id"]:
    tid, stmt = ST[key]
    lhs, rhs = body(stmt).split(" = ")
    check(sp.expand(to_sympy(lhs) - to_sympy(rhs)) == 0, f"identity {tid}")

# ---------- 3. numerics ----------
mp.mp.dps = 40


def largest_root(mv, av, qv):
    roots = mp.polyroots([1, -3*mv, av**2 + 2*qv**2, av**2*mv], maxsteps=200, extraprec=100)
    real = [z.real for z in roots if abs(z.imag) < mp.mpf(10)**-25]
    return max(real), real


def ev(expr_str, env):
    """Evaluate a Lean term string with mpmath; flag negative sqrt arguments."""
    t = re.sub(r"Real\.sqrt (\w+)", r"Real.sqrt(\1)", expr_str).replace("Real.sqrt", "SQ").replace("^", "**")
    neg = []

    def SQ(v):
        if v < -mp.mpf(10)**-30:
            neg.append(v)
        return mp.sqrt(max(v, 0))
    val = eval(t, {"SQ": SQ, **env})
    return val, neg


parent = ST["parent"][1]
concl = parent.split(" → ")[-1]
Xs, Ys, Zs = [p.rsplit(" ≥ ", 1)[0] for p in concl.split(" ∧ ")]


def paper(lam, sig):
    S = mp.sqrt(9 - 3*lam**2*(sig**2 + 1))
    C = mp.cos(mp.acos(3*mp.sqrt(3)*(1 - lam**2)/(3 - lam**2*(sig**2 + 1))**mp.mpf(1.5))/3)
    X2 = 27/(S*(4*C + 1/C) - 4*lam**2*sig**2 + 12)
    Y2 = (S*(4*C + 1/C) - 4*lam**2*sig**2 + 12)/(4*C**2*(3 - lam**2*(sig**2 + 1)) + 4*C*S + 3*lam**2*(1 - sig**2) + 3)
    Z2 = 4*((mp.mpf(2)/3*C*S + 1)**2 + lam**2*(1 - sig**2))/(9*(2 - lam**2*sig**2 + 2*mp.sqrt(1 - lam**2)))
    return X2, Y2, Z2


ineq_keys = ["y-poly", "x-poly", "w-pos", "z-poly", "ph-le-3m", "x", "y", "z"]
random.seed(1)
pts = [(mp.mpf(i)/20, mp.mpf(j)/20) for i in range(21) for j in range(21)]
pts += [(mp.mpf(random.random()), mp.mpf(random.random())) for _ in range(400)]
worst = {"X": 9, "Y": 9, "Z": 9}
maxrel = mp.mpf(0)
bad = 0
for lam, sig in pts:
    for mv in (mp.mpf(1), mp.mpf(3)/7):
        av, qv = mv*lam*mp.sqrt(1 - sig**2), mv*lam*sig
        for sa, sq in ((1, 1), (-1, 1), (1, -1)):
            env = {"m": mv, "a": sa*av, "q": sq*qv}
            rv, real = largest_root(mv, av, qv)
            env["r"] = rv
            # (4.6) closed form
            r46 = mv + 2*mp.sqrt(mv**2 - (av**2 + 2*qv**2)/3)*mp.cos(mp.acos(min(1, 3*mp.sqrt(3)*mv*(mv**2 - av**2 - qv**2)/(3*mv**2 - av**2 - 2*qv**2)**mp.mpf(1.5)))/3)
            ok = abs(r46 - rv) < mp.mpf(10)**-20 and 2*mv - mp.mpf(10)**-30 <= rv <= 3*mv + mp.mpf(10)**-30
            vals = {}
            for nm, e in (("X", Xs), ("Y", Ys), ("Z", Zs)):
                v, neg = ev(e, env)
                vals[nm] = v
                ok = ok and not neg and v >= 1 - mp.mpf(10)**-30
                worst[nm] = min(worst[nm], v)
            # denominators / radicands
            Nv = 6*mv*rv**2 - 4*qv**2*rv - 2*av**2*mv
            ok = ok and rv - mv > 0 and Nv/(rv - mv) > 0 and rv**2 + av**2 > 0
            if lam > 0 and lam < 1:
                X2, Y2, Z2 = paper(lam, sig)
                for nm, p2 in (("X", X2), ("Y", Y2), ("Z", Z2)):
                    maxrel = max(maxrel, abs(vals[nm]**2 - p2)/p2)
            for k in ineq_keys:
                st = body(ST[k][1]).split(" → ")
                for i, h in enumerate(st):
                    tol = mp.mpf(10)**-20
                    if " = " in h:
                        u, w = h.split(" = ")
                        good = abs(ev(u, env)[0] - ev(w, env)[0]) < tol
                    elif " ≤ " in h:
                        u, w = h.split(" ≤ ")
                        good = ev(u, env)[0] <= ev(w, env)[0] + tol
                    elif " ≥ " in h:
                        u, w = h.split(" ≥ ")
                        good = ev(u, env)[0] >= ev(w, env)[0] - tol
                    else:
                        u, w = h.split(" < ")
                        good = ev(u, env)[0] < ev(w, env)[0]
                    ok = ok and good
                    if not good:
                        print("   ", k, "hyp" if i < len(st) - 1 else "CONCLUSION", "fails:", h[:60])
            if not ok:
                bad += 1
                if bad <= 5:
                    print("   failing point lam, sig, m, signs:", mp.nstr(lam, 6), mp.nstr(sig, 6), mp.nstr(mv, 4), sa, sq)
check(bad == 0, f"numerics on {len(pts)*6} points: (4.6) == largest root in [2m,3m], X,Y,Z >= 1, radicands/denominators, all intermediate inequality targets")
print("   min X, Y, Z over the sample:", {k: mp.nstr(v, 8) for k, v in worst.items()})
check(maxrel < mp.mpf(10)**-20, f"literal X^2, Y^2, Z^2 == paper (4.9)-(4.10) (max rel err {mp.nstr(maxrel, 3)})")
# extremal lambda = 1 (4.11) and Kerr extremal numbers (Sec. 3.1)
for sig in (mp.mpf(0), mp.mpf(1)/3, mp.mpf(1)):
    env = {"m": mp.mpf(1), "a": mp.sqrt(1 - sig**2), "q": sig}
    env["r"] = largest_root(1, env["a"], env["q"])[0]
    X, Y, Z = (ev(e, env)[0] for e in (Xs, Ys, Zs))
    e411 = (27/(12 - 4*sig**2 + 8*mp.sqrt(2 - sig**2)), mp.mpf(2)/3*(1 + 1/mp.sqrt(2 - sig**2)), mp.mpf(8)/9*(1 + 1/mp.sqrt(2 - sig**2)))
    check(max(abs(X**2 - e411[0]), abs(Y**2 - e411[1]), abs(Z**2 - e411[2])) < mp.mpf(10)**-18, f"(4.11) extremal sigma={mp.nstr(sig,3)}")
    if sig == 0:
        check(abs(X - mp.mpf("1.0762")) < 5e-5 and abs(Y - mp.mpf("1.0668")) < 5e-5 and abs(Z - mp.mpf("1.2318")) < 5e-5,
              f"extremal Kerr X,Y,Z = {mp.nstr(X,6)}, {mp.nstr(Y,6)}, {mp.nstr(Z,6)} (paper 1.0762, 1.0668, 1.2318)")
# Schwarzschild: equality
env = {"m": mp.mpf(1), "a": mp.mpf(0), "q": mp.mpf(0), "r": mp.mpf(3)}
check(all(abs(ev(e, env)[0] - 1) < mp.mpf(10)**-30 for e in (Xs, Ys, Zs)), "Schwarzschild: X = Y = Z = 1")

# generic lemmas on random inputs
okg = True
for _ in range(3000):
    R = lambda lo=-5, hi=5: mp.mpf(random.uniform(lo, hi))
    bb, cc, xx = R(), R(), R()
    if xx**2 + bb*xx + cc <= 0:
        sv = (-bb + mp.sqrt(bb**2 - 4*cc))/2
        okg = okg and sv >= xx and abs(sv**2 + bb*sv + cc) < 1e-20
    dd, BB = R(0.01, 5), R(0.01, 5)
    AA = 3*BB*dd*(1 + R(0, 2))
    okg = okg and mp.sqrt(AA/dd)/(mp.sqrt(3)*mp.sqrt(BB)) >= 1 - 1e-30
    mm = R(0.01, 5)
    AA = 27*mm**2*dd*R(0.001, 1)
    okg = okg and 3*mp.sqrt(3)*mm/mp.sqrt(AA/dd) >= 1 - 1e-30
    UU = R(0.01, 5)
    VV = 9*UU/4*(1 + R(0, 2))
    okg = okg and 2*mp.sqrt(VV)/(3*mp.sqrt(UU)) >= 1 - 1e-30
check(okg, "generic lemmas quad-root witness, y-final, x-final, z-ratio on random inputs")

print("FAILURES:", fails if fails else "none")
