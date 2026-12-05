import random, math
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=40
# step1 exact check
random.seed(1)
def rr(lo,hi): return F(random.randint(int(lo*1000),int(hi*1000)),1000)
pi=F(314159265358979,10**14)  # exact rational stand-in; identity is polynomial in pi
ok=True
for _ in range(2000):
    a=rr(0,3);Q=rr(-3,3);r=rr(F(1,10),6)
    m=2*r-Q*Q; A=1-m/r**2;B=4*pi*a*m/r**2;C=4*pi**2*(r*r+a*a+a*a*m/r**2)
    f=C-4*pi*B-16*pi**2*A
    P=r**4+(a*a-4)*r*r+(2-a)**2*m
    ok&= f==4*pi**2/r**2*P
print("step1 identity exact at 2000 random rational pts:",ok)
# step3 scan P
def P(a,Q2,r): return r**4+(a*a-4)*r*r+(2-a)**2*(2*r-Q2)
best=(1e9,)
N=400
for i in range(N+1):
  a=i/N
  for j in range(N+1):
    Q2=(1-a*a)*j/N
    rp=1+math.sqrt(max(0,1-a*a-Q2))
    for k in range(0,401):
      r=rp+ (k/400)**2*8
      v=P(a,Q2,r)
      if v<best[0]: best=(v,a,Q2,r)
print("grid min P",best)
# min P on r>=1 only, no horizon constraint
best2=(1e9,)
for i in range(N+1):
  a=i/N
  for j in range(N+1):
    Q2=(1-a*a)*j/N
    for k in range(0,401):
      r=1+(k/400)**2*8
      v=P(a,Q2,r)
      if v<best2[0]: best2=(v,a,Q2,r)
print("grid min P over r>=1:",best2)
# step2: ergoregion roots
viol=0;cnt=0;minroot=1e9;nboth=0;minroot_large=1e9
for i in range(0,201):
  a=i/200
  for j in range(0,201):
    Q2=(1-a*a)*j/200
    rp=1+math.sqrt(max(0,1-a*a-Q2)); re=1+math.sqrt(1-Q2)
    for k in range(1,400):
      r=rp+(re-rp)*k/400
      if r>=re: continue
      m=2*r-Q2;A=1-m/r**2;B=4*math.pi*a*m/r**2;C=4*math.pi**2*(r*r+a*a+a*a*m/r**2)
      disc=B*B+4*A*C   # for -A T^2 - B T + C ; roots of A T^2 + B T - C=0
      cnt+=1
      if disc<0: print("neg disc",a,Q2,r,disc);continue
      s=math.sqrt(disc)
      t1=(-B+s)/(2*A); t2=(-B-s)/(2*A)
      lo=min(t1,t2);hi=max(t1,t2)
      minroot=min(minroot,lo/(4*math.pi))
      if lo<4*math.pi*(1-1e-12): viol+=1
print("ergoregion pts",cnt,"roots below 4pi:",viol,"min smaller root/(4pi)",minroot)
