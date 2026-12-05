"""V1 independent exact checks (stdlib only). Polynomials as dict: exponent tuple (m,x,Q) -> Fraction."""
from fractions import Fraction as F
import random, math
def add(*ps):
    r={}
    for p in ps:
        for k,v in p.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v!=0}
def mul(*ps):
    r={(0,0,0):F(1)}
    for p in ps:
        n={}
        for k1,v1 in r.items():
            for k2,v2 in p.items():
                k=tuple(a+b for a,b in zip(k1,k2)); n[k]=n.get(k,0)+v1*v2
        r={k:v for k,v in n.items() if v!=0}
    return r
def c(a): return {(0,0,0):F(a)}
def sc(a,p): return mul(c(a),p)
m={(1,0,0):F(1)}; x={(0,1,0):F(1)}; Q={(0,0,1):F(1)}
neg=lambda p: sc(-1,p)
r0=add(m,x)
P=add(mul(m,r0),neg(Q)); T=add(sc(3,mul(m,r0)),sc(-4,Q)); D=add(mul(r0,r0),sc(3,mul(m,r0)),sc(-2,Q)); U=mul(x,x)
M=add(sc(4,mul(P,D,D)), sc(-27,mul(U,T,add(sc(4,mul(m,m)),sc(-2,Q)))))
def pw(p,n): return mul(*([p]*n)) if n else c(1)
M0=mul(x,add(sc(16,pw(m,4)),sc(134,mul(pw(m,3),x)),sc(-46,mul(pw(m,2),pw(x,2))),sc(40,mul(m,pw(x,3))),sc(4,pw(x,4))))
M1=mul(c(4),add(x,m),pw(add(x,sc(-2,m)),2),add(pw(x,2),sc(14,mul(m,x)),sc(4,pw(m,2))))
W=mul(x,add(sc(144,pw(m,4)),sc(302,mul(pw(m,3),x)),sc(-198,mul(pw(m,2),pw(x,2))),sc(84,mul(m,pw(x,3))),sc(8,pw(x,4))))
u=add(pw(m,2),neg(Q))
RHS=add(mul(Q,Q,M0),mul(u,u,M1),mul(u,Q,W),sc(16,mul(pw(m,3),u,Q,Q)))
print("I3 identity m^3 M == RHS:", add(mul(pw(m,3),M),neg(RHS))=={})
# Discriminants
print("disc M0 quad 46^2-4*40*134 =",46**2-4*40*134, " disc W quad 198^2-4*84*302 =",198**2-4*84*302)
# lambda^2 rewrite: (4Q-3mr0)/(Q-mr0) == T/P  (trivial: both num and den negated)
# Step 1/2 and final bound at random exact points with rational w
def lam2(mm,qq,r):
    return (mm-r)**2*(4*qq-3*mm*r)/((qq-mm*r)*(r*(3*mm+r)-2*qq)**2)
random.seed(1); bad=0; maxratio=F(0); cnt=0
for _ in range(20000):
    mm=F(1); w=F(random.randint(0,1000),1000)
    # choose a^2,Q>=0 with a^2+Q = 1-w^2
    s=1-w*w; t=F(random.randint(0,1000),1000); a2=s*t; QQ=s-a2
    rp=1+w; Sp=rp*rp+a2
    assert Sp==2*mm*rp-QQ and Sp<=4-2*QQ
    r=rp+F(random.randint(1,4000),1000)
    v=27*lam2(mm,QQ,r)*Sp
    if v>4: bad+=1
    cnt+=1
print("random points:",cnt,"violations of 27 lam^2 S' <=4:",bad)
# Extremal RN edge: Q=1, w=0, r0 slightly above 1
for r in [F(1)+F(1,10**k) for k in range(1,8)]+[F(2)]:
    print("extremal RN r0=",float(r)," 27 lam2 S'=",float(27*lam2(F(1),F(1),r)*1))
