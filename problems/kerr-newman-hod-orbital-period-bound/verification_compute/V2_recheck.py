# V2: exact (Fraction) recheck of the near-violation flagged by V2_stress (roundoff from A~0 in quadratic formula)
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
getcontext().prec=200
a=F(D('0.999999999999999999999208957620414808253883620636770501732826'))
Q=F(D('3.97754290884508685551647579998403407209693134750067341015246E-11'))
r=F(D('1.99999999999999999999920895774700276152321398726030565740075'))
M=F(1)
g=2*M*r-Q*Q
P=lambda x: r*r*(x*x-r*r-a*a)-g*(x-a)**2
print("a^2+Q^2<=1:",a*a+Q*Q<=1)
print("P(r+M) exact:",float(P(r+M)),"(<0 means no root at or below r+M boundary)")
print("lead coef r^2-g:",float(r*r-g))
# root via stable form N/D at 200 digits
Dd=lambda q: D(q.numerator)/D(q.denominator)
Delta=r*r-g+a*a
N=r**4+a*a*(r*r+g); den=Dd(r*r)*Dd(Delta).sqrt()+Dd(a*g)
x1=Dd(N)/den
print("x1-(r+M) at 200 digits (stable formula):",x1-Dd(r+M))
