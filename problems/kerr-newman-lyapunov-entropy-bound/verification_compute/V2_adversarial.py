# V2: adversarial numerical search, 60-digit Decimal, m=1 (scale invariance: F is dimensionless).
from decimal import Decimal as Dm, getcontext
import random
getcontext().prec=60
one=Dm(1)
def F(a,q,r0):
    Q=q*q; rad=one-a*a-Q
    if rad<0: return None
    rp=one+rad.sqrt()
    if r0<=rp: return None
    lam2=(one-r0)**2*(4*Q-3*r0)/((Q-r0)*(r0*(3+r0)-2*Q)**2)
    return 27*lam2*(rp*rp+a*a)
def ring(a,q,sign):  # sign=-1 retro: r^2-3r+2Q-2|a|sqrt(r-Q)=0 ; sign=+1 prograde
    Q=q*q; rad=one-a*a-Q
    if rad<0: return None
    rp=one+rad.sqrt()
    g=lambda r: r*r-3*r+2*Q+sign*2*abs(a)*(r-Q).sqrt()
    lo,hi=rp,Dm(5)
    if g(lo)*g(hi)>0: return None
    if g(lo)==0: return None
    for _ in range(220):
        mid=(lo+hi)/2
        if g(lo)*g(mid)<=0: hi=mid
        else: lo=mid
    r=(lo+hi)/2
    return r if r>rp else None
def Fring(a,q,s):
    r=ring(a,q,s); return None if r is None else F(a,q,r)
def local_max(f,x0,steps):
    x=list(x0); fx=f(*x)
    if fx is None: return None,None
    st=[Dm(s) for s in steps]
    for it in range(400):
        imp=False
        for i in range(len(x)):
            for d in (st[i],-st[i]):
                y=list(x); y[i]+=d; fy=f(*y)
                if fy is not None and fy>fx: x,fx,imp=y,fy,True
        if not imp:
            st=[s/3 for s in st]
            if st[0]<Dm('1e-25'): break
    return x,fx
random.seed(2)
best={}
def rec(k,x,fx):
    if fx is not None and (k not in best or fx>best[k][1]): best[k]=(x,fx)
# arbitrary r0 > r_+
for _ in range(300):
    a=Dm(random.uniform(-1,1)); q=Dm(random.uniform(-1,1))
    if a*a+q*q>1: continue
    rp=one+(one-a*a-q*q).sqrt()
    r0=rp+Dm(random.choice([1e-12,1e-6,1e-3,0.1,1,3,10,100]))
    x,fx=local_max(F,(a,q,r0),('0.05','0.05','0.05')); rec('free',x,fx)
# boundary-specific: extremal, q->1, a->1, r0 -> r+
cases=[]
for t in [Dm('1e-20'),Dm('1e-10'),Dm('1e-4'),Dm('0.01')]:
    for th in [0.0,0.3,0.7,1.0,1.3,1.5707]:
        import math
        a=Dm(math.cos(th)); q=Dm(math.sin(th)); n=(a*a+q*q).sqrt(); a/=n; q/=n
        a=a*(one-t); q=q*(one-t)
        rp=one+(one-a*a-q*q).sqrt()
        for dr in [Dm('1e-30'),Dm('1e-8'),Dm('0.5'),Dm(2)]:
            v=F(a,q,rp+dr); rec('boundary',(a,q,rp+dr),v)
        for s in (-1,1):
            rec('ring%d'%s,(a,q),Fring(a,q,s))
# ring local opt
for s in (-1,1):
    for _ in range(80):
        a=Dm(random.uniform(-1,1)); q=Dm(random.uniform(-1,1))
        if a*a+q*q>1: continue
        x,fx=local_max(lambda a,q: Fring(a,q,s),(a,q),('0.05','0.05')); rec('ring%d'%s,x,fx)
for k,(x,fx) in best.items():
    print(k,'max 27 lam^2 S\' =',str(fx)[:30],'at',['%.6e'%float(v) for v in x], ' exceeds 4?', fx>4)
# monotonicity on retro ring near a=0
print("retro ring V=4lam^2S'/27*27... values (27lam^2S'):")
for q in ['0.3','0.6','0.9','0.99']:
    vals=[Fring(Dm(a),Dm(q),-1) for a in ['0','0.001','0.01','0.05','0.1','0.2']]
    print(' q=',q,[str(v)[:10] for v in vals])
print("q=0.9 V=4lam^2S' at a=0,0.1:", [str(Fring(Dm(a),Dm('0.9'),-1)*4/27)[:8] for a in ['0','0.1']])
