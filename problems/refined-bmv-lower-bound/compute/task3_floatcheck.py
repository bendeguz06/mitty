"""Float cross-check: P_n(x,y) from raw definitions of Delta vs exact polynomial; and G_n>=0 / P_n>=0 on grid, n=3..7 (mpmath 30 digits)."""
import mpmath as mp, itertools, random
from pn_poly import build, peval, kfor
mp.mp.dps=30
def Delta(n,x,y,z):
    s=mp.mpf(0);N=0
    for c1 in range(n+1):
        for c2 in range(n+1-c1):
            s+=x**c1*y**c2*z**(n-c1-c2);N+=1
    return s/N-(x*y*z)**(mp.mpf(n)/3)
def P(n,x,y):
    D_=lambda a,b,c:Delta(n,a,b,c)
    dx=D_(x,x,1);dy=D_(y,y,1);d0=D_(x,y,1)
    Q=D_(y,y,x)*D_(1,1,x)+D_(x,x,y)*D_(1,1,y)
    D=d0**2-dx*dy;T=d0*(dx+dy)+2*dx*dy
    return Q*T**2-D**2*(dx+dy)**2
def G(n,x,y):
    D_=lambda a,b,c:Delta(n,a,b,c)
    return mp.sqrt(D_(y,y,x)*D_(1,1,x))+mp.sqrt(D_(x,x,y)*D_(1,1,y))+mp.sqrt(D_(x,x,1)*D_(y,y,1))-D_(x,y,1)
random.seed(1)
for n in range(3,8):
    b=build(n);k=kfor(n);N=(n+1)*(n+2)//2
    err=0;mnP=None;mnG=None
    for _ in range(300):
        X=mp.mpf(random.random());Y=mp.mpf(random.random())
        if X>Y:X,Y=Y,X
        x=X**k;y=Y**k
        ex=sum(c*X**i*Y**j for (i,j),c in b['P'].items())
        pv=P(n,x,y)*N**6
        err=max(err,abs(ex-pv)/(abs(pv)+1e-30))
        r=P(n,x,y)/((y-x)**2*(1-y)**2+mp.mpf(10)**-40)
        gv=G(n,x,y)
        mnG=gv if mnG is None else min(mnG,gv)
        if pv<0: print('NEG P',n,x,y)
    print('n',n,'max rel diff poly vs definition',mp.nstr(err,3),'min G',mp.nstr(mnG,5))
