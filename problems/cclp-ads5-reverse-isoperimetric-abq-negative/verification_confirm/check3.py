import random
from fractions import Fraction as F
random.seed(7)
def rnd(lo,hi): return F(random.randint(int(lo*1000),int(hi*1000)),1000)
cnt=0; minr=None; viol=0
while cnt<20000:
    r=rnd(0.05,3); g=rnd(0.01,5); G=g*g
    amax=1/float(g)
    a=F(random.uniform(-amax,amax)).limit_denominator(10**6); b=F(random.uniform(-amax,amax)).limit_denominator(10**6)
    q=rnd(-20,20)
    Xa=1-a*a*G; Xb=1-b*b*G
    if Xa<=0 or Xb<=0 or a*b*q>=0: continue
    N=(r*r+a*a)*(r*r+b*b)+a*b*q
    if N<=0: continue
    # outer horizon (CCLP corrected)
    if r**4*(1+G*(2*r*r+a*a+b*b))-(a*b+q)**2<0: continue
    A=2*N/(Xa*Xb*r)  # /pi^2
    V=((r*r+a*a)*(r*r+b*b)*(3*r*r+(a*a+b*b)*(1-2*G*r*r)+a*a*b*b*G*(G*r*r-2))/(6*Xa**2*Xb**2*r*r)
       - a*b*q*(-2*r*r+(a*a+b*b)*(G*r*r-1)+2*a*a*b*b*G)/(3*Xa**2*Xb**2*r*r)
       + q*q*(a*a+b*b-2*a*a*b*b*G)/(6*Xa**2*Xb**2*r*r))
    R12=(2*V)**3/(A/2)**4
    # bound in r units: scale to r=1
    a1,b1,q1=a/r,b/r,q/(r*r); N1=(1+a1*a1)*(1+b1*b1)+a1*b1*q1
    bound=1+q1*q1*((a1*a1+b1*b1)*N1**2+a1*a1*b1*b1*q1*q1)/N1**4
    if not (R12>=bound>=1): viol+=1
    cnt+=1
    if minr is None or R12<minr: minr=R12
print(cnt,viol,float(minr))
