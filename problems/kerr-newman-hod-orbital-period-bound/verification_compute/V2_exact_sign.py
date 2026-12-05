# V2: exact rational test of Theorem A in its equivalent form "P<0 on [0, r+M)" (no roundoff).
# For quadratic P: max over [0,X] is at endpoints or (if concave) at vertex. Check P(0)<0, P(X)<=0, vertex value<0.
from fractions import Fraction as F
import random
random.seed(5)
def check(M,a,Q,r):
    g=2*M*r-Q*Q; A=r*r-g; B=2*a*g; C=-(r**4+a*a*r*r+a*a*g)
    P=lambda x: A*x*x+B*x+C
    X=r+M
    ok = P(0)<0 and P(X)<=0
    if A<0:
        v=-B/(2*A)
        if 0<v<X: ok = ok and P(v)<0
    # also 2M bound: P<0 on [0,2M] is implied; record P(X)==0 equality cases
    return ok, P(X)==0
eps=[F(1,10**k) for k in (1,3,6,10,20,30,40)]
n=bad=eq=0
for _ in range(200000):
    M=F(1); mode=random.randint(0,3)
    a=F(random.randint(0,10**6),10**6)
    if mode==1: a=1-random.choice(eps)*F(random.randint(0,1000),1000)
    if mode==3: a=F(1)
    # choose Q^2 <= 1-a^2 exactly via Q^2 parameter (only Q^2 enters)
    q2max=1-a*a
    t=random.choice([F(random.randint(0,1000),1000), 1-random.choice(eps), random.choice(eps), F(0), F(1)])
    Q2=q2max*t
    # r > r_+ : use r > M + s where s^2 >= 1-a^2-Q2 rational upper bound for sqrt
    e=1-a*a-Q2
    # rational upper bound for sqrt(e): Newton from above
    s=F(1) if e>0 else F(0)
    for _ in range(6):
        if s>0: s=(s+e/s)/2
        s=F(s.numerator*10**0, s.denominator).limit_denominator(10**60)
        if s*s<e: s=s*(1+F(1,10**50))
    rp_up=M+s
    k=random.randint(0,4)
    if k==0: r=rp_up+random.choice(eps)*F(random.randint(1,1000),1000)
    elif k==1: r=rp_up+F(random.randint(1,10**6),10**5)
    elif k==2:
        re=M+F((1-Q2)**0.5 if True else 0).limit_denominator(10**12)  # near ergosurface
        r=max(re+random.choice(eps)*F(random.randint(-1000,1000),1000), rp_up+F(1,10**45))
    elif k==3: r=max(M+a+random.choice(eps)*F(random.randint(-1000,1000),1000), rp_up+F(1,10**45))
    else: r=M+random.choice(eps)*F(random.randint(1,1000),1000)  # r>M only (Theorem A hypothesis)
    if r<=M: continue
    Q=None
    # check needs Q only via Q^2: pass sqrt-free by computing with Q2
    g=2*M*r-Q2
    ok,isEq=check(M,a,F(0),r) if False else (None,None)
    A=r*r-g; B=2*a*g; C=-(r**4+a*a*r*r+a*a*g); X=r+M
    P=lambda x: A*x*x+B*x+C
    ok = P(0)<0 and P(X)<=0
    if A<0:
        v=-B/(2*A)
        if 0<v<X: ok = ok and P(v)<0
    n+=1; bad+= not ok; eq+= P(X)==0
    if P(X)==0 and not (a==1 and Q2==0): print("EQUALITY at non-extremal-Kerr", a, Q2, r)
print("cases",n,"failures",bad,"equality cases (should be a=M,Q=0 only)",eq)
