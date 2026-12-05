# V2: exact polynomial check of identity I3 via dict polynomials in (m,x,Q), stdlib only.
from fractions import Fraction as F
from collections import defaultdict
def mul(a,b):
    r=defaultdict(F)
    for ka,va in a.items():
        for kb,vb in b.items():
            r[tuple(i+j for i,j in zip(ka,kb))]+=va*vb
    return {k:v for k,v in r.items() if v}
def add(*ps):
    r=defaultdict(F)
    for p in ps:
        for k,v in p.items(): r[k]+=v
    return {k:v for k,v in r.items() if v}
def sc(c,p): return {k:c*v for k,v in p.items()}
def pw(p,n):
    r={(0,0,0):F(1)}
    for _ in range(n): r=mul(r,p)
    return r
m={(1,0,0):F(1)}; x={(0,1,0):F(1)}; Q={(0,0,1):F(1)}; one={(0,0,0):F(1)}
r0=add(x,m)
P=add(mul(m,r0),sc(-1,Q)); T=add(sc(3,mul(m,r0)),sc(-4,Q))
D=add(mul(r0,r0),sc(3,mul(m,r0)),sc(-2,Q)); U=mul(x,x)
M=add(sc(4,mul(P,mul(D,D))), sc(-27,mul(U,mul(T,add(sc(4,mul(m,m)),sc(-2,Q))))))
lhs=mul(pw(m,3),M)
def poly(cs): # sum c * m^i x^j
    return add(*[{(i,j,0):F(c)} for c,i,j in cs])
M0=mul(x,poly([(16,4,0),(134,3,1),(-46,2,2),(40,1,3),(4,0,4)]))
M1=sc(4,mul(add(x,m),mul(pw(add(x,sc(-2,m)),2),poly([(1,0,2),(14,1,1),(4,2,0)]))))
W=mul(x,poly([(144,4,0),(302,3,1),(-198,2,2),(84,1,3),(8,0,4)]))
u=add(mul(m,m),sc(-1,Q))
rhs=add(mul(mul(Q,Q),M0),mul(mul(u,u),M1),mul(mul(u,Q),W),sc(16,mul(pw(m,3),mul(u,mul(Q,Q)))))
diff=add(lhs,sc(-1,rhs))
print("I3 identity exact:", diff=={})
print("disc M0 quad:",46**2-4*40*134," disc W quad:",198**2-4*84*302)
