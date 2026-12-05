# V2: 60-digit Decimal stress test of all positive roots of P (eq.(4)/(4pi^2) form), M=1
from decimal import Decimal as D, getcontext
import random
getcontext().prec=60
random.seed(11)
M=D(1)
def roots(a,Q,r):
    # numerically stable forms: x1=N/D (smaller/prograde root), x2=(ag+r^2 sqrt(Delta))/(g-r^2) if g>r^2
    g=2*M*r-Q*Q; Dl=r*r-g+a*a
    if Dl<0: return []
    sq=Dl.sqrt(); out=[]
    den=r*r*sq+a*g
    if den>0: out.append((r**4+a*a*(r*r+g))/den)
    if g>r*r: out.append((a*g+r*r*sq)/(g-r*r))
    return [x for x in out if x>0]
worst=(D(10),None); worst2=(D(10),None); n=0; nerg=0
def test(a,Q,r):
    global worst,worst2,n,nerg
    from fractions import Fraction as Fr
    if Fr(a)**2+Fr(Q)**2>1: return
    rp=M+max(D(0),M*M-a*a-Q*Q).sqrt()
    if r<=rp: return
    rs=roots(a,Q,r)
    if len(rs)==2: nerg+=1
    for x in rs:
        n+=1
        v=(x-(r+M)); w=x-2*M
        if v<worst[0]: worst=(v,(a,Q,r,x))
        if w<worst2[0]: worst2=(w,(a,Q,r,x))
eps=[D(10)**(-k) for k in (1,3,6,10,15,20,25)]
for _ in range(60000):
    mode=random.randint(0,5)
    if mode==0:
        a=D(random.random()); Q=D(random.uniform(-1,1))*(1-a*a).sqrt()
    elif mode==1:  # near extremal Kerr
        a=1-random.choice(eps)*D(random.random()); Q=random.choice(eps)*D(random.random())
        if a*a+Q*Q>1: Q=(1-a*a).sqrt()
    else:   # near extremal boundary arbitrary
        a=D(random.random()); Q=(1-a*a).sqrt()*(1-random.choice(eps)*D(random.random()))
    rp=M+max(D(0),M*M-a*a-Q*Q).sqrt()
    k=random.randint(0,3)
    if k==0: r=rp+random.choice(eps)*D(random.random())
    elif k==1: r=rp+D(random.random())*3
    elif k==2:  # near ergosurface r^2=g : r = M+sqrt(M^2-Q^2)
        re=M+(M*M-Q*Q).sqrt(); r=re+(D(random.random())-D('0.5'))*random.choice(eps)
    else:  # near u^2=a^2 i.e. r=M+a
        r=M+a+(D(random.random())-D('0.5'))*random.choice(eps)
    test(a,Q,r)
# exact ergosurface points and leading-coef-zero of P_e
for a in [D(1)/7,D('0.5'),D('0.9'),D('0.999999')]:
    for Q in [D(0),D('0.1'),(1-a*a).sqrt()*D('0.999')]:
        test(a,Q,M+(M*M-Q*Q).sqrt()); test(a,Q,M+a)
print("positive roots tested",n,"two-root (ergo) cases",nerg)
print("min x-(r+M):",worst[0]); print(" at",worst[1])
print("min x-2M:",worst2[0]); print(" at",worst2[1])
