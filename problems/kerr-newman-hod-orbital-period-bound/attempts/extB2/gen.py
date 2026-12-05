"""Generate restricted-language step lists for PART B2 targets (kn-hod spin monotonicity).
Premise placeholders {KEY} -> Mitty_<fp>.result.  Usage: gen.py [names...] (writes <name>.steps.json)."""
import json, sys, os
from reflect import parse, expr, ctx, refl
HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = os.path.join(HERE, "..", "..", "lean")
P = "Lean.Grind.CommRing."
LIMIT = 2048

def tgt(name): return json.load(open(os.path.join(LEAN, f"ext-{name}.target.json")))
def stmt(name): return tgt(name)['statement']

def reify(node, C, V, out):
    s = f"exact Eq.symm ({P}Expr.denote_toPoly {C} {expr(node, V)})"
    if len(s) <= LIMIT:
        out.append(s); return
    k = node[0]
    if k in ('+', '*'):
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out); reify(node[2], C, V, out)
        out += ["apply Eq.symm", f"apply {P}Poly.denote_" + ('combine' if k == '+' else 'mul')]
        return
    if k == '^':
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out)
        out += ["rfl", "apply Eq.symm", f"apply {P}Poly.denote_pow"]
        return
    if k == '-':
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out); reify(node[2], C, V, out)
        out += ["apply Eq.trans", "apply sub_eq_add_neg",
                "apply Eq.trans", "apply congrArg",
                "apply Eq.trans", "apply Eq.symm", "apply neg_one_mul",
                "apply congr", "apply congrArg", "exact Eq.trans (congrArg Neg.neg (Eq.symm Int.cast_one)) (Eq.symm (Int.cast_neg 1))", "rfl",
                "apply Eq.trans", "apply congrArg", "apply Eq.symm", f"apply {P}Poly.denote_mulConst",
                "apply Eq.symm", f"apply {P}Poly.denote_combine"]
        return
    raise ValueError(f"cannot split node {k} of length {len(s)}")

def identity(lhs, rhs, V, C=None):
    C = C or ctx(V)
    s = f"exact Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {C} {expr(parse(lhs), V)} {expr(parse(rhs), V)} rfl"
    if len(s) <= LIMIT: return [s]
    out = ["apply Eq.trans"]
    reify(parse(lhs), C, V, out)
    out += ["apply Eq.symm", "apply Eq.trans"]
    reify(parse(rhs), C, V, out)
    return out + ["apply congrArg", "rfl"]

def split_eq(s):
    body = s.split(',', 1)[1].strip()
    l, r = body.split(' = ')
    return l, r

def binders(s):
    return s[1:].split(':', 1)[0].split()

def ident_target(name):
    s = stmt(name); V = binders(s)
    l, r = split_eq(s)
    return ["intro " + " ".join(V)] + identity(l, r, V)

NUM = "exact le_of_lt Nat.ofNat_pos"
def eqv2(l1, l2, r, V, C=None):
    """steps proving ?b = r, assigning ?b := denote C [l1] + denote C [l2]."""
    C = C or ctx(V)
    out = ["apply Eq.symm", "apply Eq.trans"]
    reify(parse(r), C, V, out)
    out += ["apply Eq.symm", "apply Eq.trans",
            f"apply congr (congrArg HAdd.hAdd (Eq.symm ({P}Expr.denote_toPoly {C} {expr(parse(l1), V)})))",
            f"exact Eq.symm ({P}Expr.denote_toPoly {C} {expr(parse(l2), V)})",
            "apply Eq.trans", "apply Eq.symm", f"apply {P}Poly.denote_combine", "apply congrArg", "rfl"]
    assert all(len(x) <= 2048 for x in out), [len(x) for x in out]
    return out
def pre(e, sub=None):
    """prefix (named-application) rendering of an infix expression string or tree; sub: var -> term"""
    sub = sub or {}
    if isinstance(e, str): e = parse(e)
    k = e[0]
    if k == 'num': return str(e[1])
    if k == 'var': return sub.get(e[1], e[1])
    if k == 'neg': return f"(Neg.neg {pre(e[1], sub)})"
    if k == "^": return f"(Monoid.npow {e[2]} {pre(e[1], sub)})"
    n = {'+': 'Add.add', '-': 'Sub.sub', '*': 'Mul.mul'}[k]
    return f"({n} {pre(e[1], sub)} {pre(e[2], sub)})"
