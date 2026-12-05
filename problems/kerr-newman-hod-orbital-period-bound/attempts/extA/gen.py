"""Generator for the extension PART A candidates (restricted proof language, mitty/kernel.py proof_body).

Techniques: reflection through Lean.Grind.CommRing (Expr.denote_toPoly, split at + * ^ so every step stays
under the 2048-char limit), Eq.trans_ge + Eq.trans (Eq.refl F) to pin an explicit intermediate F,
Iff.mp (imp_iff_right PROOF) + intro as a `have`, Or.elim case splits.
Premises are written {KEY}; render() substitutes Mitty_<fp>.result.
Usage: gen.py            (writes <name>.steps.json for all targets in this directory)
"""
import json
import os
import re
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
LEAN = os.path.join(HERE, "..", "..", "lean")
FP = {
    "SCALE": "7fbce7493033f6034590ebf147bfb167ae9d95f0541242293bf3e0a3c63f8d72",
    "IFF": "4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e",
    "CHARGE": "c72b461890cc1e0145e435f8c5a8c52e4ccc57ba646ede22507a49edbc02e044",
    "RETRO": "c6c6872d96687d07b9e4a09f30f6e9d01c00900628cbd2fedbcdaea2f8dd8c75",
    "CERT": "eeedd3fa5b02c3cdf5c7f575fea67ce6f43a03c4e1768916e5d2ea10f920265c",
    "PEKEY": "1b5e2477e6e54979a3b64b9eeb7a96a30272eda8ad4787789c66eef845d4d4b0",
    "KEY": "d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122",
    "PEEND": "0b5b21590f7eeb95df439f6383b6703a5507b822fd9a3f6e97348bd0b3c2693c",
    "ENDEQ": "35c432fd44cd1cdfb9b9f44e982aa28060c5892775d003e36945fd7841a94bcb",
    "SHARP": "0fba50c08dbbabf2b8979a25dade43b0f18f35c1c7d2fa29a738f6a42c44a4a7",
}
FILES = {"eq4-scale": "SCALE", "eq4-iff": "IFF", "charge-reduction": "CHARGE", "retro-shift": "RETRO",
         "pe-cert": "CERT", "pe-key": "PEKEY", "key": "KEY", "pe-endpoint": "PEEND", "endpoint-eq": "ENDEQ",
         "sharp-period": "SHARP", "sharp-period-strict": None, "sharp-period-attained": None}
LIMIT = 1900
G = "Lean.Grind.CommRing."


# ---------------- parser (Lean 4 precedences for + - * / ^ and prefix -) ----------------
def tokenize(s):
    toks = re.findall(r"Real\.pi|[A-Za-z_][A-Za-z0-9_]*|\d+|[-+*/^()]", s)
    assert "".join(toks) == s.replace(" ", ""), s
    return toks


def parse(s):
    t = tokenize(s)
    pos = [0]

    def peek():
        return t[pos[0]] if pos[0] < len(t) else None

    def eat(x=None):
        tok = t[pos[0]]
        assert x is None or tok == x, (tok, x, s)
        pos[0] += 1
        return tok

    def add():
        e = mul()
        while peek() in ("+", "-"):
            op = eat()
            e = ("+" if op == "+" else "-", e, mul())
        return e

    def mul():
        e = neg()
        while peek() in ("*", "/"):
            op = eat()
            e = (op, e, neg())
        return e

    def neg():
        if peek() == "-":
            eat()
            return ("neg", neg())
        return pw()

    def pw():
        b = atom()
        if peek() == "^":
            eat()
            k = eat()
            return ("^", b, int(k))
        return b

    def atom():
        x = eat()
        if x == "(":
            e = add()
            eat(")")
            return e
        if x.isdecimal():
            return ("num", int(x))
        return ("var", x)

    e = add()
    assert pos[0] == len(t), s
    return e


# ---------------- polynomials ----------------
INV = "INV"


def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
        if r[k] == 0:
            del r[k]
    return r


