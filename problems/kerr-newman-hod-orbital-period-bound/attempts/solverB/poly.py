"""Tiny exact multivariate polynomial arithmetic (stdlib only)."""
from fractions import Fraction
class P:
    def __init__(s, d=None): s.d = {k: v for k, v in (d or {}).items() if v != 0}
    @staticmethod
    def var(i, n):
        e = [0]*n; e[i] = 1; return P({tuple(e): Fraction(1)})
    @staticmethod
    def const(c, n): return P({(0,)*n: Fraction(c)})
    def _c(s, o):
        if isinstance(o, P): return o
        n = len(next(iter(s.d))) if s.d else 1
        return P.const(o, n)
    def __add__(s, o):
        o = s._c(o); d = dict(s.d)
        for k, v in o.d.items(): d[k] = d.get(k, 0) + v
        return P(d)
    __radd__ = __add__
    def __neg__(s): return P({k: -v for k, v in s.d.items()})
    def __sub__(s, o): return s + (-s._c(o))
    def __rsub__(s, o): return s._c(o) - s
    def __mul__(s, o):
        o = s._c(o); d = {}
        for k1, v1 in s.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a+b for a, b in zip(k1, k2)); d[k] = d.get(k, 0) + v1*v2
        return P(d)
    __rmul__ = __mul__
    def __pow__(s, n):
        r = s._c(1)
        for _ in range(n): r = r*s
        return r
    def iszero(s): return not s.d
    def show(s, names):
        out = []
        for k, v in sorted(s.d.items(), reverse=True):
            m = '*'.join(f'{n}^{e}' if e > 1 else n for n, e in zip(names, k) if e)
            out.append(f'{v}' + ('*'+m if m else ''))
        return ' + '.join(out) if out else '0'
