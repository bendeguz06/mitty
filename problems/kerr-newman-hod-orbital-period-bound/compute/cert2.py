from fractions import Fraction as F
import random
random.seed(5)
ok1=ok2=True; mn=None
for _ in range(20000):
    a=F(random.randint(-2000,2000),1000); Q2=F(random.randint(-500,3000),1000); r=F(random.randint(1,9000),1000)
    P=r**4+(a*a-4)*r*r+(2-a)**2*(2*r-Q2)
    u=1-a;s=r-1
    P0=u**4+4*u*u*s+(a*a+2)*s*s+4*s**3+s**4
    ok1&= P==P0+(2-a)**2*(1-a*a-Q2)
# g identity: g(r)=2r^2-(2-a)(2r-Q2); g(r_+) = a(2r_+-2a-Q2) when r_+^2=2r_+-a^2-Q2 ; check g(r)-g(rp) algebraic via Delta
    # g(r) = 2*Delta + a*(2r-2a-Q2) - ... verify: 2*Delta = 2r^2-4r+2a^2+2Q2
    Delta=r*r-2*r+a*a+Q2
    ok2&= 2*r*r-(2-a)*(2*r-Q2)==2*Delta+a*(2*r-2*a-Q2)
print(ok1,ok2)
