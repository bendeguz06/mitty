"""Generator of restricted-language step lists for PART B1 (writes steps/<name>.json).
Infix polynomial strings are converted to prefix HAdd/HMul/... form (pre) or to Grind reflection (refl)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reflect as R

def pre(s, subs=None):
    subs = subs or {}
    def go(e):
        k = e[0]
        if k == 'num': return str(e[1])
        if k == 'var': return subs.get(e[1], e[1])
        if k == 'neg': return f"(Neg.neg {go(e[1])})"
        if k == '^': return f"(HPow.hPow {go(e[1])} {e[2]})"
        n = {'+': 'HAdd.hAdd', '-': 'HSub.hSub', '*': 'HMul.hMul'}[k]
        # NOTE: a numeral as LEFT operand of a power-typed right operand defaults to Nat; certificates avoid it.
        return f"({n} {go(e[1])} {go(e[2])})"
    return go(R.parse(s))

def refl(lhs, rhs, vars, subs=None):
    """vars: list of variable names used in lhs/rhs; subs maps a name to the Lean term placed in the RArray leaf."""
    subs = subs or {}
    leaves = [subs.get(v, v) for v in vars]
    def ctx(lo, hi):
        if hi - lo == 1: return f"(Lean.RArray.leaf {leaves[lo]})"
        mid = (lo + hi) // 2
        return f"(Lean.RArray.branch {mid} {ctx(lo, mid)} {ctx(mid, hi)})"
    return (f"(Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {ctx(0, len(vars))} "
            f"{R.expr(R.parse(lhs), vars)} {R.expr(R.parse(rhs), vars)} rfl)")


def refl_steps(lhs, rhs, vars, subs=None, nice=False):
    """Steps closing the CURRENT goal `L = R` by reflection, one side per step (keeps steps < 2048 chars).
    If nice=True the goal's right side may be a metavariable: it is first fixed to pre(rhs)."""
    subs = subs or {}
    leaves = [subs.get(v, v) for v in vars]
    def ctx(lo, hi):
        if hi - lo == 1: return f"(Lean.RArray.leaf {leaves[lo]})"
        mid = (lo + hi) // 2
        return f"(Lean.RArray.branch {mid} {ctx(lo, mid)} {ctx(mid, hi)})"
    C = ctx(0, len(vars))
    DA = f"(Lean.Grind.CommRing.Expr.denote {C} {R.expr(R.parse(lhs), vars)})"
    DB = f"(Lean.Grind.CommRing.Expr.denote {C} {R.expr(R.parse(rhs), vars)})"
    st = [f"apply Eq.trans (Eq.refl {DA})", "apply Eq.symm"]
    if nice:
        st.append(f"apply Eq.trans (Eq.refl {pre(rhs, subs)})")
    st += [f"apply Eq.trans (Eq.refl {DB})", "apply Eq.symm", "apply Lean.Grind.CommRing.Expr.eq_of_toPoly_eq", "rfl"]
    return st

def PP(r, T, a="a", Q="Q"):
    return f"{r} ^ 2 * ({T} ^ 2 - 4 * p ^ 2 * ({r} ^ 2 + {a} ^ 2)) - (2 * M * {r} - {Q} ^ 2) * ({T} - 2 * p * {a}) ^ 2"

FP = {}
import re
for line in open(os.path.join(HERE, "..", "..", "lean", "EXT_PLAN.md")):
    m = re.match(r"\| ext-([a-z0-9-]+) \| (\S+) \| ([0-9a-f]{64}) \|", line)
    if m: FP[m.group(1)] = m.group(3)
def L(key): return f"Mitty_{FP[key]}.result"

S = {}
X = "HSub.hSub (HSub.hSub (HPow.hPow M 2) (HPow.hPow a 2)) (HPow.hPow Q 2)"   # M^2 - a^2 - Q^2
SQ = f"(Real.sqrt ({X}))"
RP = f"(HAdd.hAdd M {SQ})"                                                  # r_+
HQ = "(le_trans (le_add_of_nonneg_left (sq_nonneg a)) hK)"                  # Q^2 <= M^2 from hK
HX0 = "(Iff.mpr sub_nonneg (Iff.mpr le_sub_iff_add_le' hK))"                # 0 <= M^2-a^2-Q^2
def nn4(*fs):  # 0 <= 4 * f1 * f2 ...  (left-assoc), fs are nonneg proofs
    t = "zero_le_four"
    for f in fs: t = f"(mul_nonneg {t} {f})"
    return t

