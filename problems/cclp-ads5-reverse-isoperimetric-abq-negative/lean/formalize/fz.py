"""Generator library for restricted-step Lean candidates (formalize pass).
Infix strings (parsed by reflect.parse, extended with '/') are printed as prefix Lean terms;
names in `subs` are atoms (replaced by their prefix Lean text). Reflection proofs use
Lean.Grind.CommRing.Expr.eq_of_toPoly_eq / denote_toPoly (as in attempts/solverA)."""
import json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.abspath(os.path.join(HERE, ".."))
sys.path.insert(0, ROOT)
from mitty import research, kernel  # noqa
import reflect as R

FP = {}
for f in os.listdir(LEAN):
    if f.endswith(".target.json"):
        FP[f[:-12]] = research.proposed(json.load(open(os.path.join(LEAN, f))))
G = "Lean.Grind.CommRing."
P = G + "Expr."


def tok(s):
    return re.findall(r"\d+|[A-Za-z_][A-Za-z0-9_'.]*|[-+*/^()]", s)


def parse(s):
    t = tok(s); pos = [0]
    def peek(): return t[pos[0]] if pos[0] < len(t) else None
    def eat(): pos[0] += 1; return t[pos[0] - 1]
    def addsub():
        e = muls()
        while peek() in ('+', '-'):
            op = eat(); e = (op, e, muls())
        return e
    def muls():
        e = unary()
        while peek() in ('*', '/'):
            op = eat(); e = (op, e, unary())
        return e
    def unary():
        if peek() == '-':
            eat(); return ('neg', unary())
        return power()
    def power():
        b = atom()
        if peek() == '^':
            eat(); k = eat(); return ('^', b, int(k))
        return b
    def atom():
        x = eat()
        if x == '(':
            e = addsub(); assert eat() == ')'; return e
        if x.isdigit(): return ('num', int(x))
        return ('var', x)
    e = addsub(); assert pos[0] == len(t), (pos, t, s[:200]); return e


def L(key):
    return f"Mitty_{FP[key]}.result"


def pre_t(e, subs):
    k = e[0]
    if k == 'num': return str(e[1])
    if k == 'var':
        return subs[e[1]] if e[1] in subs else e[1]
    if k == 'neg': return f"(Neg.neg {pre_t(e[1], subs)})"
    if k == '^': return f"(Monoid.npow {e[2]} {pre_t(e[1], subs)})"
    n = {'+': 'Add.add', '-': 'Sub.sub', '*': 'Mul.mul', '/': 'Div.div'}[k]
    return f"({n} {pre_t(e[1], subs)} {pre_t(e[2], subs)})"


def pre(s, subs=None):
    return pre_t(parse(s), subs or {})


def rexpr(e, vars):
    k = e[0]
    if k == 'num': return f"({P}num {e[1]})"
    if k == 'var': return f"({P}var {vars.index(e[1])})"
    if k == 'neg': return f"({P}neg {rexpr(e[1], vars)})"
    if k == '^': return f"({P}pow {rexpr(e[1], vars)} {e[2]})"
    name = {'+': 'add', '-': 'sub', '*': 'mul'}[k]
    return f"({P}{name} {rexpr(e[1], vars)} {rexpr(e[2], vars)})"


def ctx(vars, subs):
    leaves = [subs.get(v, v) for v in vars]
    def go(lo, hi):
        if hi - lo == 1: return f"(Lean.RArray.leaf {leaves[lo]})"
        mid = (lo + hi) // 2
        return f"(Lean.RArray.branch {mid} {go(lo, mid)} {go(mid, hi)})"
    return go(0, len(vars))


def varsof(*ss):
    out = []
    for s in ss:
        for x in tok(s):
            if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_'.]*", x) and x not in out:
                out.append(x)
    return out


def refl_term(lhs, rhs, subs=None, vars=None):
    subs = subs or {}
    vars = vars or varsof(lhs, rhs)
    return (f"{P}eq_of_toPoly_eq {ctx(vars, subs)} {rexpr(parse(lhs), vars)} {rexpr(parse(rhs), vars)} rfl")


