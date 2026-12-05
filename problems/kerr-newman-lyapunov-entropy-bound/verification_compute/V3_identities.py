# V3: independent exact polynomial expander (dict monomial->Fraction), stdlib only.
from fractions import Fraction as F
import random, math
V=['m','r','Q']  # r = r0, Q = q^2
def P(d): return {k:v for k,v in d.items() if v!=0}
def c(x): return {(0,0,0):F(x)} if x!=0 else {}
def var(i): e=[0,0,0]; e[i]=1; return {tuple(e):F(1)}
def add(*ps):
    o={}
    for p in ps:
        for k,v in p.items(): o[k]=o.get(k,0)+v
    return P(o)
def neg(p): return {k:-v for k,v in p.items()}
def sub(a,b): return add(a,neg(b))
def mul(*ps):
    o=c(1)
    for p in ps:
        n={}
        for k1,v1 in o.items():
            for k2,v2 in p.items():
                k=tuple(x+y for x,y in zip(k1,k2)); n[k]=n.get(k,0)+v1*v2
        o=P(n)
    return o
def pw(p,n): return mul(*([p]*n)) if n else c(1)
def sc(s,p): return mul(c(s),p)
m,r,Q=var(0),var(1),var(2)
Pp=sub(mul(m,r),Q); T=sub(sc(3,mul(m,r)),sc(4,Q)); D=add(mul(r,r),sc(3,mul(m,r)),sc(-2,Q)); U=pw(sub(r,m),2)
# check lambda^2 numerator/denominator rewrite: (m-r)^2(4Q-3mr)/((Q-mr)D'^2) with D'=r(3m+r)-2Q
Dp=sub(mul(r,add(sc(3,m),r)),sc(2,Q)); assert sub(D,Dp)=={}
# (4Q-3mr)*(P) == T*(mr-Q)?  ratio (4Q-3mr)/(Q-mr) = T/P  <=> (4Q-3mr)*P == T*(Q-mr)*(-1)... check cross mult
assert sub(mul(sub(sc(4,Q),sc(3,mul(m,r))),Pp), mul(T,sub(Q,mul(m,r))))=={}
M=sub(sc(4,mul(Pp,D,D)), sc(27,mul(U,T,sub(sc(4,mul(m,m)),sc(2,Q)))))
x=sub(r,m)
M0=mul(x,add(sc(16,pw(m,4)),sc(134,mul(pw(m,3),x)),sc(-46,mul(m,m,x,x)),sc(40,mul(m,pw(x,3))),sc(4,pw(x,4))))
M1=sc(4,mul(add(x,m),pw(sub(x,sc(2,m)),2),add(mul(x,x),sc(14,mul(m,x)),sc(4,mul(m,m)))))
W=mul(x,add(sc(144,pw(m,4)),sc(302,mul(pw(m,3),x)),sc(-198,mul(m,m,x,x)),sc(84,mul(m,pw(x,3))),sc(8,pw(x,4))))
u=sub(mul(m,m),Q)
rhs=add(mul(Q,Q,M0),mul(u,u,M1),mul(u,Q,W),sc(16,mul(pw(m,3),u,Q,Q)))
diff=sub(mul(pw(m,3),M),rhs)
print("I3 symbolic residual:",diff)
# I1: M(r,0) with m=1 = 4r(r-3)^2(r^2+12r-9)
def subs(p,mv,Qv):
    o={}
    for (a,b,cq),v in p.items():
        k=(0,b,0); o[k]=o.get(k,0)+v*F(mv)**a*F(Qv)**cq
    return P(o)
I1=sc(4,mul(r,pw(sub(r,c(3)),2),add(mul(r,r),sc(12,r),c(-9))))
print("I1 residual:",sub(subs(M,1,0),I1))
# discriminants
print("disc M0:",46**2-4*40*134,"disc W:",198**2-4*84*302)
# I4: Z with m=1
def sub_m1(p):
    o={}
    for (a,b,cq),v in p.items():
        k=(0,b,cq); o[k]=o.get(k,0)+v
    return P(o)
P1,T1,D1=sub_m1(Pp),sub_m1(T),sub_m1(D); rm1=sub(r,c(1))
Z=add(sc(2,mul(T1,P1,D1)),sc(3,mul(rm1,P1,D1)),neg(mul(rm1,T1,D1)),sc(-2,mul(add(sc(2,r),c(3)),rm1,T1,P1)))
X=add(mul(r,r),sc(-3,r),sc(2,Q))
I4=add(mul(X,add(sc(-6,mul(r,r)),sc(-6,r),sc(15,mul(r,Q)),sc(19,Q),sc(-8,mul(Q,Q)))),sc(12,mul(Q,sub(mul(r,sub(c(2),Q)),Q))))
print("I4 residual:",sub(Z,I4))
# entropy identity / bound + full target check with floats over random (m,a,q,r0) incl ring
random.seed(3); worst=0; worstp=None
for _ in range(200000):
    mm=1.0; a=random.uniform(-1,1); qmax=math.sqrt(max(0,1-a*a)); q=random.uniform(-qmax,qmax)
    w=math.sqrt(max(0,1-a*a-q*q)); rp=1+w; r0=rp+random.expovariate(1)*random.choice([1e-3,0.1,1,5])
    lam=(mm-r0)**2*(4*q*q-3*mm*r0)/((q*q-mm*r0)*(r0*(3*mm+r0)-2*q*q)**2)
    v=27*lam*(rp**2+a*a)/4
    if v>worst: worst=v; worstp=(a,q,r0)
print("max 27 lam^2 S'/4 over random r0>r+ :",worst,worstp)