# ---------------- p0-neg
rhs = "-(p^2*4*(r^4 + a^2*r^2 + a^2*(M^2-Q^2) + a^2*M*(r-M) + a^2*M*r))"
hr0 = "(lt_of_lt_of_le hM hr)"
A = f"(pow_pos {hr0} 4)"
B = "(mul_nonneg (sq_nonneg a) (sq_nonneg r))"
C = "(mul_nonneg (sq_nonneg a) (Iff.mpr sub_nonneg hQ))"
D = "(mul_nonneg (mul_nonneg (sq_nonneg a) (le_of_lt hM)) (Iff.mpr sub_nonneg hr))"
E = f"(mul_nonneg (mul_nonneg (sq_nonneg a) (le_of_lt hM)) (le_of_lt {hr0}))"
S["p0-neg"] = ["intro M a Q r p hM hp hQ hr",
               "apply lt_of_eq_of_lt"] + refl_steps(PP("r", "0"), rhs, ["M", "a", "Q", "r", "p"], nice=True) + [
               "apply Iff.mpr neg_lt_zero",
               f"exact mul_pos (mul_pos (pow_pos hp 2) four_pos) (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg {A} {B}) {C}) {D}) {E})"]

# ---------------- ivt
CONT1 = ("(Continuous.sub (Continuous.mul continuous_const (Continuous.sub (Continuous.pow continuous_id 2) continuous_const)) "
         "(Continuous.mul continuous_const (Continuous.pow (Continuous.sub continuous_id continuous_const) 2)))")
S["ivt"] = ["intro M a Q r p T1 hT1 h0 h1",
            f"apply Exists.elim (intermediate_value_Ioo hT1 (Continuous.continuousOn {CONT1}) (And.intro h0 h1))",
            "intro c hc",
            "exact Exists.intro c (And.intro (And.left (And.left hc)) (And.intro (And.right (And.left hc)) (And.right hc)))"]

# ---------------- witness
cert = "4*p^2*(Q^2*(10*M-a)^2 + M^2*(60*(M+a)^2 + 75*(M^2-a^2) + 80*M^2 + 4*M^2))"
wl = "(3 * M) ^ 2 * ((20 * p * M) ^ 2 - 4 * p ^ 2 * ((3 * M) ^ 2 + a ^ 2)) - (2 * M * (3 * M) - Q ^ 2) * ((20 * p * M) - 2 * p * a) ^ 2"
HMa = "(Iff.mpr sub_nonneg (le_trans (le_add_of_nonneg_right (sq_nonneg Q)) hK))"
def nnk(k, *fs):
    t = f"(Nat.ofNat_nonneg {k})"
    for f in fs: t = f"(mul_nonneg {t} {f})"
    return t
WPOS = (f"(mul_pos (mul_pos four_pos (pow_pos hp 2)) (add_pos_of_nonneg_of_pos (mul_nonneg (sq_nonneg Q) (sq_nonneg {pre('10*M-a')})) "
        f"(mul_pos (pow_pos hM 2) (add_pos_of_nonneg_of_pos (add_nonneg (add_nonneg (mul_nonneg (Nat.ofNat_nonneg 60) (sq_nonneg {pre('M+a')})) "
        f"(mul_nonneg (Nat.ofNat_nonneg 75) {HMa})) (mul_nonneg (Nat.ofNat_nonneg 80) (sq_nonneg M))) (mul_pos four_pos (pow_pos hM 2))))))")
HS = (f"(le_trans (Real.sqrt_le_sqrt (le_trans (sub_le_self {pre('M^2-a^2')} (sq_nonneg Q)) (sub_le_self {pre('M^2')} (sq_nonneg a)))) "
      f"(le_of_eq (Real.sqrt_sq (le_of_lt hM))))")
H2M = f"(lt_of_sub_pos (lt_of_lt_of_eq hM {refl('M', '3*M - (M+M)', ['M'])}))"
S["witness"] = ["intro M a Q p hM hp hK",
                "apply And.intro",
                f"exact lt_of_le_of_lt (add_le_add_left {HS} M) {H2M}",
                f"apply lt_of_lt_of_eq {WPOS}"] + refl_steps(cert, wl, ['M', 'a', 'Q', 'p'])