def pmul(p, q):
    r = {}
    for k1, v1 in p.items():
        for k2, v2 in q.items():
            d = dict(k1)
            for x, e in k2:
                d[x] = d.get(x, 0) + e
            k = tuple(sorted(d.items()))
            r[k] = r.get(k, 0) + v1 * v2
            if r[k] == 0:
                del r[k]
    return r


def poly(e):
    k = e[0]
    if k == "num":
        return {(): Fraction(e[1])} if e[1] else {}
    if k == "var":
        return {((e[1], 1),): Fraction(1)}
    if k == "neg":
        return padd({}, poly(e[1]), -1)
    if k in ("+", "-"):
        return padd(poly(e[1]), poly(e[2]), 1 if k == "+" else -1)
    if k == "*":
        return pmul(poly(e[1]), poly(e[2]))
    if k == "/":
        assert e[2] == ("^", ("var", "r"), 2), e
        return pmul(poly(e[1]), {((INV, 1),): Fraction(1)})
    if k == "^":
        r = {(): Fraction(1)}
        for _ in range(e[2]):
            r = pmul(r, poly(e[1]))
        return r
    raise ValueError(e)


def same(a, b):
    return padd(poly(a), poly(b), -1) == {}


# ---------------- renderers ----------------
def rexpr(e, V):
    k = e[0]
    if k == "num":
        return f"({G}Expr.num {e[1]})"
    if k == "var":
        return f"({G}Expr.var {V.index(e[1])})"
    if k == "neg":
        return f"({G}Expr.neg {rexpr(e[1], V)})"
    if k == "^":
        return f"({G}Expr.pow {rexpr(e[1], V)} {e[2]})"
    if k == "/":
        return f"({G}Expr.mul {rexpr(e[1], V)} ({G}Expr.var {V.index(INV)}))"
    name = {"+": "add", "-": "sub", "*": "mul"}[k]
    return f"({G}Expr.{name} {rexpr(e[1], V)} {rexpr(e[2], V)})"


def lean_term(e):
    """Prefix Lean term (names, parens, decimals only)."""
    k = e[0]
    if k == "num":
        return str(e[1])
    if k == "var":
        return e[1]
    if k == "neg":
        return f"(Neg.neg {lean_term(e[1])})"
    if k == "^":
        return f"(Monoid.npow {e[2]} {lean_term(e[1])})"
    name = {"+": "HAdd.hAdd", "-": "HSub.hSub", "*": "HMul.hMul", "/": "HDiv.hDiv"}[k]
    return f"({name} {lean_term(e[1])} {lean_term(e[2])})"


def ctx(names):
    def go(lo, hi):
        if hi - lo == 1:
            return f"(Lean.RArray.leaf {names[lo]})"
        mid = (lo + hi) // 2
        return f"(Lean.RArray.branch {mid} {go(lo, mid)} {go(mid, hi)})"
    return go(0, len(names))


def ctx_names(V):
    return ["(Inv.inv (HPow.hPow r 2))" if v == INV else v for v in V]


def reify(node, C, V, out):
    s = f"exact Eq.symm ({G}Expr.denote_toPoly {C} {rexpr(node, V)})"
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
    if k == "^":
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out)
        out += ["rfl", "apply Eq.symm", f"apply {G}Poly.denote_pow"]
        return
    if k == "-":  # a - b  ==  a + (-1) * b  is not syntactic; rewrite via sub_eq_add_neg
        out += ["apply Eq.trans", "apply sub_eq_add_neg"]
        reify(("+", node[1], ("neg", node[2])), C, V, out)
        return
    if k == "neg":  # -a = (-1) * a
        out += ["apply Eq.trans", "apply neg_eq_neg_one_mul"]
        reify(("*", ("neg", ("num", 1)), node[1]), C, V, out)
        return
    raise ValueError(f"cannot split node {k} of length {len(s)}")