def eqv(l, r, V, C=None):
    """steps proving  ?b = r  where ?b is an unassigned metavariable, assigned to (denote C [l])."""
    C = C or ctx(V)
    s = f"exact Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {C} {expr(parse(l), V)} {expr(parse(r), V)} rfl"
    if len(s) <= LIMIT: return [s]
    out = ["apply Eq.symm", "apply Eq.trans"]
    reify(parse(r), C, V, out)
    out += ["apply Eq.symm", "apply Eq.trans", f"exact Eq.symm ({P}Expr.denote_toPoly {C} {expr(parse(l), V)})",
            "apply congrArg", "rfl"]
    assert all(len(x) <= 2048 for x in out)
    return out

def amgm():
    V = ['M', 'Q', 'r', 'p', 'Y', 's', 'g']
    CA = ctx(['M', 'Q', 'r', 'p', 'Y', pre('M * r - Q ^ 2'), pre('2 * M * r - Q ^ 2')])
    X = "s * (g * Y) ^ 2 - s * (4 * p * M * r ^ 2) ^ 2"
    R = "g ^ 2 * (s * Y ^ 2 - 4 * p ^ 2 * r ^ 4) + (2 * p * r ^ 2) ^ 2 * (g ^ 2 - 4 * M ^ 2 * s)"
    s, g = "(M * r - Q ^ 2)", "(2 * M * r - Q ^ 2)"
    V5 = V[:5]
    hr0 = "(le_of_lt (lt_of_lt_of_le hM hr))"
    return ["intro M Q r p Y hM hp hr hs hY h",
            "apply le_of_sq_le_sq",
            "apply Iff.mp (mul_le_mul_iff_of_pos_left hs)",
            "apply Iff.mp sub_nonneg",
            "apply Eq.trans_ge", *eqv(R, X, V, CA),
            "apply add_nonneg",
            "apply mul_nonneg", "apply sq_nonneg", "exact Eq.ge (sub_eq_zero_of_eq h)",
            "apply mul_nonneg", "apply sq_nonneg",
            "apply Eq.trans_ge", *eqv(f"(M * r - {s}) ^ 2 + 2 ^ 2 * M * {s} * (r - M)", f"{g} ^ 2 - 4 * M ^ 2 * {s}", V5),
            "apply add_nonneg", "apply sq_nonneg",
            "apply mul_nonneg", "apply mul_nonneg", "apply mul_nonneg", "apply sq_nonneg", "exact le_of_lt hM", "exact le_of_lt hs",
            "exact Iff.mpr sub_nonneg hr",
            "apply mul_nonneg", "apply Eq.trans_ge", *eqv(f"{s} + M * r", g, V5),
            "apply add_nonneg", "exact le_of_lt hs", f"exact mul_nonneg (le_of_lt hM) {hr0}", "exact hY"]

