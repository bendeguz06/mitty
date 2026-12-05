"""Generate restricted-language candidates for the kn-hod identity targets.

Technique: proof by reflection through Lean core's `Lean.Grind.CommRing.Expr.eq_of_toPoly_eq`.
The Lean expression of each side is transcribed into a `Lean.Grind.CommRing.Expr` term whose
`denote` is definitionally equal to it (x / r^2 is transcribed as x * atom, atom = (r^2)^-1).
One side relation is used: r^2 * (r^2)^-1 - 1 = 0 (from div_self) for the field identities,
or the hypothesis h for quad-diff.  Usage: .venv/bin/python gen.py <outdir>
"""
import json
import re
import sys
from fractions import Fraction
from pathlib import Path

E = "Lean.Grind.CommRing.Expr."
HERE = Path(__file__).resolve().parent
LEAN = HERE.parents[1] / "lean"


# ---------- parser for the target statements (Lean 4 precedence) ----------
def tokenize(s):
    toks = re.findall(r"Real\.pi|[A-Za-z_][A-Za-z0-9_]*|\d+|[-+*/^()]", s)
    assert "".join(toks) == s.replace(" ", ""), s
    return toks


class P:
    def __init__(self, s):
        self.t = tokenize(s)
        self.i = 0

    def peek(self):
        return self.t[self.i] if self.i < len(self.t) else None

    def eat(self, x=None):
        tok = self.t[self.i]
        assert x is None or tok == x, (tok, x)
        self.i += 1
        return tok

    def parse(self):
        e = self.add()
        assert self.peek() is None
        return e

    def add(self):  # prec 65, left
        e = self.mul()
        while self.peek() in ("+", "-"):
            op = self.eat()
            e = ("add" if op == "+" else "sub", e, self.mul())
        return e

    def mul(self):  # prec 70, left
        e = self.neg()
        while self.peek() in ("*", "/"):
            op = self.eat()
            e = ("mul" if op == "*" else "div", e, self.neg())
        return e

    def neg(self):  # prefix - : prec 75 (max-ish), argument at 75
        if self.peek() == "-":
            self.eat()
            return ("neg", self.neg())
        return self.pow()

    def pow(self):  # ^ prec 75, right assoc
        b = self.atom()
        if self.peek() == "^":
            self.eat()
            k = self.eat()
            assert k.isdecimal()
            return ("pow", b, int(k))
        return b

    def atom(self):
        tok = self.eat()
        if tok == "(":
            e = self.add()
            self.eat(")")
            return e
        if tok.isdecimal():
            return ("num", int(tok))
        return ("var", tok)


# ---------- polynomials over Q, keys = sorted tuples of (var, exp) ----------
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


INV = "INV"


def topoly(e):
    tag = e[0]
    if tag == "num":
        return {(): Fraction(e[1])} if e[1] else {}
    if tag == "var":
        return {((e[1], 1),): Fraction(1)}
    if tag == "neg":
        return padd({}, topoly(e[1]), -1)
    if tag in ("add", "sub"):
        return padd(topoly(e[1]), topoly(e[2]), 1 if tag == "add" else -1)
    if tag == "mul":
        return pmul(topoly(e[1]), topoly(e[2]))
    if tag == "div":
        assert e[2] == ("pow", ("var", "r"), 2), e
        return pmul(topoly(e[1]), {((INV, 1),): Fraction(1)})
    if tag == "pow":
        r = {(): Fraction(1)}
        for _ in range(e[2]):
            r = pmul(r, topoly(e[1]))
        return r
    raise ValueError(e)


# ---------- rendering ----------
def render(e, idx):
    tag = e[0]
    if tag == "num":
        return f"({E}num {e[1]})"
    if tag == "var":
        return f"({E}var {idx[e[1]]})"
    if tag == "neg":
        return f"({E}neg {render(e[1], idx)})"
    if tag in ("add", "sub", "mul"):
        return f"({E}{tag} {render(e[1], idx)} {render(e[2], idx)})"
    if tag == "div":
        return f"({E}mul {render(e[1], idx)} ({E}var {idx[INV]}))"
    if tag == "pow":
        return f"({E}pow {render(e[1], idx)} {e[2]})"
    raise ValueError(e)


