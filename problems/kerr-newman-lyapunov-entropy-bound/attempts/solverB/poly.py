from fractions import Fraction as F
class P:
    def __init__(s,d=None,n=2):
        s.n=n; s.d={k:F(v) for k,v in (d or {}).items() if v!=0}
    @staticmethod
    def c(v,n=2): return P({(0,)*n:F(v)},n)
    @staticmethod
    def var(i,n=2):
        e=[0]*n;e[i]=1;return P({tuple(e):1},n)
    def __add__(s,o):
        if not isinstance(o,P): o=P.c(o,s.n)
        d=dict(s.d)
        for k,v in o.d.items(): d[k]=d.get(k,0)+v
        return P(d,s.n)
    __radd__=__add__
    def __neg__(s): return P({k:-v for k,v in s.d.items()},s.n)
    def __sub__(s,o): return s+(-o if isinstance(o,P) else P.c(-o,s.n))
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,P): o=P.c(o,s.n)
        d={}
        for k1,v1 in s.d.items():
            for k2,v2 in o.d.items():
                k=tuple(a+b for a,b in zip(k1,k2)); d[k]=d.get(k,0)+v1*v2
        return P(d,s.n)
    __rmul__=__mul__
    def __pow__(s,e):
        r=P.c(1,s.n)
        for _ in range(e): r=r*s
        return r
    def ev(s,*x):
        t=F(0)
        for k,v in s.d.items():
            m=v
            for xi,ki in zip(x,k): m*=F(xi)**ki
            t+=m
        return t
    def evf(s,*x):
        t=0.0
        for k,v in s.d.items():
            m=float(v)
            for xi,ki in zip(x,k): m*=xi**ki
            t+=m
        return t
    def deg(s): return max((sum(k) for k in s.d),default=-1)
    def __repr__(s):
        return " + ".join(f"{v}*{k}" for k,v in sorted(s.d.items()))
def divexact(a,b,i):
    """divide a by b as polys in var i (b monic-ish leading coefficient constant in var i)"""
    # univariate long division in var i with coefficients as polys in others: require b's leading coeff a constant
    n=a.n
    def lead(p):
        dg=max(k[i] for k in p.d); return dg
    db=lead(b)
    lc=[v for k,v in b.d.items() if k[i]==db]
    lcterms={k:v for k,v in b.d.items() if k[i]==db}
    assert len(lcterms)==1
    (lk,lv),=lcterms.items()
    q=P({},n); rem=a
    while rem.d and lead(rem)>=db:
        dr=lead(rem)
        # pick a term of rem with degree dr in var i, divisible by lk
        k,v=next((k,v) for k,v in rem.d.items() if k[i]==dr)
        e=tuple(x-y for x,y in zip(k,lk))
        if min(e)<0: return None,rem
        t=P({e:v/lv},n); q=q+t; rem=rem-t*b
    return q,rem