ID = "apply hasDerivAt_id'"
def C0(c): return f"exact hasDerivAt_const r0 {pre(c)}"
KK = "T ^ 2 - 4 * p ^ 2 * a ^ 2"
HH = f"(Div.div {pre(KK)} 2)"
# G(x) = (x^2 + h)^2 - x^4 - (x^4 + 2p^2)^2 + x^8 - (x + M Y^2)^2 + x^2 + C0
YY = "Y"
YT = pre("T - 2 * p * a")
CC = f"Q ^ 2 * {YY} ^ 2 - h ^ 2 + 4 * p ^ 4 + M ^ 2 * {YY} ^ 4"
G = f"(x ^ 2 + h) ^ 2 - x ^ 4 - (x ^ 4 + 2 * p ^ 2) ^ 2 + x ^ 8 - (x + M * {YY} ^ 2) ^ 2 + x ^ 2 + ({CC})"
F = "x ^ 2 * (T ^ 2 - 4 * p ^ 2 * (x ^ 2 + a ^ 2)) - (2 * M * x - Q ^ 2) * Y ^ 2"
PV = ['x', 'M', 'a', 'Q', 'p', 'T', 'h', 'Y']
HALF = f"exact Eq.symm (Eq.trans (two_mul {HH}) (add_halves {pre(KK)}))"
def pp_hasderiv(final=None):
    C = ctx(['x', 'M', 'a', 'Q', 'p', 'T', HH, YT])
    s = ["intro M a Q p T r0", "apply Eq.mpr", "apply congrFun", "apply congrFun", "apply congrArg",
         "apply funext", "intro x", "apply Eq.symm", "apply Eq.trans",
         "exact Eq.refl " + pre(G, {'h': HH, 'Y': YT}),
         f"apply Eq.trans (Eq.symm (Iff.mpr add_eq_left (mul_eq_zero_of_left (sub_eq_zero_of_eq ({HALF[6:]})) (HPow.hPow x 2))))",
         *identity(f"{G} + ({KK} - 2 * h) * x ^ 2", F, PV, C),
         "apply HasDerivAt.congr_deriv",
         # G = ((((((A - B) - C) + D) - E) + F2) + K0)
         "apply HasDerivAt.add_const", "apply HasDerivAt.fun_add", "apply HasDerivAt.fun_sub", "apply HasDerivAt.fun_add",
         "apply HasDerivAt.fun_sub", "apply HasDerivAt.fun_sub",
         "apply HasDerivAt.fun_pow", "apply HasDerivAt.add_const", "exact hasDerivAt_pow 2 r0",
         "exact hasDerivAt_pow 4 r0",
         "apply HasDerivAt.fun_pow", "apply HasDerivAt.add_const", "exact hasDerivAt_pow 4 r0",
         "exact hasDerivAt_pow 8 r0",
         "apply HasDerivAt.fun_pow", "apply HasDerivAt.add_const", ID,
         "exact hasDerivAt_pow 2 r0"]
    CR = ctx(['r0', 'M', 'a', 'Q', 'p', 'T', HH, YT])
    DB = ("N2 * (x ^ 2 + h) ^ 1 * (N2 * x ^ 1) - N4 * x ^ 3 - N2 * (x ^ 4 + 2 * p ^ 2) ^ 1 * (N4 * x ^ 3)"
          " + N8 * x ^ 7 - N2 * (x + M * Y ^ 2) ^ 1 * 1 + N2 * x ^ 1")
    DT = "2 * x * T ^ 2 - 16 * p ^ 2 * x ^ 3 - 8 * p ^ 2 * a ^ 2 * x - 2 * M * Y ^ 2"
    fin = ["apply Eq.symm",
           f"apply Eq.trans (Eq.symm (Iff.mpr add_eq_left (mul_eq_zero_of_left (sub_eq_zero_of_eq (Eq.trans (two_mul {HH}) (add_halves {pre(KK)}))) (HAdd.hAdd r0 r0))))",
           *identity(f"{DT} + (2 * h - ({KK})) * (x + x)", DB, PV, CR)]
    return s + fin

def fermat():
    return ["intro M a Q p T r0 rl hl hmax",
            "exact IsLocalMax.hasDerivAt_eq_zero (IsMaxOn.isLocalMax (Iff.mpr isMaxOn_iff hmax) (Ioi_mem_nhds hl)) ({pp-hasderiv} M a Q p T r0)"]