def poly_to_ast(p):
    terms = []
    for k, v in sorted(p.items()):
        assert v.denominator == 1
        c = abs(v.numerator)
        m = None
        for x, ex in k:
            f = ("var", x) if ex == 1 else ("pow", ("var", x), ex)
            m = f if m is None else ("mul", m, f)
        if m is None:
            m = ("num", c)
        elif c != 1:
            m = ("mul", ("num", c), m)
        terms.append((v < 0, m))
    if not terms:
        return ("num", 0)
    neg, acc = terms[0]
    acc = ("neg", acc) if neg else acc
    for neg, m in terms[1:]:
        acc = ("sub" if neg else "add", acc, m)
    return acc


def rarray(names, lo=0, hi=None):
    hi = len(names) if hi is None else hi
    if hi - lo == 1:
        return f"(Lean.RArray.leaf {names[lo]})"
    mid = (lo + hi) // 2
    return f"(Lean.RArray.branch {mid} {rarray(names, lo, mid)} {rarray(names, mid, hi)})"


def split_eq(stmt):
    # strip binders / hypotheses: last "→ " then split at top-level " = "
    body = stmt.split("→")[-1].strip()
    depth = 0
    for j, ch in enumerate(body):
        depth += ch == "("
        depth -= ch == ")"
        if ch == "=" and depth == 0:
            return body[:j].strip(), body[j + 1:].strip()
    raise ValueError(stmt)


def build(name):
    tgt = json.loads((LEAN / f"{name}.target.json").read_text())
    stmt = tgt["statement"]
    L, R = (P(s).parse() for s in split_eq(stmt))
    if name == "quad-diff":
        atoms = ["A", "B", "C", "c", "T"]
        intro = "intro A B C c T h"
        rel = P("A * T ^ 2 - B * T + C").parse()
        q = None  # D = rel exactly
        rel_proof = "h"
    else:
        atoms = ["M", "a", "Q", "r", "Real.pi", INV]
        intro = "intro M a Q r hr"
        rel = ("sub", ("mul", ("pow", ("var", "r"), 2), ("var", INV)), ("num", 1))
        rel_proof = "(sub_eq_zero_of_eq (div_self (pow_ne_zero 2 hr)))"
    idx = {x: j for j, x in enumerate(atoms)}
    names = [("(Inv.inv (HPow.hPow r 2))" if x == INV else x) for x in atoms]
    ctx = rarray(names)
    D = padd(topoly(L), topoly(R), -1)
    if name == "quad-diff":
        assert padd(D, topoly(rel), -1) == {}
        M = ("add", R, rel)
    else:
        d0 = {k: v for k, v in D.items() if all(x != INV for x, _ in k)}
        qp = padd({}, d0, -1)
        assert padd(D, pmul(qp, topoly(rel)), -1) == {}, "not of the form q*rel"
        qa = poly_to_ast(qp)
        assert topoly(qa) == qp
        M = ("add", R, ("mul", qa, rel))
    den = lambda e: f"(Lean.Grind.CommRing.Expr.denote {ctx} {render(e, idx)})"
    if name == "quad-diff":
        step3 = f"apply Eq.trans (congrArg (HAdd.hAdd {den(R)}) (Eq.symm h))"
    else:
        step3 = (f"apply Eq.trans (congrArg (HAdd.hAdd {den(R)}) "
                 f"(Eq.symm (mul_eq_zero_of_right {den(M[2][1])} {rel_proof})))")
    steps = [
        intro,
        "apply Eq.symm",
        f"apply Eq.trans (Eq.symm (add_zero {den(R)}))",
        step3,
        f"apply Eq.trans (Eq.refl {den(M)})",
        "apply Eq.symm",
        f"apply Eq.trans (Eq.refl {den(L)})",
        "apply Lean.Grind.CommRing.Expr.eq_of_toPoly_eq",
        "rfl",
    ]
    return tgt, steps


def main(out):
    out = Path(out)
    for name, fp in [("quad-diff", None), ("w-identity", None), ("v-identity", None),
                     ("value-identity", None)]:
        ctxj = json.loads((out / f"{name}.context.json").read_text())
        tgt, steps = build(name)
        cand = {"fingerprint": ctxj["fingerprint"], "offer": ctxj["offer"], "premises": [],
                "steps": steps}
        (out / f"{name}.candidate.json").write_text(json.dumps(cand, indent=1) + "\n")
        print(name, "steps", len(steps), "max step len", max(map(len, steps)))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE)
