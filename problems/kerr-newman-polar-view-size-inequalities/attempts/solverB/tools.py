"""solverB tooling: parse Lean arithmetic, render Lean.Grind.CommRing.Expr reflection terms,
render plain Real terms (HAdd.hAdd ...), build identity proofs in the restricted step language.
Adapted from problems/kerr-newman-hod-orbital-period-bound/attempts/solverA1/gen.py."""
import re
from fractions import Fraction

E = "Lean.Grind.CommRing.Expr."


def tokenize(s):
    toks = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|\d+|[-+*/^()]", s)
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

    def add(self):
        e = self.mul()
        while self.peek() in ("+", "-"):
            op = self.eat()
            e = ("add" if op == "+" else "sub", e, self.mul())
        return e

    def mul(self):
        e = self.neg()
        while self.peek() in ("*", "/"):
            op = self.eat()
            e = ("mul" if op == "*" else "div", e, self.neg())
        return e

    def neg(self):
        if self.peek() == "-":
            self.eat()
            return ("neg", self.neg())
        return self.pow()

    def pow(self):
        b = self.atom()
        if self.peek() == "^":
            self.eat()
            k = self.eat()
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


def parse(s):
    return P(s).parse()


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
    if tag == "pow":
        r = {(): Fraction(1)}
        for _ in range(e[2]):
            r = pmul(r, topoly(e[1]))
        return r
    raise ValueError(e)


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
    if tag == "pow":
        return f"({E}pow {render(e[1], idx)} {e[2]})"
    raise ValueError(e)


RNAME = {"add": "HAdd.hAdd", "sub": "HSub.hSub", "mul": "HMul.hMul"}


def real(e, vm=None):
    """Render as a plain Lean term in the restricted token language."""
    vm = vm or {}
    tag = e[0]
    if tag == "num":
        return f"(Nat.cast {e[1]})" if e[1] >= 2 else str(e[1])
    if tag == "var":
        return vm.get(e[1], e[1])
    if tag == "neg":
        return f"(Neg.neg {real(e[1], vm)})"
    if tag in RNAME:
        return f"({RNAME[tag]} {real(e[1], vm)} {real(e[2], vm)})"
    if tag == "pow":
        return f"(HPow.hPow {real(e[1], vm)} {e[2]})"
    raise ValueError(e)


def rarray(names, lo=0, hi=None):
    hi = len(names) if hi is None else hi
    if hi - lo == 1:
        return f"(Lean.RArray.leaf {names[lo]})"
    mid = (lo + hi) // 2
    return f"(Lean.RArray.branch {mid} {rarray(names, lo, mid)} {rarray(names, mid, hi)})"


def split_eq(stmt):
    body = stmt.split("→")[-1].strip()
    if body.startswith("∀"):
        body = body.split(",", 1)[1].strip()
    depth = 0
    for j, ch in enumerate(body):
        depth += ch == "("
        depth -= ch == ")"
        if ch == "=" and depth == 0:
            return body[:j].strip(), body[j + 1:].strip()
    raise ValueError(stmt)


PIECE_LIMIT = 900


class Pieces:
    def __init__(self, idx, prefix):
        self.idx, self.prefix, self.items = idx, prefix, []

    def template(self, e):
        txt = render(e, self.idx)
        if len(txt) <= PIECE_LIMIT and e[0] not in ("var", "num"):
            name = f"{self.prefix}{len(self.items)}"
            self.items.append((name, txt))
            return name, "h" + name
        if len(txt) <= PIECE_LIMIT:
            return txt, f"(Eq.refl {txt})"
        tag = e[0]
        if tag == "neg":
            t, p = self.template(e[1])
            return f"({E}neg {t})", f"(congrArg {E}neg {p})"
        if tag == "pow":
            t, p = self.template(e[1])
            return f"({E}pow {t} {e[2]})", f"(congrFun (congrArg {E}pow {p}) {e[2]})"
        t1, p1 = self.template(e[1])
        t2, p2 = self.template(e[2])
        return f"({E}{tag} {t1} {t2})", f"(congr (congrArg {E}{tag} {p1}) {p2})"


def identity_steps(L, R, atoms, prefix=""):
    """Steps closing the current goal `L = R` (Real, literal) by reflection."""
    assert padd(topoly(L), topoly(R), -1) == {}, "not an identity"
    idx = {x: j for j, x in enumerate(atoms)}
    ctx = rarray(atoms)
    pl, pr = Pieces(idx, prefix + "x"), Pieces(idx, prefix + "y")
    _, HL = pl.template(L)
    _, HR = pr.template(R)
    steps = []
    for nm, txt in pl.items + pr.items:
        steps.append(f"apply Exists.elim (Exists.intro {txt} (Eq.refl {txt}))")
        steps.append(f"intro {nm} h{nm}")
    D = f"(Lean.Grind.CommRing.Expr.denote {ctx})"
    steps += [
        f"apply Eq.trans (congrArg {D} {HL})",
        f"apply Eq.trans (congrArg {D} (Eq.symm {HL}))",
        "apply Eq.symm",
        f"apply Eq.trans (congrArg {D} {HR})",
        f"apply Eq.trans (congrArg {D} (Eq.symm {HR}))",
        "apply Lean.Grind.CommRing.Expr.eq_of_toPoly_eq",
        "rfl",
    ]
    return steps


def small_identity_term(L, R, atoms):
    """A term of type `denote L = Y` with Y the literal real form of R (needs short exprs)."""
    assert padd(topoly(L), topoly(R), -1) == {}, "not an identity"
    idx = {x: j for j, x in enumerate(atoms)}
    ctx = rarray(atoms)
    return (f"(Eq.trans (Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {ctx} {render(L, idx)} "
            f"{render(R, idx)} (Eq.refl true)) (Eq.refl {real(R)}))")