PP = "r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + {A} ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * {A}) ^ 2"
SV = ['M', 'a', 'a2', 'Q', 'r', 'T', 'p']
HA2M = "(le_of_sq_le_sq (le_trans (le_add_of_nonneg_right (sq_nonneg Q)) hK2) (le_of_lt hM))"
HR0 = "(le_of_lt (lt_trans hM hr))"
HS = "(Iff.mpr sub_pos (lt_of_le_of_lt (le_trans (le_add_of_nonneg_left (sq_nonneg a2)) hK2) (lt_of_eq_of_lt (pow_two M) (mul_lt_mul_of_pos_left hr hM))))"
HY = f"(Iff.mpr sub_nonneg (le_trans (mul_le_mul_of_nonneg_left (le_trans (le_trans (le_of_lt haa) {HA2M}) (le_add_of_nonneg_left {HR0})) (le_of_lt (mul_pos two_pos hp))) hT))"
def spin_gain_interior():
    SD = "4 * p * (a2 - a) * ((2 * M * r - Q ^ 2) * (T - 2 * p * a) - 2 * p * a * r ^ 2) - 4 * p ^ 2 * (r ^ 2 + (2 * M * r - Q ^ 2)) * (a2 - a) ^ 2"
    B1 = "(2 * M * r - Q ^ 2) * (T - 2 * p * a) - 2 * p * a * r ^ 2 - p * (r ^ 2 + (2 * M * r - Q ^ 2)) * (a2 - a)"
    R = "(g * Y - 4 * p * M * r ^ 2) + p * ((M - a2) * (r ^ 2 + g) + (M - a) * (2 * r ^ 2 - g)) + p * r ^ 2 * (M + a)"
    B1g = "g * Y - 2 * p * a * r ^ 2 - p * (r ^ 2 + g) * (a2 - a)"
    SVg = SV + ['g', 'Y']
    Cg = ctx(SV + [pre("2 * M * r - Q ^ 2"), pre("T - 2 * p * a")])
    return ["intro M a a2 Q r T p hM hp ha haa hK2 hr hT hP hD",
            "apply lt_of_eq_of_lt (Eq.symm hP)", "apply Iff.mp sub_pos",
            "apply Eq.trans_gt (Eq.symm ({spin-diff} M a a2 Q r T p))",
            "apply Eq.trans_gt", *eqv(f"4 * p * (a2 - a) * ({B1})", SD, SV),
            "apply mul_pos", "exact mul_pos (mul_pos four_pos hp) (Iff.mpr sub_pos haa)",
            "apply Eq.trans_gt", *eqv(R, B1g, SVg, Cg),
            "apply add_pos_of_nonneg_of_pos", "apply add_nonneg",
            "apply Iff.mpr sub_nonneg", "apply {amgm}",
            "exact hM", "exact hp", "exact le_of_lt hr", f"exact {HS}", f"exact {HY}",
            "apply eq_of_sub_eq_zero", "apply Or.resolve_left", "apply Iff.mp mul_eq_zero",
            "apply Eq.trans (Eq.symm ({light-ring} M a Q r T p))",
            "exact Eq.trans (congr (congrArg HSub.hSub (Eq.trans (congrArg (HMul.hMul r) hD) (mul_zero r))) (Eq.trans (congrArg (HMul.hMul 2) hP) (mul_zero 2))) (sub_self 0)",
            "exact two_ne_zero",
            "apply mul_nonneg", "exact le_of_lt hp", "apply add_nonneg",
            f"apply mul_nonneg (Iff.mpr sub_nonneg {HA2M})",
            "apply Eq.trans_ge", *eqv("r ^ 2 + M * r + (M * r - Q ^ 2)", "r ^ 2 + (2 * M * r - Q ^ 2)", SV),
            f"exact add_nonneg (add_nonneg (sq_nonneg r) (mul_nonneg (le_of_lt hM) {HR0})) (le_of_lt {HS})",
            f"apply mul_nonneg (Iff.mpr sub_nonneg (le_trans (le_of_lt haa) {HA2M}))",
            "apply Eq.trans_ge", *eqv("2 * r * (r - M) + Q ^ 2", "2 * r ^ 2 - (2 * M * r - Q ^ 2)", SV),
            f"exact add_nonneg (mul_nonneg (mul_nonneg (le_of_lt two_pos) {HR0}) (Iff.mpr sub_nonneg (le_of_lt hr))) (sq_nonneg Q)",
            "exact mul_pos (mul_pos hp (pow_pos (lt_trans hM hr) 2)) (add_pos_of_pos_of_nonneg hM ha)"]