def identity(lhs, rhs, V):
    """Steps proving goal lhs = rhs (ASTs) by split reflection. Requires poly(lhs) == poly(rhs)."""
    assert same(lhs, rhs), "not an identity"
    C = ctx(ctx_names(V))
    out = ["apply Eq.trans"]
    reify(lhs, C, V, out)
    out += ["apply Eq.symm", "apply Eq.trans"]
    reify(rhs, C, V, out)
    return out + ["apply congrArg", "rfl"]


def stmt(name):
    return json.load(open(os.path.join(LEAN, f"ext-{name}.target.json")))["statement"]


def top_split(s, sep):
    depth = 0
    for j in range(len(s)):
        ch = s[j]
        depth += ch == "("
        depth -= ch == ")"
        if depth == 0 and s.startswith(sep, j):
            return s[:j].strip(), s[j + len(sep):].strip()
    raise ValueError((sep, s))


def concl(name):
    st = stmt(name)
    st = st.split(": ℝ,", 1)[1] if st.startswith("∀") else st
    return st.split("→")[-1].strip()


NUMPOS = "Nat.ofNat_pos"
NUMNN = "(le_of_lt Nat.ofNat_pos)"


# ---------------- targets ----------------
def eq4_scale():
    L, R = (parse(x) for x in top_split(concl("eq4-scale"), " = "))
    V = ["M", "a", "Q", "r", "T", "p", INV]
    D = padd(poly(L), poly(R), -1)
    d0 = {k: v for k, v in D.items() if all(x != INV for x, _ in k)}
    rel = ("-", ("/", ("^", ("var", "r"), 2), ("^", ("var", "r"), 2)), ("num", 1))
    assert padd(D, pmul(d0, poly(rel)), 1) == {}
    qa = poly_ast(d0)
    assert poly(qa) == d0
    steps = ["intro M a Q r T p hr",
             f"apply Eq.trans (Eq.symm (Iff.mpr add_eq_left (mul_eq_zero_of_right {lean_term(qa)} "
             "(sub_eq_zero_of_eq (div_self (pow_ne_zero 2 hr))))))"]
    steps += identity(("+", L, ("*", qa, rel)), R, V)
    return steps


def poly_ast(p):
    terms = []
    for k, v in sorted(p.items()):
        assert v.denominator == 1
        c = abs(v.numerator)
        m = None
        for x, ex in k:
            f = ("var", x) if ex == 1 else ("^", ("var", x), ex)
            m = f if m is None else ("*", m, f)
        if m is None:
            m = ("num", c)
        elif c != 1:
            m = ("*", ("num", c), m)
        terms.append((v < 0, m))
    if not terms:
        return ("num", 0)
    neg, acc = terms[0]
    acc = ("neg", acc) if neg else acc
    for neg, m in terms[1:]:
        acc = ("-" if neg else "+", acc, m)
    return acc


def eq4_iff():
    S = "{SCALE} M a Q r T p hr"
    return ["intro M a Q r T p hr", "constructor",
            "intro h",
            f"exact Iff.mp neg_eq_zero (Or.resolve_right (Iff.mp div_eq_zero_iff (Eq.trans (Eq.symm ({S})) h)) "
            "(pow_ne_zero 2 hr))",
            "intro h",
            f"exact Eq.trans ({S}) (Iff.mpr div_eq_zero_iff (Or.inl (Iff.mpr neg_eq_zero h)))"]


def nonneg_via(E, F, V, proof_steps):
    """Goal 0 <= E. Steps: pin F, prove E = F by reflection, then proof_steps for 0 <= F."""
    return (["apply Eq.trans_ge", f"apply Eq.trans (Eq.refl {lean_term(F)})", "apply Eq.symm"]
            + identity(E, F, V) + proof_steps)