def reify(node, C, V, out, limit=2000):
    s = f"exact Eq.symm ({P}denote_toPoly {C} {rexpr(node, V)})"
    if len(s) <= limit:
        out.append(s); return
    k = node[0]
    if k in ("+", "*"):
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out, limit)
        reify(node[2], C, V, out, limit)
        out += ["apply Eq.symm", f"apply {G}Poly.denote_" + ("combine" if k == "+" else "mul")]
        return
    if k == "-":
        out += ["apply Eq.trans", "apply sub_eq_add_neg"]
        reify(("+", node[1], ("neg", node[2])), C, V, out, limit)
        return
    if k == "neg":
        out += ["apply Eq.trans", "apply neg_eq_neg_one_mul"]
        reify(("*", ("neg", ("num", 1)), node[1]), C, V, out, limit)
        return
    raise ValueError(f"cannot split node {k} of length {len(s)}")


def ident(lhs, rhs, subs=None, vars=None):
    """Steps proving goal `LHS = RHS` (both sides already explicit in the goal)."""
    subs = subs or {}
    vars = vars or varsof(lhs, rhs)
    one = "exact " + refl_term(lhs, rhs, subs, vars)
    if len(one) <= 2048:
        return [one]
    C = ctx(vars, subs)
    out = ["apply Eq.trans"]
    reify(parse(lhs), C, vars, out)
    out += ["apply Eq.symm", "apply Eq.trans"]
    reify(parse(rhs), C, vars, out)
    return out + ["rfl"]


def check_identity(lhs, rhs, subs_infix=None):
    import sympy as sp
    def f(s):
        e = s
        for _ in range(4):
            for k, v in (subs_infix or {}).items():
                e = re.sub(rf"\b{k}\b", f"({v})", e)
        names = set(varsof(e))
        return sp.sympify(e.replace('^', '**'), locals={n: sp.Symbol(n) for n in names})
    d = sp.expand(f(lhs) - f(rhs))
    assert d == 0, ("IDENTITY FAILS", lhs[:80], rhs[:80])


def save(name, steps):
    for st in steps:
        assert len(st) <= 2048 and st.isascii() and '\n' not in st, (name, len(st), st[:300])
    assert len(steps) <= 100, (name, len(steps))
    kernel.proof_body(steps)
    os.makedirs(os.path.join(HERE, "steps"), exist_ok=True)
    json.dump(steps, open(os.path.join(HERE, "steps", name + ".json"), "w"), indent=1)
    print(name, "steps", len(steps), "maxlen", max(len(s) for s in steps))


def harness(names):
    """Local check (NOT evidence): premises stubbed with sorry."""
    src = ["import Mathlib.Analysis.SpecialFunctions.Pow.Real", "set_option autoImplicit false", ""]
    fp2 = {v: k for k, v in FP.items()}
    done = set()
    for i, name in enumerate(names):
        steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
        for p in sorted(set(re.findall(r"Mitty_([0-9a-f]{64})", "\n".join(steps)))):
            if p in done: continue
            done.add(p)
            t = json.load(open(os.path.join(LEAN, fp2[p] + ".target.json")))
            src += [f"theorem Mitty_{p}.result : {t['statement']} := sorry", ""]
        tgt = json.load(open(os.path.join(LEAN, name + ".target.json")))
        src += [f"theorem main{i} : {tgt['statement']} := " + kernel.proof_body(steps), f"#print axioms main{i}", ""]
    path = os.path.join(HERE, "scratch", "Scratch_" + "_".join(n.replace('-', '_') for n in names) + ".lean")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write("\n".join(src) + "\n")
    t0 = time.time()
    r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"),
                       capture_output=True, text=True,
                       env=dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"]))
    print(names, "harness %.0fs" % (time.time() - t0))
    out = (r.stdout + r.stderr)
    out = re.sub(r"«([^»]*)»", r"\1", out)
    print(out[:6000])
    return out


if __name__ == "__main__":
    harness(sys.argv[1:])


NUMNN = {0: "(le_refl 0)", 1: "zero_le_one", 2: "zero_le_two", 3: "zero_le_three"}
NUMPOS = {1: "one_pos", 2: "two_pos", 3: "three_pos", 4: "four_pos"}