# ---------------- horizon-delta
S["horizon-delta"] = ["intro M a Q r hK hr", "apply Eq.trans"] + refl_steps("r^2 - 2*M*r + a^2 + Q^2",
    "(r - (M + s)) * (r - M + s) + (s^2 - (M^2 - a^2 - Q^2))", ["M", "a", "Q", "r", "s"], {"s": SQ}, nice=True) + [
    f"exact Eq.trans (congr (congrArg HAdd.hAdd (mul_eq_zero_of_left (sub_eq_zero_of_eq hr) {pre('r - M + s', {'s': SQ})})) (sub_eq_zero_of_eq (Real.sq_sqrt {HX0}))) (add_zero 0)"]

# ---------------- horizon-mono
S["horizon-mono"] = ["intro M a Q a2 Q2 h0 h1", "exact add_lt_add_left (Real.sqrt_lt_sqrt h0 h1) M"]

# ---------------- pp-continuous
S["pp-continuous"] = ["intro M a Q p",
    "exact Continuous.sub (Continuous.mul (Continuous.pow continuous_fst 2) (Continuous.sub (Continuous.pow continuous_snd 2) "
    "(Continuous.mul continuous_const (Continuous.add (Continuous.pow continuous_fst 2) continuous_const)))) "
    "(Continuous.mul (Continuous.sub (Continuous.mul continuous_const continuous_fst) continuous_const) "
    "(Continuous.pow (Continuous.sub continuous_snd continuous_const) 2))"]

# ---------------- box-min  (pp-continuous inlined: the ranked context did not offer it)
PPCONT = ("(Continuous.sub (Continuous.mul (Continuous.pow continuous_fst 2) (Continuous.sub (Continuous.pow continuous_snd 2) "
    "(Continuous.mul continuous_const (Continuous.add (Continuous.pow continuous_fst 2) continuous_const)))) "
    "(Continuous.mul (Continuous.sub (Continuous.mul continuous_const continuous_fst) continuous_const) "
    "(Continuous.pow (Continuous.sub continuous_snd continuous_const) 2)))")
HSET = (f"(IsCompact.inter_right (IsCompact.prod isCompact_Icc isCompact_Icc) (isClosed_le continuous_const {PPCONT}))")
MEM = ("(And.intro (And.intro (And.intro (And.left hT) (And.left (And.right hT))) (And.intro (And.left (And.right (And.right hT))) "
       "(And.left (And.right (And.right (And.right hT)))))) (And.right (And.right (And.right (And.right hT)))))")
S["box-min"] = ["intro M a Q p r1 R T1 hex",
    "apply Exists.elim hex", "intro r hr", "apply Exists.elim hr", "intro T hT",
    f"apply Exists.elim (IsCompact.exists_isMinOn {HSET} (Exists.intro (Prod.mk r T) {MEM}) (Continuous.continuousOn continuous_snd))",
    "intro z hz",
    "apply Exists.intro (Prod.fst z)", "apply Exists.intro (Prod.snd z)",
    "apply And.intro", "exact And.left (And.left (And.left (And.left hz)))",
    "apply And.intro", "exact And.right (And.left (And.left (And.left hz)))",
    "apply And.intro", "exact And.left (And.right (And.left (And.left hz)))",
    "apply And.intro", "exact And.right (And.right (And.left (And.left hz)))",
    "apply And.intro", "exact And.right (And.left hz)",
    "intro r2 T2 h1 h2 h3 h4 h5",
    "exact Iff.mp isMinOn_iff (And.right hz) (Prod.mk r2 T2) (And.intro (And.intro (And.intro h1 h2) (And.intro h3 h4)) h5)"]

# ---------------- sinf-compare
S["sinf-compare"] = ["intro S1 S2 t0 t1 h1 h2 h3 h4 h5",
    "exact lt_of_le_of_lt (csInf_le (Exists.intro 0 h3) h4) (lt_of_lt_of_le h5 (le_csInf h1 h2))"]