def charge_reduction():
    lhs, rhs = top_split(concl("charge-reduction"), " ≤ ")
    E = ("-", parse(rhs), parse(lhs))
    F = parse("(M ^ 2 - (a ^ 2 + Q ^ 2)) * (T - 2 * p * a) ^ 2")
    V = ["M", "a", "Q", "r", "T", "p"]
    return (["intro M a Q r T p h", "apply Iff.mp sub_nonneg"]
            + nonneg_via(E, F, V, ["exact mul_nonneg (Iff.mpr sub_nonneg h) (sq_nonneg (HSub.hSub T "
                                   "(HMul.hMul (HMul.hMul 2 p) a)))"]))


def retro_shift():
    lhs, rhs = top_split(concl("retro-shift"), " ≤ ")
    E = ("-", parse(rhs), parse(lhs))
    F = parse("8 * p * T * (2 * M * r - Q ^ 2) * (-a)")
    V = ["M", "a", "Q", "r", "T", "p"]
    return (["intro M a Q r T p ha hT hp hA", "apply Iff.mp sub_nonneg"]
            + nonneg_via(E, F, V, [f"exact mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg {NUMNN} hp) hT) hA) "
                                   "(Iff.mpr neg_nonneg ha)"]))


def pe_cert():
    L, R = (parse(x) for x in top_split(concl("pe-cert"), " = "))
    return ["intro M a r T p"] + identity(L, R, ["M", "a", "r", "T", "p"])


def pe_endpoint():
    L, R = (parse(x) for x in top_split(concl("pe-endpoint"), " = "))
    return ["intro M a r p"] + identity(L, R, ["M", "a", "r", "p"])


def pe_key():
    # hyps: hM hp ha haM hr hT hTY.  Facts as terms:
    hu = "(Iff.mpr sub_pos hr)"                     # 0 < r - M
    hun = f"(le_of_lt {hu})"
    hMa = "(Iff.mpr sub_nonneg haM)"                # 0 <= M - a
    hr0 = "(lt_trans hM hr)"                       # 0 < r
    hY = f"(mul_pos (mul_pos {NUMPOS} hp) (add_pos {hr0} hM))"   # 0 < 2*p*(r+M)
    hYT = "(Iff.mpr sub_pos hTY)"                  # 0 < Y - T
    h4Ma = ("(Iff.mpr sub_nonneg (le_trans haM (le_mul_of_one_le_left (le_of_lt hM) Nat.one_le_ofNat)))")
    hMn = "(le_of_lt hM)"
    hrMa = f"(Iff.mpr sub_pos (lt_of_le_of_lt haM (lt_add_of_pos_left M {hr0})))"  # 0 < r + M - a
    # W1 = ((2u^2 + (2u)(M-a)) + (2M)u) + (M-a)^2 ;  T1 = ((4p^2) Y^2) ((M-a)^2 W1)
    W1 = (f"(add_nonneg (add_nonneg (add_nonneg (mul_nonneg {NUMNN} (pow_nonneg {hun} 2)) "
          f"(mul_nonneg (mul_nonneg {NUMNN} {hun}) {hMa})) (mul_nonneg (mul_nonneg {NUMNN} {hMn}) {hun})) "
          f"(pow_nonneg {hMa} 2))")
    T1 = (f"(mul_nonneg (mul_nonneg (mul_nonneg {NUMNN} (pow_nonneg (le_of_lt hp) 2)) "
          f"(pow_nonneg (le_of_lt {hY}) 2)) (mul_nonneg (pow_nonneg {hMa} 2) {W1}))")
    # D0 = (((u^4 + (4M)u^3) + (4M^2 + a(4M-a))u^2) + ((2a)((M-a)^2+4M^2))u) + ((4a)M)((M-a)^2 + aM)
    D0 = (f"(add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg "
          f"(add_pos_of_pos_of_nonneg (pow_pos {hu} 4) (mul_nonneg (mul_nonneg {NUMNN} {hMn}) (pow_nonneg {hun} 3))) "
          f"(mul_nonneg (add_nonneg (mul_nonneg {NUMNN} (pow_nonneg {hMn} 2)) (mul_nonneg ha {h4Ma})) "
          f"(pow_nonneg {hun} 2))) "
          f"(mul_nonneg (mul_nonneg (mul_nonneg {NUMNN} ha) (add_nonneg (pow_nonneg {hMa} 2) "
          f"(mul_nonneg {NUMNN} (pow_nonneg {hMn} 2)))) {hun})) "
          f"(mul_nonneg (mul_nonneg (mul_nonneg {NUMNN} ha) {hMn}) (add_nonneg (pow_nonneg {hMa} 2) "
          f"(mul_nonneg ha {hMn}))))")
    T2 = f"(mul_pos (mul_pos (mul_pos {NUMPOS} (pow_pos hp 2)) (pow_pos {hYT} 2)) {D0})"
    # W2 = ((2u)(u+a))(r+M-a) + (2a)(M-a)^2 ; T3 = ((((2p)Y)T)(Y-T)) W2
    W2 = (f"(add_nonneg (mul_nonneg (mul_nonneg (mul_nonneg {NUMNN} {hun}) (add_nonneg {hun} ha)) "
          f"(le_of_lt {hrMa})) (mul_nonneg (mul_nonneg {NUMNN} ha) (pow_nonneg {hMa} 2)))")
    T3 = (f"(mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg {NUMNN} (le_of_lt hp)) "
          f"(le_of_lt {hY})) hT) (le_of_lt {hYT})) {W2})")
    return ["intro M a r T p hM hp ha haM hr hT hTY",
            "apply Iff.mp neg_pos",
            "apply pos_of_mul_pos_right",
            "apply Eq.trans_gt",
            "apply Eq.symm",
            "apply {CERT} M a r T p",
            "apply add_pos_of_pos_of_nonneg",
            f"exact add_pos_of_nonneg_of_pos {T1} {T2}",
            f"exact {T3}",
            f"exact pow_nonneg (le_of_lt {hY}) 2"]


