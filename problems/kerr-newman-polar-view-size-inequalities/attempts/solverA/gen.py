"""Solver A generator: restricted-language steps for the root-location, Y and X chains.
Writes steps/<name>.json. Premises are written L('<file>') -> Mitty_<fp>.result.
Reflection via Lean.Grind.CommRing (reflect.py, adapted from the Hod ext B1 attempt)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reflect as R

LEAN = os.path.join(HERE, "..", "..", "lean")
FP = {}
for f in os.listdir(LEAN):
    if f.endswith(".target.json"):
        FP[f[:-12]] = None
import subprocess
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, ROOT)
from mitty import research  # noqa
for k in FP:
    FP[k] = research.proposed(json.load(open(os.path.join(LEAN, k + ".target.json"))))


def L(key):
    return f"Mitty_{FP[key]}.result"


def pre(s, subs=None):
    subs = subs or {}

    def go(e):
        k = e[0]
        if k == 'num': return str(e[1])
        if k == 'var': return subs.get(e[1], e[1])
        if k == 'neg': return f"(Neg.neg {go(e[1])})"
        if k == '^': return f"(Monoid.npow {e[2]} {go(e[1])})"
        # homogeneous ops so the expected type (Real) propagates to numerals (HMul would default them to Nat)
        n = {'+': 'Add.add', '-': 'Sub.sub', '*': 'Mul.mul'}[k]
        return f"({n} {go(e[1])} {go(e[2])})"
    return go(R.parse(s))


def ctxs(vars, subs):
    leaves = [subs.get(v, v) for v in vars]

    def ctx(lo, hi):
        if hi - lo == 1: return f"(Lean.RArray.leaf {leaves[lo]})"
        mid = (lo + hi) // 2
        return f"(Lean.RArray.branch {mid} {ctx(lo, mid)} {ctx(mid, hi)})"
    return ctx(0, len(vars))


def refl(lhs, rhs, vars, subs=None):
    subs = subs or {}
    C = ctxs(vars, subs)
    return (f"(Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {C} "
            f"{R.expr(R.parse(lhs), vars)} {R.expr(R.parse(rhs), vars)} rfl)")


def refl_steps(lhs, rhs, vars, subs=None, nice=False):
    """Close the current goal `L = R` by reflection, one side per step. nice: goal RHS may be a metavariable,
    fixed first to pre(rhs)."""
    subs = subs or {}
    C = ctxs(vars, subs)
    DA = f"(Lean.Grind.CommRing.Expr.denote {C} {R.expr(R.parse(lhs), vars)})"
    DB = f"(Lean.Grind.CommRing.Expr.denote {C} {R.expr(R.parse(rhs), vars)})"
    st = [f"apply Eq.trans (Eq.refl {DA})", "apply Eq.symm"]
    if nice:
        st.append(f"apply Eq.trans (Eq.refl {pre(rhs, subs)})")
    st += [f"apply Eq.trans (Eq.refl {DB})", "apply Eq.symm", "apply Lean.Grind.CommRing.Expr.eq_of_toPoly_eq", "rfl"]
    return st


G = "Lean.Grind.CommRing."
LIMIT = 1900


def reify(node, C, V, out):
    s = f"exact Eq.symm ({G}Expr.denote_toPoly {C} {R.expr(node, V)})"
    if len(s) <= LIMIT:
        out.append(s)
        return
    k = node[0]
    if k in ("+", "*"):
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out)
        reify(node[2], C, V, out)
        out += ["apply Eq.symm", f"apply {G}Poly.denote_" + ("combine" if k == "+" else "mul")]
        return
    if k == "-":
        out += ["apply Eq.trans", "apply sub_eq_add_neg"]
        reify(("+", node[1], ("neg", node[2])), C, V, out)
        return
    raise ValueError(f"cannot split node {k} of length {len(s)}")


def identity_steps(lhs, rhs, vars, subs=None):
    """Split reflection (Hod extA technique): goal lhs = rhs."""
    subs = subs or {}
    C = ctxs(vars, subs)
    out = ["apply Eq.trans"]
    reify(R.parse(lhs), C, vars, out)
    out += ["apply Eq.symm", "apply Eq.trans"]
    reify(R.parse(rhs), C, vars, out)
    return out + ["apply congrArg", "rfl"]


def ident(lhs, rhs, vars, subs=None, nice=False):
    st = refl_steps(lhs, rhs, vars, subs, nice)
    if max(len(s) for s in st) <= 2048:
        return st
    if nice:
        return ["apply Eq.symm", f"apply Eq.trans (Eq.refl {pre(rhs, subs)})"] + identity_steps(rhs, lhs, vars, subs)
    return identity_steps(lhs, rhs, vars, subs)


P = "r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m"
N = "6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m"
V4 = ["m", "a", "q", "r"]
S = {}

# ---------------- identities
S["cubic-diff"] = ["intro m a q r s"] + refl_steps(
    "(s ^ 3 - 3 * m * s ^ 2 + (a ^ 2 + 2 * q ^ 2) * s + a ^ 2 * m) - (" + P + ")",
    "(s - r) * (s ^ 2 + (r - 3 * m) * s + (r ^ 2 - 3 * m * r + a ^ 2 + 2 * q ^ 2))", ["m", "a", "q", "r", "s"])
S["cubic-2m-id"] = ["intro m a q"] + refl_steps(
    "(2 * m) ^ 3 - 3 * m * (2 * m) ^ 2 + (a ^ 2 + 2 * q ^ 2) * (2 * m) + a ^ 2 * m",
    "-(m * (4 * (m ^ 2 - a ^ 2 - q ^ 2) + a ^ 2))", ["m", "a", "q"])
S["le3m-id"] = ["intro m a q r"] + refl_steps(
    "r ^ 2 * (3 * m - r) + (" + P + ")", "(a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m", V4)
S["y-id"] = ["intro m a q r"] + refl_steps(
    "(r + m) * (" + N + " - 3 * (r ^ 2 + a ^ 2) * (r - m))",
    "2 * r * (2 * m * r - q ^ 2) * (3 * m - r) + (m - 3 * r) * (" + P + ")", V4)
S["x-id"] = ["intro m a q r"] + identity_steps(
    "(r + m) * (27 * m ^ 2 * (r - m) - (" + N + "))",
    "m * (3 * m - r) * (8 * r ^ 2 - 3 * m * r - 9 * m ^ 2) + 4 * q ^ 2 * r ^ 2 + 2 * m * (" + P + ")", V4)

# ---------------- quad-root
# s = (-b + t) * h, t = sqrt(b^2 - 4c), h = 1/2
T = "(Real.sqrt (Sub.sub (Monoid.npow 2 b) (Mul.mul 4 c)))"
H = "(Div.div 1 2)"
SUB = {"t": T, "h": H}
H2H = "(mul_one_div_cancel two_ne_zero)"       # 2 * (1/2) = 1
# (2x+b)^2 - (b^2-4c) = 4*(x^2+b*x+c)
HSQ = (f"(Iff.mp sub_nonpos (Eq.trans_le {refl('(2*x+b)^2 - (b^2 - 4*c)', '4*(x^2+b*x+c)', ['b', 'c', 'x'])} "
       f"(mul_nonpos_of_nonneg_of_nonpos zero_le_four hx)))")
HD = f"(le_trans (sq_nonneg {pre('2*x+b')}) {HSQ})"
HLE = f"(le_trans (le_abs_self {pre('2*x+b')}) (Real.abs_le_sqrt {HSQ}))"   # 2x+b <= t
S["quad-root"] = [
    "intro b c x hx",
    f"apply Exists.intro {pre('(-b + t) * h', SUB)}",
    "apply And.intro",
    "apply Iff.mp sub_nonpos",
    "apply Eq.trans_le",
] + refl_steps("x - (-b + t) * h", "(2*x + b - t) * h + x * (1 - 2*h)", ["b", "c", "x", "t", "h"], SUB, nice=True) + [
    f"exact add_nonpos (mul_nonpos_of_nonpos_of_nonneg (Iff.mpr sub_nonpos {HLE}) (le_of_lt one_half_pos)) "
    f"(le_of_eq (mul_eq_zero_of_right x (sub_eq_zero_of_eq (Eq.symm {H2H}))))",
    "apply Eq.trans",
] + refl_steps("((-b + t) * h) ^ 2 + b * ((-b + t) * h) + c",
               "(t^2 - (b^2 - 4*c)) * h^2 + (2*h - 1) * (b^2*h - b*t*h - c*(1 + 2*h))",
               ["b", "c", "x", "t", "h"], SUB, nice=True) + [
    f"exact Eq.trans (congr (congrArg HAdd.hAdd (mul_eq_zero_of_left (sub_eq_zero_of_eq (Real.sq_sqrt {HD})) (Monoid.npow 2 {H}))) "
    f"(mul_eq_zero_of_left (sub_eq_zero_of_eq {H2H}) {pre('b^2*h - b*t*h - c*(1 + 2*h)', SUB)})) (add_zero 0)"]

# ---------------- cubic-at-2m
HK = "(Iff.mpr sub_nonneg (Iff.mpr le_sub_iff_add_le' hdom))"   # 0 <= m^2 - a^2 - q^2
S["cubic-at-2m"] = [
    "intro m a q hm hdom",
    f"exact le_of_eq_of_le ({L('cubic-2m-id')} m a q) (Iff.mpr neg_nonpos (mul_nonneg (le_of_lt hm) "
    f"(add_nonneg (mul_nonneg zero_le_four {HK}) (sq_nonneg a))))"]

# ---------------- ph-ge-2m
B_ = pre("r - 3 * m")
C_ = pre("r ^ 2 - 3 * m * r + a ^ 2 + 2 * q ^ 2")
M2 = pre("2 * m")
HPROD = (f"(Eq.trans_le (Eq.symm ({L('cubic-diff')} m a q r {M2})) "
         f"(Iff.mpr sub_nonpos (le_of_le_of_eq ({L('cubic-at-2m')} m a q hm hdom) (Eq.symm hp))))")
HG = f"(nonpos_of_mul_nonpos_right {HPROD} (Iff.mpr sub_pos hlt))"
HPS = (f"(Eq.trans (eq_of_sub_eq_zero (Eq.trans ({L('cubic-diff')} m a q r s) "
       f"(mul_eq_zero_of_right (Sub.sub s r) (And.right hs)))) hp)")
S["ph-ge-2m"] = [
    "intro m a q r hm hdom hp hmax",
    "apply le_of_not_gt",
    "intro hlt",
    f"apply Exists.elim ({L('quad-root')} {B_} {C_} {M2} {HG})",
    "intro s hs",
    f"exact absurd (hmax s {HPS}) (not_le_of_gt (lt_of_lt_of_le hlt (And.left hs)))"]

# ---------------- ph-le-3m
HR0 = "(le_trans (le_of_lt (mul_pos two_pos hm)) h2)"
HRP = "(lt_of_lt_of_le (mul_pos two_pos hm) h2)"
S["ph-le-3m"] = [
    "intro m a q r hm h2 hp",
    "apply le_of_not_gt",
    "intro h",
    f"exact not_le_of_gt (add_neg_of_neg_of_nonpos (mul_neg_of_pos_of_neg (pow_pos {HRP} 2) (Iff.mpr sub_neg h)) (le_of_eq hp)) "
    f"(le_of_le_of_eq (add_nonneg (mul_nonneg (add_nonneg (sq_nonneg a) (mul_nonneg zero_le_two (sq_nonneg q))) {HR0}) "
    f"(mul_nonneg (sq_nonneg a) (le_of_lt hm))) (Eq.symm ({L('le3m-id')} m a q r)))"]

# ---------------- y-poly
HM0 = "(le_of_lt hm)"
HU = "(Iff.mpr sub_nonneg h2)"
HV = "(Iff.mpr sub_nonneg h3)"
H2MR = (f"(add_nonneg (add_nonneg (add_nonneg (mul_nonneg (mul_nonneg zero_le_two {HM0}) {HU}) "
        f"(mul_nonneg zero_le_three (sq_nonneg m))) {HK}) (sq_nonneg a))")
FY = "2 * r * (2 * m * (r - 2 * m) + 3 * m ^ 2 + (m ^ 2 - a ^ 2 - q ^ 2) + a ^ 2) * (3 * m - r) + (m - 3 * r) * (" + P + ")"
HFY = (f"(add_nonneg (mul_nonneg (mul_nonneg (mul_nonneg zero_le_two {HR0}) {H2MR}) {HV}) "
       f"(le_of_eq (Eq.symm (mul_eq_zero_of_right {pre('m - 3 * r')} hp))))")
S["y-poly"] = [
    "intro m a q r hm hdom h2 h3 hp",
    "apply Iff.mp sub_nonneg",
    "apply nonneg_of_mul_nonneg_right",
    f"apply le_of_le_of_eq {HFY}",
] + ident(FY, "(r + m) * (" + N + " - 3 * (r ^ 2 + a ^ 2) * (r - m))", V4, nice=True) + [
    f"exact add_pos_of_pos_of_nonneg {HRP} {HM0}"]

# ---------------- x-poly
FX = ("m * (3 * m - r) * (8 * (r - 2 * m) ^ 2 + 29 * m * (r - 2 * m) + 17 * m ^ 2) + 4 * q ^ 2 * r ^ 2 + 2 * m * (" + P + ")")
HFX = (f"(add_nonneg (add_nonneg (mul_nonneg (mul_nonneg {HM0} {HV}) (add_nonneg (add_nonneg "
       f"(mul_nonneg (Nat.ofNat_nonneg 8) (sq_nonneg {pre('r - 2 * m')})) (mul_nonneg (mul_nonneg (Nat.ofNat_nonneg 29) {HM0}) {HU})) "
       f"(mul_nonneg (Nat.ofNat_nonneg 17) (sq_nonneg m)))) (mul_nonneg (mul_nonneg zero_le_four (sq_nonneg q)) (sq_nonneg r))) "
       f"(le_of_eq (Eq.symm (mul_eq_zero_of_right {pre('2 * m')} hp))))")
S["x-poly"] = [
    "intro m a q r hm hdom h2 h3 hp",
    "apply Iff.mp sub_nonneg",
    "apply nonneg_of_mul_nonneg_right",
    f"apply le_of_le_of_eq {HFX}",
] + ident(FX, "(r + m) * (27 * m ^ 2 * (r - m) - (" + N + "))", V4, nice=True) + [
    f"exact add_pos_of_pos_of_nonneg {HRP} {HM0}"]

# ---------------- y-final
S["y-final"] = [
    "intro A B d hd hB h",
    "apply Iff.mpr (one_le_div (mul_pos (Iff.mpr Real.sqrt_pos three_pos) (Iff.mpr Real.sqrt_pos hB)))",
    "apply le_of_eq_of_le (Eq.symm (Real.sqrt_mul zero_le_three B))",
    "apply Real.sqrt_le_sqrt",
    "apply le_of_eq_of_le (Eq.symm (Eq.trans (mul_div_assoc (Mul.mul 3 B) d d) (Eq.trans (congrArg (HMul.hMul (Mul.mul 3 B)) (div_self (LT.lt.ne' hd))) (mul_one (Mul.mul 3 B)))))",
    "exact Iff.mpr (div_le_div_iff_of_pos_right hd) h"]

# ---------------- x-final
K27 = pre("27 * m ^ 2")
SS = {"s": "(Real.sqrt 3)"}
S["x-final"] = [
    "intro m A d hm hd hA h",
    "apply Iff.mpr (one_le_div (Iff.mpr Real.sqrt_pos (div_pos hA hd)))",
    "apply Iff.mpr (Real.sqrt_le_left (le_of_lt (mul_pos (mul_pos three_pos (Iff.mpr Real.sqrt_pos three_pos)) hm)))",
    f"apply le_of_le_of_eq (le_of_le_of_eq (Iff.mpr (div_le_div_iff_of_pos_right hd) h) (Eq.trans (mul_div_assoc {K27} d d) "
    f"(Eq.trans (congrArg (HMul.hMul {K27}) (div_self (LT.lt.ne' hd))) (mul_one {K27}))))",
    "apply Eq.symm",
    f"apply Eq.trans (Eq.trans {refl('(3*s*m)^2', '9*m^2*s^2', ['m', 's'], SS)} (Eq.refl {pre('9*m^2*s^2', SS)}))",
    f"exact Eq.trans (congrArg (HMul.hMul {pre('9*m^2')}) (Real.sq_sqrt zero_le_three)) {refl('9*m^2*3', '27*m^2', ['m'])}"]

# ---------------- y, x (assembly)
DPOS = "(Iff.mpr sub_pos (lt_of_lt_of_le (lt_two_mul_self hm) h2))"
BPOS = f"(add_pos_of_pos_of_nonneg (pow_pos {HRP} 2) (sq_nonneg a))"
YP = f"({L('y-poly')} m a q r hm hdom h2 h3 hp)"
S["y"] = [
    "intro m a q r hm hdom h2 h3 hp",
    f"exact {L('y-final')} {pre(N)} {pre('r ^ 2 + a ^ 2')} {pre('r - m')} {DPOS} {BPOS} {YP}"]
S["x"] = [
    "intro m a q r hm hdom h2 h3 hp",
    f"exact {L('x-final')} m {pre(N)} {pre('r - m')} hm {DPOS} (lt_of_lt_of_le (mul_pos (mul_pos three_pos {BPOS}) {DPOS}) {YP}) "
    f"({L('x-poly')} m a q r hm hdom h2 h3 hp)"]

DEPS = {"cubic-at-2m": ["cubic-2m-id"], "ph-ge-2m": ["cubic-diff", "quad-root", "cubic-at-2m"],
        "ph-le-3m": ["le3m-id"], "y": ["y-final", "y-poly"], "x": ["x-final", "x-poly", "y-poly"]}

if __name__ == "__main__":
    os.makedirs(os.path.join(HERE, "steps"), exist_ok=True)
    for k, v in S.items():
        for st in v:
            assert len(st) <= 2048 and st.isascii(), (k, len(st))
        json.dump(v, open(os.path.join(HERE, "steps", k + ".json"), "w"), indent=1)
        print(k, len(v), max(len(s) for s in v))
