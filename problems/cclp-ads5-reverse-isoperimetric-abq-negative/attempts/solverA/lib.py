"""Helpers (adapted from kerr-newman-polar-view-size-inequalities/attempts/solverA/gen.py): reflection steps,
prefix printing, harness. Repo root = 4 levels up."""
import json, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import reflect as R
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
LEAN = os.path.join(HERE, "..", "..", "lean")
sys.path.insert(0, ROOT)
from mitty import research, kernel  # noqa
FP = {}
for f in os.listdir(LEAN):
    if f.endswith(".target.json"):
        FP[f[:-12]] = research.proposed(json.load(open(os.path.join(LEAN, f))))
G = "Lean.Grind.CommRing."
LIMIT = 1900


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
    subs = subs or {}
    C = ctxs(vars, subs)
    DA = f"(Lean.Grind.CommRing.Expr.denote {C} {R.expr(R.parse(lhs), vars)})"
    DB = f"(Lean.Grind.CommRing.Expr.denote {C} {R.expr(R.parse(rhs), vars)})"
    st = [f"apply Eq.trans (Eq.refl {DA})", "apply Eq.symm"]
    if nice:
        st.append(f"apply Eq.trans (Eq.refl {pre(rhs, subs)})")
    st += [f"apply Eq.trans (Eq.refl {DB})", "apply Eq.symm", "apply Lean.Grind.CommRing.Expr.eq_of_toPoly_eq", "rfl"]
    return st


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
    if k == "^" and node[2] % 2 == 0 and False:
        pass
    raise ValueError(f"cannot split node {k} of length {len(s)}")


def identity_steps(lhs, rhs, vars, subs=None):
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


def check_identity(lhs, rhs, vars):
    import sympy as sp
    syms = {v: sp.Symbol(v) for v in vars}
    f = lambda s: sp.sympify(s.replace('^', '**'), locals=syms)
    d = sp.expand(f(lhs) - f(rhs))
    assert d == 0, d


def save(name, steps):
    for st in steps:
        assert len(st) <= 2048 and st.isascii(), (name, len(st), st[:200])
    assert len(steps) <= 100, (name, len(steps))
    os.makedirs(os.path.join(HERE, "steps"), exist_ok=True)
    json.dump(steps, open(os.path.join(HERE, "steps", name + ".json"), "w"), indent=1)
    print(name, len(steps), max(len(s) for s in steps))


def harness(name, extra=""):
    """Local check (NOT evidence): premises stubbed with sorry."""
    steps = json.load(open(os.path.join(HERE, "steps", name + ".json")))
    tgt = json.load(open(os.path.join(LEAN, name + ".target.json")))
    src = ["import Mathlib.Analysis.SpecialFunctions.Pow.Real", "set_option autoImplicit false", ""]
    fp2 = {v: k for k, v in FP.items()}
    for p in sorted(set(re.findall(r"Mitty_([0-9a-f]{64})", "\n".join(steps)))):
        t = json.load(open(os.path.join(LEAN, fp2[p] + ".target.json")))
        src += [f"theorem Mitty_{p}.result : {t['statement']} := sorry", ""]
    src += [extra, f"theorem main : {tgt['statement']} := " + kernel.proof_body(steps), "#print axioms main"]
    path = os.path.join(HERE, "scratch", f"Scratch_{name.replace('-', '_')}.lean")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write("\n".join(src) + "\n")
    t0 = time.time()
    r = subprocess.run(["lake", "env", "lean", path], cwd=os.path.join(ROOT, "mitty", "environment"),
                       capture_output=True, text=True,
                       env=dict(os.environ, PATH=os.path.expanduser("~/.elan/bin") + ":" + os.environ["PATH"]))
    print(name, "harness %.0fs" % (time.time() - t0))
    print(r.stdout[-6000:], r.stderr[-2000:])
    return r.stdout


if __name__ == "__main__":
    harness(sys.argv[1])


def HAVE(T, proof, name):
    """Goal-directed 'have name : T' (proof steps first)."""
    return [f"apply Or.elim (Classical.em (Not {T}))", "intro hn_" + name, "apply False.elim", "apply hn_" + name] + \
        proof + ["intro hnn_" + name, f"apply Iff.mp (imp_iff_right (Iff.mp Classical.not_not hnn_{name}))", "intro " + name]


def NAME(term, name):
    return [f"apply Exists.elim (Exists.intro {term} (Eq.refl {term}))", f"intro {name} h{name}"]