def key():
    hQ = "(le_trans (le_add_of_nonneg_left (sq_nonneg a)) hK)"          # Q^2 <= M^2
    hab = "(abs_le_of_sq_le_sq' (le_trans (le_add_of_nonneg_right (sq_nonneg Q)) hK) (le_of_lt hM))"
    hA = (f"(Iff.mpr sub_nonneg (le_trans {hQ} (Eq.trans_le (pow_two M) (mul_le_mul "
          "(le_mul_of_one_le_left (le_of_lt hM) one_le_two) (le_of_lt hr) (le_of_lt hM) "
          "(mul_nonneg zero_le_two (le_of_lt hM))))))")
    hK2 = "(Eq.trans_le (congrFun (congrArg HAdd.hAdd (neg_sq a)) (HPow.hPow Q 2)) hK)"
    return ["intro M a Q r T p hM hp hK hr hT hTY",
            "apply Or.elim (le_total 0 a)",
            "intro ha",
            "exact lt_of_le_of_lt ({CHARGE} M a Q r T p hK) "
            f"({{PEKEY}} M a r T p hM hp ha (And.right {hab}) hr hT hTY)",
            "intro ha",
            f"apply lt_of_le_of_lt ({{RETRO}} M a Q r T p ha hT (le_of_lt hp) {hA})",
            f"exact lt_of_le_of_lt ({{CHARGE}} M (Neg.neg a) Q r T p {hK2}) "
            f"({{PEKEY}} M (Neg.neg a) r T p hM hp (Iff.mpr neg_nonneg ha) (Iff.mpr neg_le (And.left {hab})) "
            "hr hT hTY)"]


def have(prop_term):
    """`have h : P` via Or.elim (Classical.em P); the proof of P is owed later (goal `not P -> G`)."""
    return [f"apply Or.elim (Classical.em {prop_term})"]


def owe(proof_steps):
    return ["intro hn", "apply False.elim", "apply hn"] + proof_steps


