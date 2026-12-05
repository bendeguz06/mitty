# V3: independent float derivation of coordinate-time Lyapunov exponent for KN equatorial photon orbits.
import math, random
def check(m,a,q,sgn):
    # solve R=R'=0 for (r,b) via retrograde/prograde ring: r^2-3mr+2q^2 - sgn*2|a|sqrt(mr-q^2)=0 by bisection on (r+,4m+)
    Q=q*q; rp=m+math.sqrt(max(0,m*m-a*a-Q))
    g=lambda r: r*r-3*m*r+2*Q-sgn*2*abs(a)*math.sqrt(m*r-Q)
    lo,hi=rp+1e-12,6*m
    if g(lo)*g(hi)>0: return None
    for _ in range(200):
        mid=(lo+hi)/2
        if g(lo)*g(mid)<=0: hi=mid
        else: lo=mid
    r=(lo+hi)/2
    Delta=lambda r: r*r-2*m*r+a*a+Q
    # find b solving R(r)=0, R'(r)=0: R=(r^2+a^2-ab)^2-Delta(b-a)^2. Solve R'=0 for b numerically by scanning roots of R=0 in b and pick R'~0
    def R(rr,b): return (rr*rr+a*a-a*b)**2-Delta(rr)*(b-a)**2
    def Rp(rr,b,h=1e-6): return (R(rr+h,b)-R(rr-h,b))/(2*h)
    # R(r,b)=0 => r^2+a^2-ab = ±sqrt(Delta)(b-a) => b = (r^2+a^2 + s sqrt(D) a)/(a + s sqrt(D))
    best=None
    for s in (1,-1):
        den=a+s*math.sqrt(Delta(r))
        if abs(den)<1e-14: continue
        b=(r*r+a*a+s*math.sqrt(Delta(r))*a)/den
        v=abs(Rp(r,b))/(1+abs(b))**2
        if best is None or v<best[0]: best=(v,b)
    b=best[1]
    h=1e-4
    Rpp=(R(r+h,b)-2*R(r,b)+R(r-h,b))/h**2
    tdot_r2=(r*r+a*a)*(r*r+a*a-a*b)/Delta(r)+a*(b-a)
    lam_geo=Rpp/(2*tdot_r2**2)
    lam_gkr=(m-r)**2*(4*Q-3*m*r)/((Q-m*r)*(r*(3*m+r)-2*Q)**2)
    return r,best[0],lam_geo,lam_gkr
random.seed(1); mx=0
for _ in range(2000):
    a=random.uniform(-.99,.99); qm=math.sqrt(1-a*a); q=random.uniform(-qm,qm)*0.99
    for sgn in (1,-1):
        res=check(1.0,a,q,sgn)
        if res is None: continue
        r,rr,lg,lk=res
        mx=max(mx,abs(lg-lk)/abs(lk))
print("max rel discrepancy geodesic vs GKR:",mx)
print(check(1.0,0,0,1))