# ---------------- charge-gain
v7 = ["M", "a", "Q", "Q2", "r", "T", "p"]
W = "r^2*(T + 2*p*a) - (2*M*r - Q^2)*(T - 2*p*a)"
TP = pre("T - 2*p*a")
S["charge-gain"] = ["intro M a Q Q2 r T p hp hr hQQ hP",
    "apply lt_of_lt_of_eq",
    "apply add_pos_of_nonneg_of_pos hP",
    "apply mul_pos (Iff.mpr sub_pos hQQ)",
    f"apply lt_of_le_of_ne (sq_nonneg {TP})",
    "apply Ne.symm", "apply pow_ne_zero",
    "intro h0",
    "apply absurd hP",
    "apply not_le_of_gt",
    "apply Eq.trans_lt"] + refl_steps(PP("r", "T"), f"(T - 2*p*a)*({W}) - p^2*4*r^4", v7, nice=True) + [
    "apply Iff.mpr sub_neg",
    f"apply Eq.trans_lt (mul_eq_zero_of_left h0 {pre(W)})",
    "exact mul_pos (mul_pos (pow_pos hp 2) four_pos) (pow_pos hr 4)"] + refl_steps(
    PP("r", "T") + " + (Q2^2 - Q^2)*(T - 2*p*a)^2", PP("r", "T", Q="Q2"), v7)

# ---------------- max-property
HRM = f"(le_trans (le_add_of_nonneg_right (Real.sqrt_nonneg ({X}))) hr)"
S["max-property"] = ["intro M a Q p T0 hM hp hK hT0 hmin r hr",
    "apply le_of_not_gt", "intro hpos",
    f"apply Exists.elim ({L('ivt')} M a Q r p T0 (le_of_lt hT0) ({L('p0-neg')} M a Q r p hM hp {HQ} {HRM}) hpos)",
    "intro T hT",
    "exact absurd (hmin r T hr (And.left hT) (le_of_eq (Eq.symm (And.right (And.right hT))))) (not_le_of_gt (And.left (And.right hT)))"]

# ---------------- minimiser
HQK = HQ
P20 = pre("20*p*M"); P9 = pre("9*M"); P3 = pre("3*M")
WIT = f"({L('witness')} M a Q p hM hp hK)"
H39 = f"(le_of_lt (lt_of_sub_pos (lt_of_lt_of_eq (add_pos (mul_pos four_pos hM) (add_pos hM hM)) {refl('4*M + (M+M)', '9*M - 3*M', ['M'])})))"
H0T = "(le_of_lt (mul_pos (mul_pos Nat.ofNat_pos hp) hM))"
HM9 = f"(lt_of_sub_pos (lt_of_lt_of_eq (add_pos (mul_pos four_pos hM) (mul_pos four_pos hM)) {refl('4*M + 4*M', '9*M - M', ['M'])}))"
H20 = f"(lt_of_sub_pos (lt_of_lt_of_eq (mul_pos (mul_pos two_pos hp) (Iff.mpr sub_pos hR)) {refl('2*p*(r - 9*M)', '2*p*(r+M) - 20*p*M', ['M', 'p', 'r'])}))"
H5 = "And.right (And.right (And.right (And.right (And.right hT))))"
S["minimiser"] = ["intro M a Q p hM hp hK",
    f"apply Exists.elim ({L('box-min')} M a Q p {RP} {P9} {P20} (Exists.intro {P3} (Exists.intro {P20} (And.intro (le_of_lt (And.left {WIT})) (And.intro {H39} (And.intro {H0T} (And.intro (le_refl {P20}) (le_of_lt (And.right {WIT})))))))))",
    "intro r0 h", "apply Exists.elim h", "intro T0 hT",
    "apply Exists.intro r0", "apply Exists.intro T0",
    "apply And.intro", "exact And.left hT",
    "apply And.intro",
    "apply lt_of_le_of_ne (And.left (And.right (And.right hT)))",
    "intro h0",
    "apply absurd (And.left (And.right (And.right (And.right (And.right hT)))))",
    "apply not_le_of_gt",
    "apply Eq.subst h0",
    f"exact {L('p0-neg')} M a Q r0 p hM hp {HQ} (le_trans (le_add_of_nonneg_right (Real.sqrt_nonneg ({X}))) (And.left hT))",
    "apply And.intro", "exact And.left (And.right (And.right (And.right (And.right hT))))",
    "intro r T hr hT0 hP",
    f"apply Or.elim (le_or_gt r {P9})",
    "intro hR",
    f"apply Or.elim (le_or_gt T {P20})",
    "intro hT1",
    f"exact {H5} r T hr hR (le_of_lt hT0) hT1 hP",
    "intro hT1",
    "exact le_of_lt (lt_of_le_of_lt (And.left (And.right (And.right (And.right hT)))) hT1)",
    "intro hR",
    "apply le_trans (And.left (And.right (And.right (And.right hT))))",
    "apply le_of_lt",
    f"apply lt_of_lt_of_le {H20}",
    "apply le_of_not_gt", "intro hlt",
    f"exact absurd hP (not_le_of_gt ({L('key')} M a Q r T p hM hp hK (lt_trans {HM9} hR) (le_of_lt hT0) hlt))"]