def endpoint_eq():
    # Pp_Q(Y) = -(X + Z),  X = (M-a)^2 * (4 p^2 W1),  Z = (M^2 - a^2 - Q^2) * (Y - 2pa)^2
    st = stmt("endpoint-eq").split(": ℝ,", 1)[1]
    E = parse(top_split(st.split("→")[-2].strip(), " = ")[0])
    W1 = "(2 * (r - M) ^ 2 + 2 * (r - M) * (M - a) + 2 * M * (r - M) + (M - a) ^ 2)"
    X = parse(f"(M - a) ^ 2 * (4 * p ^ 2 * {W1})")
    Dd = parse("M ^ 2 - a ^ 2 - Q ^ 2")
    Z = ("*", Dd, parse("((2 * p * (r + M)) - 2 * p * a) ^ 2"))
    F = ("neg", ("+", X, Z))
    V = ["M", "a", "Q", "r", "p"]
    hu = "(Iff.mpr sub_pos hr)"
    hun = f"(le_of_lt {hu})"
    hab = "(abs_le_of_sq_le_sq' (le_trans (le_add_of_nonneg_right (sq_nonneg Q)) hK) (le_of_lt hM))"
    haM = f"(And.right {hab})"
    hMa = f"(Iff.mpr sub_nonneg {haM})"
    hr0 = "(lt_trans hM hr)"
    hW1 = (f"(add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg "
           f"(mul_pos {NUMPOS} (pow_pos {hu} 2)) (mul_nonneg (mul_nonneg {NUMNN} {hun}) {hMa})) "
           f"(mul_nonneg (mul_nonneg {NUMNN} (le_of_lt hM)) {hun})) (pow_nonneg {hMa} 2))")
    hB = f"(mul_pos (mul_pos {NUMPOS} (pow_pos hp 2)) {hW1})"            # 0 < 4 p^2 W1
    hX = f"(mul_nonneg (pow_nonneg {hMa} 2) (le_of_lt {hB}))"
    hD = "(Iff.mpr sub_nonneg (Iff.mpr le_sub_iff_add_le' hK))"           # 0 <= M^2 - a^2 - Q^2
    hYa = (f"(Iff.mpr sub_pos (mul_lt_mul_of_pos_left (lt_of_le_of_lt {haM} (lt_add_of_pos_left M {hr0})) "
           f"(mul_pos {NUMPOS} hp)))")                                    # 0 < Y - 2 p a
    hZ = f"(mul_nonneg {hD} (pow_nonneg (le_of_lt {hYa}) 2))"
    split = f"(Iff.mp (add_eq_zero_iff_of_nonneg {hX} {hZ}) hS)"
    R = ("-", ("*", parse("M + a"), parse("M - a")), Dd)
    Q2 = parse("Q ^ 2")
    steps = ["intro M a Q r p hM hp hK hr h"]
    steps += have(f"(Eq {lean_term(('+', X, Z))} 0)") + ["intro hS"]
    steps += have("(Eq (HSub.hSub M a) 0)") + ["intro hMa0"]
    steps += have(f"(Eq {lean_term(Dd)} 0)") + ["intro hD0"]
    steps += ["constructor",
              "exact Eq.symm (Iff.mp sub_eq_zero hMa0)",
              "apply Iff.mp (pow_eq_zero_iff two_ne_zero)",
              "apply Eq.symm",
              "apply Eq.trans (Eq.symm (Eq.trans (congr (congrArg HSub.hSub (mul_eq_zero_of_right "
              "(HAdd.hAdd M a) hMa0)) hD0) (sub_zero 0)))",
              "apply Eq.symm"] + identity(Q2, R, V)
    # owed, innermost first: hD0, hMa0, hS
    steps += owe([f"exact Or.resolve_right (Iff.mp mul_eq_zero (And.right {split})) "
                  f"(ne_of_gt (pow_pos {hYa} 2))"])
    steps += owe([f"exact Iff.mp (pow_eq_zero_iff two_ne_zero) (Or.resolve_right (Iff.mp mul_eq_zero "
                  f"(And.left {split})) (ne_of_gt {hB}))"])
    steps += owe(["apply Iff.mp neg_eq_zero", "apply Eq.symm", "apply Eq.trans (Eq.symm h)"]
                 + identity(E, F, V))
    return steps


