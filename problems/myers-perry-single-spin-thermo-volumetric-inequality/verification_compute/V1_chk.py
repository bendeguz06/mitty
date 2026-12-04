from fractions import Fraction as F
from decimal import Decimal as Dm, getcontext
getcontext().prec=60
print(101**5, 2626**3, 101**5<2626**3, 101*26, 101**2, 26**3)
print("P6(100)", 4**3*101**2-104**3)
# literal frozen formula at D=6,r=1,a=10 with symbolic A cancels: compute with A=Fraction(7,3), pi placeholder cancels
for Acal in [F(1),F(7,3),F(10**6)]:
    D=6; r=F(1); a=F(10); pi=F(355,113)
    M=Acal*(D-2)/(16*pi)*(r**2+a**2)*r**(D-5)
    BL=16*pi*M/((D-2)*Acal)
    BR=(D-1)*((Acal*(r**2+a**2)*r**(D-4))*r/(D-1)*(1+a**2/((D-2)*r**2)))/Acal
    print(M>0,BL,BR)
# general reduction check with rationals, D=6..12 (integer exponents)
import random
for D in range(4,13):
  for _ in range(5):
    r=F(random.randint(1,9),random.randint(1,9)); a=F(random.randint(-20,20),random.randint(1,5)); x=a*a/(r*r)
    BL=(r**2+a**2)*r**(D-5); BR=(r**2+a**2)*r**(D-4)*r*(1+a**2/((D-2)*r**2))
    assert BL==r**(D-3)*(1+x) and BR==r**(D-1)*(1+x)*(1+x/(D-2))
    # LHS>=RHS <=> BL^(D-1) >= BR^(D-3)  (raise to (D-1)(D-3))
    lhs = BL**(D-1) >= BR**(D-3)
    P = (D-2)**(D-3)*(1+x)**2 - (D-2+x)**(D-3)
    assert lhs == (P>=0), (D,r,a)
print("reductions ok")
def f(x,D): return (1+x)**(Dm(2)/(D-3)) - 1 - x/(D-2)
for D in range(6,21):
    p=Dm(2)/(D-3); c=Dm(1)/(D-2)
    xs=(p/c)**(1/(1-p))-1
    lo,hi=xs,Dm(10**6)
    assert f(lo,D)>0 and f(hi,D)<0
    for _ in range(250):
        m=(lo+hi)/2
        if f(m,D)>0: lo=m
        else: hi=m
    print(D, float(xs), float(lo))
print(26+6*Dm(21).sqrt())
# exact checks at closed forms via polynomial
y=F(8); print((y-1)*(y-8)*(y+27), 343*y-(y+6)**3)
print(25*(1+15)-(5+15)**2)
