# Exact symbolic verification of the AM-GM decomposition against the frozen target's F (general signs, general rp)
import sympy as sp, json, re, random
from fractions import Fraction as Fr
rp,a,b,q,g=sp.symbols('rp a b q g',real=True)
t=json.load(open('../../lean/core-poly.target.json'))
st=t['statement']
concl=st.split('→')[-1].strip()
assert concl.startswith('0 ≤ ')
Fs=concl[len('0 ≤ '):]
F=sp.sympify(Fs.replace('^','**'),locals=dict(rp=rp,a=a,b=b,q=q,g=g))
Xa=1-a**2*g**2; Xb=1-b**2*g**2
N=(rp**2+a**2)*(rp**2+b**2)+a*b*q
W=(rp**2+a**2)*(rp**2+b**2)*(3*rp**2+(a**2+b**2)*(1-2*g**2*rp**2)+a**2*b**2*g**2*(g**2*rp**2-2))-2*a*b*q*(-2*rp**2+(a**2+b**2)*(g**2*rp**2-1)+2*a**2*b**2*g**2)+q**2*(a**2+b**2-2*a**2*b**2*g**2)
print('F == W^3-27 rp^2 N^4 Xa^2 Xb^2:', sp.expand(F-(W**3-27*rp**2*N**4*Xa**2*Xb**2))==0)
x2=rp**2*(rp**2+a**2)**2+(b*(rp**2+a**2)+a*q)**2
y2=rp**2*(rp**2+b**2)**2+(a*(rp**2+b**2)+b*q)**2
T1=Xb*x2; T2=Xa*y2; T3=rp**2*(rp**2+a**2)*(rp**2+b**2)*Xa*Xb
print('(I1) W == T1+T2+T3:', sp.expand(W-(T1+T2+T3))==0)
D=q**2*(rp**2*(a**2+b**2)*N**2+rp**4*a**2*b**2*q**2)
print('(I2) (rp^2+a^2)(rp^2+b^2) x2 y2 == N^4 + D:', sp.expand((rp**2+a**2)*(rp**2+b**2)*x2*y2-(N**4+D))==0)
print('(I3) T1 T2 T3 == rp^2 Xa^2 Xb^2 (N^4+D):', sp.expand(T1*T2*T3-rp**2*Xa**2*Xb**2*(N**4+D))==0)
S=T1+T2+T3
amgm=(T1+T2+T3)**3-27*T1*T2*T3
print('(I4) F == [S^3-27 T1T2T3] + 27 rp^2 Xa^2 Xb^2 D:', sp.expand(F-(amgm+27*rp**2*Xa**2*Xb**2*D))==0)
# AM-GM SOS: (x+y+z)^3-27xyz = (x+y+z)*((x-y)^2+(y-z)^2+(z-x)^2)/2 + 3*( ... )? check standard identity
x,y,z=sp.symbols('x y z')
lhs=(x+y+z)**3-27*x*y*z
cand=(x+y+z)**3-27*x*y*z
# Schur-free identity: (x+y+z)^3-27xyz = (x+y+z)((x-y)^2+(y-z)^2+(z-x)^2)/2*... test known: x^3+y^3+z^3-3xyz=(x+y+z)((x-y)^2+(y-z)^2+(z-x)^2)/2
e=sp.expand(lhs-( (x+y+z)*((x-y)**2+(y-z)**2+(z-x)**2)/2 + 3*(x*(y-z)**2+y*(z-x)**2+z*(x-y)**2) ))
print('(I5) (x+y+z)^3-27xyz == (x+y+z)*sum(x-y)^2/2 + 3*sum x(y-z)^2:', e==0)
# random exact rational spot checks of F>=0 for arbitrary signs with a^2g^2<1,b^2g^2<1
random.seed(0)
f=sp.lambdify((rp,a,b,q,g),F,'sympy')
mn=None
for i in range(300):
    G=Fr(random.randint(1,400),random.randint(1,400))
    gg=Fr(random.randint(1,50),random.randint(1,50))
    aa=Fr(random.randint(-99,99),100)/gg; bb=Fr(random.randint(-99,99),100)/gg
    qq=Fr(random.randint(-10**4,10**4),random.randint(1,100))
    r=Fr(random.randint(1,100),random.randint(1,100))
    val=f(sp.Rational(r),sp.Rational(aa),sp.Rational(bb),sp.Rational(qq),sp.Rational(gg))
    assert val>=0
print('300 random rational points (any sign of abq, no horizon cond): all F>=0')
