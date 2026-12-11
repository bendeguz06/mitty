import random, math
from mpmath import mp, mpf, pi
mp.dps=40
def AV(r,a,b,q,g):
    G=g*g;Xa=1-a*a*G;Xb=1-b*b*G
    A=2*pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(Xa*Xb*r)
    V=(pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*G*r**2)+a**2*b**2*G*(G*r**2-2))/(6*Xa**2*Xb**2*r**2)
     - pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(G*r**2-1)+2*a**2*b**2*G)/(3*Xa**2*Xb**2*r**2)
     + pi**2*q**2*(a**2+b**2-2*a**2*b**2*G)/(6*Xa**2*Xb**2*r**2))
    return A,V
random.seed(1)
mn=10;cnt=0;negV=0;Tneg_correct=0;Nneg=0
for i in range(200000):
    g=mpf(10**random.uniform(-2,2)); r=mpf(10**random.uniform(-2,2))
    a=mpf(random.uniform(-1,1))/g*mpf(random.choice([1,0.999999,random.random()]))
    b=mpf(random.uniform(-1,1))/g*mpf(random.random())
    q=mpf(10**random.uniform(-3,3))*r*r*random.choice([1,-1])
    if a*b*q>=0: continue
    Tn=r**4*(1+g*g*(2*r*r+a*a+b*b))-(a*b+q)**2
    if Tn<0: continue
    A,V=AV(r,a,b,q,g)
    if A<=0: Nneg+=1; continue
    if V<=0: negV+=1; continue
    R=(4*V/(2*pi**2))**(mpf(1)/4)*(2*pi**2/A)**(mpf(1)/3)
    cnt+=1; mn=min(mn,R)
print(cnt,mn,negV,Nneg)
