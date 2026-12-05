"""solverB: (a) GKR lambda^2 vs direct KN equatorial null-geodesic Lyapunov exponent (exact);
(b) exact check of the sharp bound at photon-ring points of BOTH rings (rational parametrization);
(c) one-sided a-derivative at a=0 (retro increases, pro decreases). stdlib only."""
import random
from fractions import Fraction as F
random.seed(7)
def rnd(lo,hi,den=1009): return F(random.randint(int(lo*den),int(hi*den)),den)
def lam2_gkr(m,q2,r0):
    return (m-r0)**2*(4*q2-3*m*r0)/((q2-m*r0)*(r0*(3*m+r0)-2*q2)**2)
def pmul(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): out[i+j]+=a*b
    return out
def padd(p,q):
    n=max(len(p),len(q)); return [(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0) for i in range(n)]
def pev(p,x): return sum(c*x**i for i,c in enumerate(p))
def pder(p): return [i*p[i] for i in range(1,len(p))]
def geodesic_lam2(m,a,q2,r0,b=None,b2=None):
    Delta=[a*a+q2,-2*m,F(1)]          # coefficients in r
    if a!=0:
        xi=b-a
        R=padd(pmul([a*a-a*b,0,1],[a*a-a*b,0,1]),[ -c*xi*xi for c in Delta])
        Dr=pev(Delta,r0)
        Tt=(r0*r0+a*a)/Dr*(r0*r0+a*a-a*b)+a*(b-a)   # = r0^2 dt/dtau, E=1
    else:
        R=padd([0,0,0,0,F(1)],[-c*b2 for c in Delta])
        Tt=r0**4/pev(Delta,r0)
    R1=pder(R);R2=pder(R1)
    return pev(R,r0),pev(R1,r0),pev(R2,r0)/(2*Tt*Tt)
ok=[0,0,0]; ring_ok={1:0,-1:0}
for _ in range(20000):
    m=rnd(0.3,3); r0=rnd(1,4.5)*m; s=rnd(0.01,2.2)*m
    q2=m*r0-s*s
    if q2<0: continue
    Xv=r0*r0-3*m*r0+2*q2
    a=Xv/(2*s)            # signed: a>=0 <=> retrograde equation X=2|a|s; a<0 <=> prograde X=-2|a|s
    if a*a+q2>m*m: continue
    Dl=r0*r0-2*m*r0+a*a+q2
    if not (Dl>0 and r0>m): continue      # r0 > r_+
    if a!=0:
        w=-(Xv+2*a*a)/(2*a); assert w*w==Dl
        xi=4*r0*w/(2*r0-2*m); b=a+xi
        R0,R1,lg=geodesic_lam2(m,a,q2,r0,b=b)
    else:
        R0,R1,lg=geodesic_lam2(m,a,q2,r0,b2=r0**4/Dl)
    assert R0==0 and R1==0, "not a circular null orbit"
    assert lg==lam2_gkr(m,q2,r0), "GKR formula mismatch"
    ok[0]+=1
    # sharp bound at this ring point, exact with irrational r_+ = m+sqrt(D)
    L=lam2_gkr(m,q2,r0); Dh=m*m-a*a-q2
    c=4-27*L*(2*m*m-q2)
    assert c>=0 and (54*L*m)**2*Dh<=c*c
    if (54*L*m)**2*Dh==c*c: assert a==0 and q2==0
    ring_ok[1 if a>=0 else -1]+=1
print("geodesic lambda^2 == GKR (4.81) exactly, circular-orbit conditions R=R'=0 exact:",ok[0],"points")
print("sharp bound exact at ring points: retro",ring_ok[1],"prograde",ring_ok[-1])
# RN a=0 points
for _ in range(500):
    m=rnd(0.3,3); r0=rnd(1.5,3)*m; q2=(3*m*r0-r0*r0)/2
    if not (0<=q2<=m*m): continue
    Dl=r0*r0-2*m*r0+q2
    if not (Dl>0): continue
    R0,R1,lg=geodesic_lam2(m,F(0),q2,r0,b2=r0**4/Dl)
    assert R0==0 and R1==0 and lg==lam2_gkr(m,q2,r0)
print("RN (a=0) geodesic check OK")
# (c) one-sided derivative sign at a=0: dV/da = 4(2r_+-Q) L_r dr/da, sign = sign(Z) * sign(dr/da), Z=12Q(r(2-Q)-Q) on X=0
import math
def ringf(a,Q,sg):
    f=lambda r: r*r-3*r+2*Q-sg*2*a*math.sqrt(r-Q)
    lo,hi=1+math.sqrt(max(0,1-a*a-Q)),4.0
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid)<0: lo=mid
        else: hi=mid
    return lo
def V(a,Q,sg):
    r=ringf(a,Q,sg); rp=1+math.sqrt(1-a*a-Q)
    return 4*(r-1)**2*(3*r-4*Q)/((r-Q)*(r*r+3*r-2*Q)**2)*(2*rp-Q)
for q in (0.1,0.3,0.6,0.9):
    Q=q*q; h=1e-6
    print("q=%.1f  retro dV/da(0+)~%.4e  pro dV/da(0+)~%.4e"%(q,(V(h,Q,1)-V(0,Q,1))/h,(V(h,Q,-1)-V(0,Q,-1))/h))
