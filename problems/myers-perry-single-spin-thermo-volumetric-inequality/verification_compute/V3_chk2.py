from fractions import Fraction as F
import math
# polynomial identities at 10 points (degree 3)
for t in range(-5,6):
    assert (t-1)*(t*t-54*t-27)==(t+3)**3-64*t*t
    assert (t-1)*(t-8)*(t+27)==(t+6)**3-343*t
    assert 25*(1+t)-(5+t)**2 == t*(15-t)
print(101**5,2626**3,64*101**2-104**3, 101**2,26**3)
def sides(D,r,a,A):
    pi=math.pi
    M=A*(D-2)/(16*pi)*(r**2+a**2)*r**(D-5)
    L=(16*pi*M/((D-2)*A))**(1/(D-3))
    R=((D-1)*((A*(r**2+a**2)*r**(D-4))*r/(D-1)*(1+a**2/((D-2)*r**2)))/A)**(1/(D-1))
    return L,R
for A in [1e-30,1.0,1e30]: print(sides(6,1.0,10.0,A))
def xD(D):
    p=2/(D-3);c=1/(D-2);f=lambda t:(1+t)**p-1-c*t
    xs=(p/c)**(1/(1-p))-1
    lo,hi=xs,xs+1
    while f(hi)>0: hi*=2
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)>0: lo=m
        else: hi=m
    return lo,xs,f
for D in range(6,200):
    r0,xs,f=xD(D)
    bad=[k/50 for k in range(1,20000) if k/50!=r0 and (f(k/50)>0)!=(k/50<r0)]
    for r in [0.3,1.0,7.0]:
        for xx in [r0*0.95,r0*1.05]:
            L,R=sides(D,r,r*math.sqrt(xx),2.0)
            if (L>=R)!=(xx<=r0): print("mismatch",D,r,xx,L,R)
    if D in (6,7,8,9,10,11,12,20,199) or bad: print(D,r0,xs,len(bad))
print(26+6*math.sqrt(21))
# D=4,5 check literal
for D in (4,5):
    for r in (0.5,1,3):
        for xx in (0.01,0.5,1,10,1000):
            L,R=sides(D,r,r*math.sqrt(xx),1.0); assert L>=R,(D,r,xx)
print("ok")