def nonneg_t(e, H, HP, subs):
    k = e[0]
    if k == 'num':
        return NUMNN.get(e[1], f"(Nat.ofNat_nonneg {e[1]})")
    if k == 'var':
        if e[1] in H: return H[e[1]]
        if e[1] in HP: return f"(LT.lt.le {HP[e[1]]})"
        raise ValueError("no nonneg proof for " + e[1])
    if k == '^':
        if e[2] == 2: return f"(sq_nonneg {pre_t(e[1], subs)})"
        try:
            return f"(pow_nonneg {nonneg_t(e[1], H, HP, subs)} {e[2]})"
        except ValueError:
            if e[2] % 2: raise
            return f"(Even.pow_nonneg (even_two_mul {e[2] // 2}) {pre_t(e[1], subs)})"
    if k == '+': return f"(add_nonneg {nonneg_t(e[1], H, HP, subs)} {nonneg_t(e[2], H, HP, subs)})"
    if k == '*':
        if e[1] == e[2]: return f"(mul_self_nonneg {pre_t(e[1], subs)})"
        return f"(mul_nonneg {nonneg_t(e[1], H, HP, subs)} {nonneg_t(e[2], H, HP, subs)})"
    if k == '/': return f"(div_nonneg {nonneg_t(e[1], H, HP, subs)} {nonneg_t(e[2], H, HP, subs)})"
    raise ValueError("cannot prove nonneg of node " + k)


def pos_t(e, H, HP, subs):
    k = e[0]
    if k == "num": return NUMPOS.get(e[1], "Nat.ofNat_pos")
    if k == 'var':
        if e[1] in HP: return HP[e[1]]
        raise ValueError("no pos proof for " + e[1])
    if k == '^': return f"(pow_pos {pos_t(e[1], H, HP, subs)} {e[2]})"
    if k == '+':
        try:
            return f"(add_pos_of_pos_of_nonneg {pos_t(e[1], H, HP, subs)} {nonneg_t(e[2], H, HP, subs)})"
        except (ValueError, KeyError):
            return f"(add_pos_of_nonneg_of_pos {nonneg_t(e[1], H, HP, subs)} {pos_t(e[2], H, HP, subs)})"
    if k == '*': return f"(mul_pos {pos_t(e[1], H, HP, subs)} {pos_t(e[2], H, HP, subs)})"
    if k == '/': return f"(div_pos {pos_t(e[1], H, HP, subs)} {pos_t(e[2], H, HP, subs)})"
    raise ValueError("cannot prove pos of node " + k)


def nonneg(s, H=None, HP=None, subs=None):
    return nonneg_t(parse(s), H or {}, HP or {}, subs or {})


def pos(s, H=None, HP=None, subs=None):
    return pos_t(parse(s), H or {}, HP or {}, subs or {})


def expand(s, subs_infix):
    """Textually substitute atom names by their infix definitions (whole words)."""
    for _ in range(4):
        for k, v in subs_infix.items():
            s = re.sub(rf"(?<![A-Za-z0-9_.']){k}(?![A-Za-z0-9_'])", f"({v})", s)
    return s


def sqatom(s, names):
    """Rewrite `x ^ 2` (x in names) to an atom `x_sq` whose leaf is `Monoid.npow 2 x` (same term)."""
    for x in names:
        s = re.sub(rf"(?<![A-Za-z0-9_.']){x} \^ 2(?![0-9])", f"{x}_sq", s)
    return s, {f"{x}_sq": f"(Monoid.npow 2 {x})" for x in names}


def ident_sq(lhs, rhs, names, subs=None):
    l, extra = sqatom(lhs, names)
    extra = {k: f"(Monoid.npow 2 {(subs or {}).get(k[:-3], k[:-3])})" for k in extra}
    r, _ = sqatom(rhs, names)
    for x in names:
        assert not re.search(rf"(?<![A-Za-z0-9_.']){x}(?![A-Za-z0-9_'])", l + " " + r), ("odd use of", x)
    sub = dict(subs or {}); sub.update(extra)
    return ident(l, r, sub)
