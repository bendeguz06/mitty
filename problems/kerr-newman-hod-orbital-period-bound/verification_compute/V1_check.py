# V1 independent exact checks (stdlib only)
from fractions import Fraction as F
import random, math
random.seed(12345)
def R(lo=-5,hi=5): return F(random.randint(lo*1000,hi*1000),random.randint(1,997))
def P(x,r,a,M,Q2):
    g=2*M*r-Q2; return r*r*(x*x-r*r-a*a)-g*(x-a)**2
def Pe(x,r,a,M):
    ge=2*M*r-M*M+a*a; return r*r*(x*x-r*r-a*a)-ge*(x-a)**2
bad={}
def chk(name,c):
    if not c: bad[name]=bad.get(name,0)+1
for _ in range(4000):
    M,a,r,x,Q2,pi,ap,Qp2=R(),R(),R(),R(),R(),R(),R(),R()
    if r==0: continue
    g=2*M*r-Q2; T=2*pi*x
    lhs=-(1-g/r**2)*T**2-4*pi*a*g/r**2*T+4*pi**2*(r*r+a*a+a*a*g/r**2)
    chk('I0',r*r*lhs==-4*pi**2*P(x,r,a,M,Q2))
    chk('I0b',P(x,r,a,M,Q2)==(r*r-g)*x*x+2*a*g*x-(r**4+a*a*r*r+a*a*g))
    e=M*M-a*a-Q2
    chk('I4',P(x,r,a,M,Q2)==Pe(x,r,a,M)-e*(x-a)**2)
    u=r-M;b=M-a;X=r+M;ge=2*M*r-M*M+a*a
    chk('I2',Pe(X,r,a,M)==-b*b*(2*u*u+2*u*b+2*M*u+b*b))
    chk('I3',2*(r*r-ge)*X+2*a*ge==2*u*(r*r-b*b)+2*a*b*b)
    chk('Ilc',r*r-ge==u*u-a*a)
    Delta=r*r-2*M*r+a*a+Q2
    chk('I1',(a*g)**2+(r*r-g)*(r**4+a*a*r*r+a*a*g)==r**4*Delta)
    chk('Pe2M',Pe(2*M,M,a,M)==-(M-a)**4)
    chk('ExtKerr',P(r+M,r,M,M,0)==0)
    # retro
    chk('retro',P(x,r,-a,M,Q2)==P(x,r,a,M,Q2)-4*g*a*x)
    # Q-diff
    chk('Qdiff',P(x,r,a,M,Qp2)==P(x,r,a,M,Q2)+(Qp2-Q2)*(x-a)**2)
    # I7
    y=x-a
    chk('I7',P(x,r,ap,M,Q2)-P(x,r,a,M,Q2)==(ap-a)*(2*(g*y-a*r*r)-(r*r+g)*(ap-a)))
    # I8 with Pr
    Pr=2*r*x*x-4*r**3-2*a*a*r-2*M*(x-a)**2
    s=M*r-Q2
    chk('I8',r*Pr/2-P(x,r,a,M,Q2)==s*y*y-r**4)
    # Pr is derivative: check via exact polynomial: P(x,r+h)-P(x,r) linear coeff
    h=F(1,10**6)
    d=(P(x,r+h,a,M,Q2)-P(x,r-h,a,M,Q2))/(2*h)  # central difference of cubic-in-r poly (deg4): error O(h^2)
    chk('Pr',abs(d-Pr)<F(1,10**3)*(1+abs(Pr)))
    # I5/I6: use Delta a perfect square: choose sq, set Q2 so Delta=sq^2
    sq=R(0,5); Q2b=sq*sq-(r*r-2*M*r+a*a); gb=2*M*r-Q2b
    N=r**4+a*a*(r*r+gb); D=r*r*sq+a*gb
    if D!=0:
        x1=N/D
        chk('I5',P(x1,r,a,M,Q2b)==0)
        chk('I6',(r*r-gb)*N==(r*r*sq-a*gb)*D)
        chk('P\'(x1)',2*(r*r-gb)*x1+2*a*gb==2*r*r*sq)
    # (I9) horizon: Delta=0 => g=r^2+a^2, x*=(r^2+a^2)/a
    if a!=0:
        Q2h=-(r*r-2*M*r+a*a); gh=2*M*r-Q2h
        chk('I9g',gh==r*r+a*a)
        xs=(r**4+a*a*(r*r+gh))/(a*gh) if gh!=0 else None
        if xs is not None:
            chk('I9x',xs==(r*r+a*a)/a); chk('I9t',2*(gh*(xs-a)-a*r*r)==2*r**4/a)
print('identity failures:',bad if bad else 'none')

# Exact rational check of key lemma on admissible region: Pe(x)<0 for x in [0,r+M), and P root bound
viol=0
for _ in range(20000):
    M=F(1); a=F(random.randint(0,1000),1000); Q2=(1-a*a)*F(random.randint(0,1000),1000)
    r=M+F(random.randint(1,4000),1000)
    for k in range(6):
        x=(r+M)*F(random.randint(0,999),1000)
        if not Pe(x,r,a,M)<0: viol+=1
        if not P(x,r,a,M,Q2)<0: viol+=1
        if not P(x,r,-a,M,Q2)<0 and x>0: viol+=1
print('key lemma violations:',viol)

# float: roots, monotonicity of m, minimiser
def x1(r,a,M,Q2):
    g=2*M*r-Q2; D_=r*r-2*M*r+a*a+Q2
    if D_<0: D_=0
    return (r**4+a*a*(r*r+g))/(r*r*math.sqrt(D_)+a*g)
def m(a,Q2,M=1.0):
    rp=M+math.sqrt(max(0,M*M-a*a-Q2))
    best=float('inf');br=None
    # coarse then refine
    lo,hi=rp,rp+10
    for it in range(5):
        n=400
        for i in range(n+1):
            r=lo+(hi-lo)*i/n
            if r==rp and a==0: continue
            v=x1(r,a,M,Q2)
            if v<best: best,br=v,r
        w=(hi-lo)/n*2; lo,hi=max(rp,br-w),br+w
    return best,br
mv=0; minpos=float('inf'); lr=0
A=[i/30 for i in range(31)]
for a in A[:-1]:  # a=1 forces Q=0 (degenerate row)
    prev=None
    for j in range(31):
        Q2=(1-a*a)*j/30
        v,br=m(a,Q2)
        minpos=min(minpos,v-2)
        if prev is not None and v>=prev-1e-12: mv+=1
        prev=v
        # light ring at interior minimiser
        rp=1+math.sqrt(max(0,1-a*a-Q2))
        if br>rp+1e-6:
            s=br-Q2; lr=max(lr,abs((v-a)**2*s-br**4)/br**4)
for j in range(31):
    prev=None
    for a in A:
        Q2=j/30*0.999
        if a*a+Q2>1: continue
        v,_=m(a,Q2)
        if prev is not None and v>=prev-1e-12: mv+=1
        prev=v
print('monotonicity violations:',mv,' min m-2:',minpos,' max light-ring rel err:',lr)
print('m(0,0)=',m(0,0)[0],' 3sqrt3=',3*math.sqrt(3),' m(1,0)=',m(1,0)[0])