# ---------------- top: kn-hod-tmin-mono-charge (file ext-tmin-mono-charge)
PI = {"pi": "Real.pi"}
X2 = "HSub.hSub (HSub.hSub (HPow.hPow M 2) (HPow.hPow a 2)) (HPow.hPow Q2 2)"
HRM0 = f"(le_trans (le_add_of_nonneg_right (Real.sqrt_nonneg ({X}))) (And.left hT))"
HR0 = f"(lt_of_lt_of_le hM {HRM0})"
HQ2 = "(le_trans (le_add_of_nonneg_left (sq_nonneg a)) hK2)"
HM3 = f"(lt_of_sub_pos (lt_of_lt_of_eq (add_pos hM hM) {refl('M + M', '3*M - M', ['M'])}))"
P20pi = pre("20*pi*M", PI)
WITpi = f"({L('witness')} M a Q Real.pi hM Real.pi_pos hK)"
EQ4 = L('eq4-iff')
S["tmin-mono-charge"] = ["intro M a Q Q2 hM ha hK hK2 hQQ",
    f"apply Exists.elim ({L('minimiser')} M a Q Real.pi hM Real.pi_pos hK)",
    "intro r0 h", "apply Exists.elim h", "intro T0 hT",
    f"apply Exists.elim ({L('ivt')} M a Q2 r0 Real.pi T0 (le_of_lt (And.left (And.right hT))) ({L('p0-neg')} M a Q2 r0 Real.pi hM Real.pi_pos {HQ2} {HRM0}) ({L('charge-gain')} M a Q Q2 r0 T0 Real.pi Real.pi_pos {HR0} hQQ (And.left (And.right (And.right hT)))))",
    "intro T1 hT1",
    f"apply Exists.elim ({L('ivt')} M a Q {P3} Real.pi {P20pi} (le_of_lt (mul_pos (mul_pos Nat.ofNat_pos Real.pi_pos) hM)) ({L('p0-neg')} M a Q {P3} Real.pi hM Real.pi_pos {HQ} (le_of_lt {HM3})) (And.right {WITpi}))",
    "intro Tw hTw",
    f"apply {L('sinf-compare')}",
    f"exact Exists.intro Tw (Exists.intro {P3} (And.intro (And.left {WITpi}) (And.intro (And.left hTw) (Iff.mpr ({EQ4} M a Q {P3} Tw Real.pi (ne_of_gt (lt_trans hM {HM3}))) (And.right (And.right hTw))))))",
    "intro t ht", "apply Exists.elim ht", "intro r hr",
    f"exact And.right (And.right (And.right hT)) r t (le_of_lt (And.left hr)) (And.left (And.right hr)) (le_of_eq (Eq.symm (Iff.mp ({EQ4} M a Q r t Real.pi (ne_of_gt (lt_of_lt_of_le hM (le_trans (le_add_of_nonneg_right (Real.sqrt_nonneg ({X}))) (le_of_lt (And.left hr)))))) (And.right (And.right hr)))))",
    "intro t ht", "apply Exists.elim ht", "intro r hr",
    "exact le_of_lt (And.left (And.right hr))",
    f"exact Exists.intro r0 (And.intro (lt_of_lt_of_le ({L('horizon-mono')} M a Q a Q2 (Iff.mpr sub_nonneg (Iff.mpr le_sub_iff_add_le' hK2)) (sub_lt_sub_left hQQ {pre('M^2 - a^2')})) (And.left hT)) (And.intro (And.left hT1) (Iff.mpr ({EQ4} M a Q2 r0 T1 Real.pi (ne_of_gt {HR0})) (And.right (And.right hT1)))))",
    "exact And.left (And.right hT1)"]

if __name__ == "__main__":
    for k, v in S.items():
        json.dump(v, open(os.path.join(HERE, "steps", k + ".json"), "w"), indent=1)
    print(list(S))
