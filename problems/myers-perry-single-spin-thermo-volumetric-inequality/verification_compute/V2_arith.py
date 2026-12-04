from fractions import Fraction as F
import math
print(101**5, 2626**3, 101**5<2626**3, 101**2, 26**3, 101*26)
print('P6(100)=',64*(101)**2-104**3)
# literal Lean expression at witness, various A
for Acal in [1e-3,1.0,7.3,1e5]:
    D=6.0;r=1.0;a=10.0;pi=math.pi
    T=((D-3)*r**2+(D-5)*a**2)/(4*pi*r*(r**2+a**2))
    M=Acal*(D-2)/(16*pi)*(r**2+a**2)*r**(D-5)
    L=(16*pi*M/((D-2)*Acal))**(1/(D-3))
    R=((D-1)*((Acal*(r**2+a**2)*r**(D-4))*r/(D-1)*(1+a**2/((D-2)*r**2)))/Acal)**(1/(D-1))
    print(Acal,T>0,M>0,L,R,not(L>=R))
# thresholds by bisection
def f(x,D): return (1+x)**(2/(D-3))-1-x/(D-2)
for D in range(6,13):
    # find sign change beyond critical point
    p=2/(D-3);c=1/(D-2); xs=(p/c)**(1/(1-p))-1
    lo,hi=xs,1e6
    for _ in range(200):
        mid=(lo+hi)/2
        if f(mid,D)>0: lo=mid
        else: hi=mid
    print(D,'x*=',xs,'x_D=',lo, 'f(0.5x*)>0',f(xs/2,D)>0)
print('26+6sqrt21=',26+6*math.sqrt(21))
# exact checks of factorisations
for y in range(-5,6):
    assert 64*y*y-(y+3)**3 == -((y-1)*(y*y-54*y-27))
    assert 343*y-(y+6)**3 == -((y-1)*(y-8)*(y+27))
print('factorisations ok; D7: f(15)=',f(15,7),'D9 f(7)=',f(7,9))
# check x_6 exactly: y=27+6sqrt21 root of y^2-54y-27
y=27+6*math.sqrt(21); print(y*y-54*y-27)
# check exact threshold region sign at x rational around x6 via P6
P6=lambda x: 64*(1+x)**2-(4+x)**3
print(P6(F(53)), P6(F(54)))
# ultraspinning region claim from statement: x_D > (D-3)/(D-5)?
