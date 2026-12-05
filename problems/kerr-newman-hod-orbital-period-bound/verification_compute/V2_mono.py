# V2: numerical attack on monotonicity of m(a,Q)=min_{r>=r_+} x1(r) (M=1), Decimal 50 digits
from decimal import Decimal as D, getcontext
import random
getcontext().prec=50
def f(a,Q2,r):
    g=2*r-Q2; Dl=r*r-g+a*a
    if Dl<0: Dl=D(0)
    return (r**4+a*a*(r*r+g))/(r*r*Dl.sqrt()+a*g)
def m(a,Q2):
    rp=1+max(D(0),1-a*a-Q2).sqrt()
    lo=rp; hi=rp+D(6)
    # coarse scan then golden refine around best (handle a=0 blowup at rp)
    N=400; best=None
    for i in range(N+1):
        r=lo+(hi-lo)*i/N
        if r==rp and a==0: continue
        v=f(a,Q2,r)
        if best is None or v<best[0]: best=(v,r,i)
    i=best[2]; L=max(lo,lo+(hi-lo)*(i-1)/N); R=lo+(hi-lo)*(i+1)/N
    if a==0 and L==rp: L=rp+(R-rp)/10**6
    gr=(D(5).sqrt()-1)/2
    for _ in range(140):
        c=R-gr*(R-L); d=L+gr*(R-L)
        if f(a,Q2,c)<f(a,Q2,d): R=d
        else: L=c
    return min(f(a,Q2,(L+R)/2), f(a,Q2,lo) if a>0 else D(10**9))
random.seed(3)
viol=0; tests=0; minQgap=D(10); minAgap=D(10)
for _ in range(1500):
    a=D(random.random()); Q2=(1-a*a)*D(random.random())
    h=D(10)**(-random.randint(1,6))
    # Q-direction
    Q2b=Q2+(1-a*a-Q2)*h
    if Q2b>Q2:
        d=m(a,Q2)-m(a,Q2b); tests+=1
        if d<=0: viol+=1; print("Q viol",a,Q2,Q2b,d)
        minQgap=min(minQgap,d)
    # a-direction
    amax=(1-Q2).sqrt(); ab=a+(amax-a)*h
    if ab>a:
        d=m(a,Q2)-m(ab,Q2); tests+=1
        if d<=0: viol+=1; print("a viol",a,ab,Q2,d)
        minAgap=min(minAgap,d)
print("tests",tests,"violations",viol)
print("m(0,0)=",m(D(0),D(0)),"(3sqrt3=",3*D(3).sqrt(),")  m(1,0)~",m(D(1)-D(10)**-12,D(0)))
