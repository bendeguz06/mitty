import re,sys
from fractions import Fraction
from collections import defaultdict
VARS=['m','r','Q','x','q','a','w','L','S','B']
class P:
    def __init__(s,d=None): s.d={k:v for k,v in (d or {}).items() if v!=0}
    @staticmethod
    def c(v): return P({(0,)*len(VARS):Fraction(v)})
    @staticmethod
    def v(n): e=[0]*len(VARS); e[VARS.index(n)]=1; return P({tuple(e):Fraction(1)})
    def _w(o): return o if isinstance(o,P) else P.c(o)
    def __add__(s,o):
        o=P._w(o); d=defaultdict(Fraction,s.d)
        for k,v in o.d.items(): d[k]+=v
        return P(d)
    __radd__=__add__
    def __neg__(s): return P({k:-v for k,v in s.d.items()})
    def __sub__(s,o): return s+(-P._w(o))
    def __rsub__(s,o): return P._w(o)-s
    def __mul__(s,o):
        o=P._w(o); d=defaultdict(Fraction)
        for k1,v1 in s.d.items():
            for k2,v2 in o.d.items(): d[tuple(a+b for a,b in zip(k1,k2))]+=v1*v2
        return P(d)
    __rmul__=__mul__
    def __pow__(s,n):
        r=P.c(1)
        for _ in range(n): r=r*s
        return r
def ev(src):
    src=src.replace('^','**')
    env={n:P.v(n) for n in VARS}
    return eval(src,{},env)
def check(lhs,rhs):
    d=ev(lhs)-ev(rhs); return not d.d, d.d
if __name__=='__main__':
    import json
    st=json.load(open(sys.argv[1]))['statement']
    body=st.split(',',1)[1]
    l,r=body.split(' = ')
    print(check(l,r)[0])