def spin_gain_horizon():
    SVg = SV + ['g', 'Y', 'd']
    Cg = ctx(SV + [pre("2 * M * r - Q ^ 2"), pre("T - 2 * p * a"), pre("a2 - a")])
    C = ctx(SV)
    SDg = "4 * p * d * (g * Y - 2 * p * a * r ^ 2) - 4 * p ^ 2 * (r ^ 2 + g) * d ^ 2"
    X4 = "4 * (2 * r ^ 4 - a * (a2 - a) * (2 * r ^ 2 + a ^ 2))"
    X4d = "4 * (2 * r ^ 4 - a * d * (2 * r ^ 2 + a ^ 2))"
    Rg1 = f"p ^ 2 * d * ({X4d}) + (a * Y - 2 * p * r ^ 2) * (4 * p * d * g)"
    Rg2 = "(g - r ^ 2 - a ^ 2) * (8 * p ^ 2 * d * r ^ 2 - 4 * p ^ 2 * a * d ^ 2)"
    c1 = "(r ^ 2) ^ 2 + (2 * r ^ 2) ^ 2 + (r ^ 2 + r ^ 2) * (r - M) * (r + M) + (r * (r - M) + M * (r - a)) * (r ^ 2 + M * a)"
    c2 = "(M - 2 * a) ^ 2 * (r ^ 2 + r ^ 2 + a ^ 2) + (a + a + a + a) * (M - a2) * (r ^ 2 + r ^ 2 + a ^ 2)"
    HR0 = "(le_trans (le_of_lt hM) hr)"
    HRP = "(lt_of_lt_of_le hM hr)"
    HA2 = "(le_of_sq_le_sq (le_trans (le_add_of_nonneg_right (sq_nonneg Q)) hK2) (le_of_lt hM))"
    HRA = f"(Iff.mpr sub_nonneg (le_trans (le_trans (le_of_lt haa) {HA2}) hr))"
    WT = "a * T - 2 * p * (r ^ 2 + a ^ 2)"
    s = ["intro M a a2 Q r T p hM hp ha haa hK2 hr hD hP",
         "apply lt_of_le_of_lt hP", "apply Iff.mp sub_pos",
         "apply Eq.trans_gt (Eq.symm ({spin-diff} M a a2 Q r T p))",
         "apply Function.swap pos_of_mul_pos_right ha",
         "apply Eq.trans_gt", *eqv2(Rg1, Rg2, f"a * ({SDg})", SVg, Cg),
         "apply add_pos_of_pos_of_nonneg", "apply add_pos_of_pos_of_nonneg",
         "apply mul_pos", "exact mul_pos (pow_pos hp 2) (Iff.mpr sub_pos haa)",
         "apply Eq.trans_gt", *eqv2(c1, c2, X4, SV),
         "apply add_pos_of_pos_of_nonneg", "apply add_pos_of_pos_of_nonneg", "apply add_pos_of_pos_of_nonneg",
         "apply add_pos_of_pos_of_nonneg",
         f"exact pow_pos (pow_pos {HRP} 2) 2", "apply sq_nonneg",
         f"exact mul_nonneg (mul_nonneg (add_nonneg (sq_nonneg r) (sq_nonneg r)) (Iff.mpr sub_nonneg hr)) (add_nonneg {HR0} (le_of_lt hM))",
         f"exact mul_nonneg (add_nonneg (mul_nonneg {HR0} (Iff.mpr sub_nonneg hr)) (mul_nonneg (le_of_lt hM) {HRA})) (add_nonneg (sq_nonneg r) (mul_nonneg (le_of_lt hM) ha))",
         "apply add_nonneg", "exact mul_nonneg (sq_nonneg (Sub.sub M (Mul.mul 2 a))) (add_nonneg (add_nonneg (sq_nonneg r) (sq_nonneg r)) (sq_nonneg a))",
         f"exact mul_nonneg (mul_nonneg (add_nonneg (add_nonneg (add_nonneg ha ha) ha) ha) (Iff.mpr sub_nonneg {HA2})) (add_nonneg (add_nonneg (sq_nonneg r) (sq_nonneg r)) (sq_nonneg a))",
         # B = (aY - 2pr^2) * ... = 0
         "apply le_of_eq", "apply Eq.symm", "apply mul_eq_zero_of_left",
         "apply Eq.trans", *identity("a * (T - 2 * p * a) - 2 * p * r ^ 2", WT, SV),
         "apply Iff.mp (pow_eq_zero_iff two_ne_zero)", "apply le_antisymm", "apply le_of_sub_nonneg",
         "apply le_of_le_of_eq hP", "apply Eq.trans ({horizon-square} M a Q r T p)",
         "apply congrFun", "apply congrArg", "apply mul_eq_zero_of_right", "exact hD", "apply sq_nonneg",
         # C = (g - r^2 - a^2) * ... = 0
         "apply le_of_eq", "apply Eq.symm", "apply mul_eq_zero_of_left",
         "apply Eq.trans", *identity("2 * M * r - Q ^ 2 - r ^ 2 - a ^ 2", "-(r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2)", SV),
         "apply Iff.mpr neg_eq_zero", "exact hD"]
    return s

ALL = {
 'spin-gain-horizon': spin_gain_horizon,
 'spin-gain-interior': spin_gain_interior,
 'fermat': fermat,
 'pp-hasderiv': pp_hasderiv,
 'amgm': amgm,
 'light-ring': lambda: ident_target('light-ring'),
 'spin-diff': lambda: ident_target('spin-diff'),
 'horizon-square': lambda: ident_target('horizon-square'),
}

FP = {}
def fps():
    if not FP:
        for f in os.listdir(LEAN):
            if f.startswith('ext-') and f.endswith('.target.json'):
                FP[f[4:-12]] = None
        import re
        plan = open(os.path.join(LEAN, 'EXT_PLAN.md')).read()
        for k, v in re.findall(r"\| ext-([a-z0-9-]+) \| [a-z0-9-]+ \| ([0-9a-f]{64}) \|", plan):
            FP[k] = v
    return FP

def render(steps):
    out = []
    for s in steps:
        for k, v in fps().items():
            s = s.replace('{' + k + '}', f"Mitty_{v}.result")
        out.append(s)
    return out

if __name__ == "__main__":
    for k in (sys.argv[1:] or ALL):
        s = render(ALL[k]())
        json.dump(s, open(os.path.join(HERE, f"{k}.steps.json"), "w"), indent=1)
        print(k, len(s), max(map(len, s)), file=sys.stderr)
