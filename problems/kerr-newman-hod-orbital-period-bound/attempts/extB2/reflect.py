"""Tiny AST + printers: Lean infix (for checking against goal) and Lean.Grind.CommRing.Expr reflection."""
import re
P = "Lean.Grind.CommRing.Expr."
def tok(s):
    return re.findall(r"\d+|[A-Za-z_][A-Za-z0-9_']*|[-+*^()]", s)
def parse(s):
    t = tok(s); pos = [0]
    def peek(): return t[pos[0]] if pos[0] < len(t) else None
    def eat(): pos[0] += 1; return t[pos[0]-1]
    def addsub():
        e = muls()
        while peek() in ('+', '-'):
            op = eat(); e = (op, e, muls())
        return e
    def muls():
        e = unary()
        while peek() == '*':
            eat(); e = ('*', e, unary())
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
    e = addsub(); assert pos[0] == len(t), (pos, t); return e
def expr(e, vars):
    k = e[0]
    if k == 'num': return f"({P}num {e[1]})"
    if k == 'var' and e[1][0] == 'N' and e[1][1:].isdigit(): return f"({P}natCast {e[1][1:]})"
    if k == 'var': return f"({P}var {vars.index(e[1])})"
    if k == 'neg': return f"({P}neg {expr(e[1], vars)})"
    if k == '^': return f"({P}pow {expr(e[1], vars)} {e[2]})"
    name = {'+': 'add', '-': 'sub', '*': 'mul'}[k]
    return f"({P}{name} {expr(e[1], vars)} {expr(e[2], vars)})"
def ctx(vars):
    # balanced RArray
    def go(lo, hi):
        if hi - lo == 1: return f"(Lean.RArray.leaf {vars[lo]})"
        mid = (lo + hi) // 2
        return f"(Lean.RArray.branch {mid} {go(lo, mid)} {go(mid, hi)})"
    return go(0, len(vars))
def refl(lhs, rhs, vars):
    return f"Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {ctx(vars)} {expr(parse(lhs), vars)} {expr(parse(rhs), vars)} rfl"
if __name__ == "__main__":
    L = "t * (r ^ 2 + m * r + 2 * t) ^ 2 - 16 * m ^ 2 * ((r - m) ^ 2 * (4 * t - m * r))"
    R = "t * (r - m) ^ 4 + 6 * m * t * (r - m) * ((r - m) - m) ^ 2 + 6 * m ^ 3 * t * (r - m) + (r - m) ^ 2 * (2 * t - 4 * m ^ 2) ^ 2 + m ^ 2 * t * (r - m) ^ 2 + m * (r - m) * (4 * m * (r - m) - 3 * t) ^ 2 + 3 * m * (r - m) * t ^ 2 + 4 * m ^ 4 * t + 8 * m ^ 2 * t ^ 2 + 4 * t ^ 3"
    v = ['m', 'r', 't']
    print(len(expr(parse(L), v)), len(expr(parse(R), v)), len(refl(L, R, v)))
