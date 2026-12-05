# V2: independent exact checks of identities I0,I2,I3,I-lc,I4,I7,I8,I5 (stdlib Fractions)
from fractions import Fraction as F
import random
random.seed(7)
def rnd(): return F(random.randint(-400,400), random.randint(1,97))
bad=0
for _ in range(4000):
    M,a,Q,r,x,a2,Q2=[rnd() for _ in range(7)]
    if r==0: continue
    g=2*M*r-Q*Q; ge=2*M*r-M*M+a*a; e=M*M-a*a-Q*Q; u=r-M; b=M-a; X=r+M
    P=lambda x,a=a,g=g: r*r*(x*x-r*r-a*a)-g*(x-a)**2
    Pe=lambda x: r*r*(x*x-r*r-a*a)-ge*(x-a)**2
    # I0 with pi symbolic replaced by rational p
    p=F(355,113); T=2*p*x
    lhs=-(1-g/r**2)*T**2-4*p*a*g/r**2*T+4*p**2*(r*r+a*a+a*a*g/r**2)
    bad+= r*r*lhs != -4*p*p*P(x)
    bad+= P(x)!=Pe(x)-e*(x-a)**2
    bad+= Pe(X)!= -b*b*(2*u*u+2*u*b+2*M*u+b*b)
    dPe=lambda x: 2*(r*r-ge)*x+2*a*ge
    bad+= dPe(X)!= 2*u*(r*r-b*b)+2*a*b*b
    bad+= r*r-ge != u*u-a*a
    bad+= Pe(0)!= -(r**4+a*a*r*r+a*a*ge)
    y=x-a
    bad+= P(x,a2)-P(x,a) != (a2-a)*(2*(g*y-a*r*r)-(r*r+g)*(a2-a))
    Pr=2*r*x*x-4*r**3-2*a*a*r-2*M*(x-a)**2
    bad+= r*Pr/2-P(x) != (M*r-Q*Q)*y*y-r**4
    # finite-diff-free check of Pr: derivative of P in r is polynomial; compare by exact symmetric difference (P is quartic in r)
    h=F(1,1000)
    def Pat(rr): gg=2*M*rr-Q*Q; return rr*rr*(x*x-rr*rr-a*a)-gg*(x-a)**2
    # exact derivative of quartic via 5-point stencil is exact for degree<=4
    d=(Pat(r-2*h)-8*Pat(r-h)+8*Pat(r+h)-Pat(r+2*h))/(12*h)
    bad+= d!=Pr
    # Q-shift
    bad+= (r*r*(x*x-r*r-a*a)-(2*M*r-Q2*Q2)*(x-a)**2) - P(x) != (Q2*Q2-Q*Q)*(x-a)**2
    # disc
    bad+= (a*g)**2+(r*r-g)*(r**4+a*a*r*r+a*a*g) != r**4*(r*r-g+a*a)
print("identity failures:",bad)
