"""Generate restricted-language step lists for PART B2 targets (kn-hod spin monotonicity).
Premise placeholders {KEY} -> Mitty_<fp>.result.  Usage: gen.py [names...] (writes <name>.steps.json)."""
import json, sys, os
from reflect import parse, expr, ctx, refl
HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = os.path.join(HERE, "..", "..", "lean")
P = "Lean.Grind.CommRing."
LIMIT = 2000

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
         "apply Eq.trans", "apply Eq.symm", "apply add_zero",
         "apply Eq.trans", "apply congrArg",
         f"exact Eq.symm (mul_eq_zero_of_left (sub_eq_zero_of_eq ({HALF[6:]})) (HPow.hPow x 2))",
         *identity(f"{G} + ({KK} - 2 * h) * x ^ 2", F, PV, C),
         "apply HasDerivAt.congr_deriv",
         # G = ((((((A - B) - C) + D) - E) + F2) + K0)
         "apply HasDerivAt.fun_add", "apply HasDerivAt.fun_add", "apply HasDerivAt.fun_sub", "apply HasDerivAt.fun_add",
         "apply HasDerivAt.fun_sub", "apply HasDerivAt.fun_sub",
         "apply HasDerivAt.fun_pow", "apply HasDerivAt.fun_add", "apply HasDerivAt.fun_pow", ID, "exact hasDerivAt_const r0 " + HH,
         "apply HasDerivAt.fun_pow", ID,
         "apply HasDerivAt.fun_pow", "apply HasDerivAt.fun_add", "apply HasDerivAt.fun_pow", ID, C0("2 * p ^ 2"),
         "apply HasDerivAt.fun_pow", ID,
         "apply HasDerivAt.fun_pow", "apply HasDerivAt.fun_add", ID, "exact hasDerivAt_const r0 " + pre(f"M * {YY} ^ 2", {'Y': YT}),
         "apply HasDerivAt.fun_pow", ID,
         "exact hasDerivAt_const r0 " + pre(CC, {'h': HH, 'Y': YT})]
    return s + (final or ["rfl"])

ALL = {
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