def sharp_period():
    return ["intro M a Q hM hK r hr T hT h4", "apply Iff.mp not_lt", "intro hlt",
            "exact ne_of_lt ({KEY} M a Q r T Real.pi hM Real.pi_pos hK hr (le_of_lt hT) hlt) "
            "(Iff.mp ({IFF} M a Q r T Real.pi (ne_of_gt (lt_trans hM hr))) h4)"]


def sharp_period_strict():
    return ["intro M a Q hM hK r hr T hT h4",
            "apply Or.elim (lt_or_eq_of_le ({SHARP} M a Q hM hK r hr T hT h4))",
            "intro h", "exact Or.inl h",
            "intro h", "apply Or.inr",
            "exact {ENDEQ} M a Q r Real.pi hM Real.pi_pos hK hr (Eq.rec (Iff.mp ({IFF} M a Q r T Real.pi "
            "(ne_of_gt (lt_trans hM hr))) h4) (Eq.symm h))"]


def sharp_period_attained():
    # Pp_Q(Y) = (a - M) * A + Q * B  (p = Real.pi, Y = 2 pi (r+M))
    Y = "(2 * Real.pi * (r + M))"
    Pp = parse(f"r ^ 2 * ({Y} ^ 2 - 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * ({Y} - 2 * Real.pi * a) ^ 2")
    W1 = "(2 * (r - M) ^ 2 + 2 * (r - M) * (M - a) + 2 * M * (r - M) + (M - a) ^ 2)"
    A = parse(f"-(4 * Real.pi ^ 2 * (a - M) * {W1}) + (M + a) * ({Y} - 2 * Real.pi * a) ^ 2")
    B = parse(f"Q * ({Y} - 2 * Real.pi * a) ^ 2")
    Rr = ("+", ("*", parse("a - M"), A), ("*", ("var", "Q"), B))
    V = ["M", "a", "Q", "r", "Real.pi"]
    return (["intro M a Q r hM hr ha hQ",
             "apply Eq.trans ({SCALE} M a Q r (HMul.hMul (HMul.hMul 2 Real.pi) (HAdd.hAdd r M)) Real.pi "
             "(ne_of_gt (lt_trans hM hr)))",
             "apply Iff.mpr div_eq_zero_iff", "apply Or.inl", "apply Iff.mpr neg_eq_zero",
             "apply Eq.symm",
             "apply Eq.trans (Eq.symm (Eq.trans (congr (congrArg HAdd.hAdd (mul_eq_zero_of_left "
             f"(sub_eq_zero_of_eq ha) {lean_term(A)})) (mul_eq_zero_of_left hQ {lean_term(B)})) (add_zero 0)))",
             "apply Eq.symm"] + identity(Pp, Rr, V))


def render(steps, names):
    out = []
    for s in steps:
        for k, v in names.items():
            s = s.replace("{" + k + "}", v)
        out.append(s)
    return out


def real_names():
    return {k: f"Mitty_{v}.result" for k, v in FP.items()}


ALL = {"eq4-scale": eq4_scale, "eq4-iff": eq4_iff, "charge-reduction": charge_reduction,
       "retro-shift": retro_shift, "pe-cert": pe_cert, "pe-endpoint": pe_endpoint, "pe-key": pe_key,
       "key": key, "endpoint-eq": endpoint_eq,
       "sharp-period": sharp_period, "sharp-period-strict": sharp_period_strict,
       "sharp-period-attained": sharp_period_attained}

if __name__ == "__main__":
    which = sys.argv[1:] or list(ALL)
    for k in which:
        s = render(ALL[k](), real_names())
        json.dump(s, open(os.path.join(HERE, f"{k}.steps.json"), "w"), indent=1)
        print(k, len(s), max(map(len, s)), file=sys.stderr)
