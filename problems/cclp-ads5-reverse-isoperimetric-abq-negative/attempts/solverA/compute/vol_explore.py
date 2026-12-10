import sympy as sp, random
y,a,b,q,G=sp.symbols('y a b q G')  # G = g^2
u,v=a**2,b**2; s=u+v
K0=(y+u)*(y+v)*(3*y+s*(1-2*G*y)+u*v*G*(G*y-2))
W1=-2*y+s*(G*y-1)+2*u*v*G
K2=s-2*u*v*G
W=sp.expand(K0-2*a*b*q*W1+q**2*K2)
D=sp.expand(K0*K2-u*v*W1**2)
print('Dprime factor:',sp.factor(D))
# ratio sup uvW1^2/(K0K2) numerically, y=1
import math
f=sp.lambdify((a,b,G),(u*v*W1**2/(K0*K2)).subs(y,1))
best=0
for i in range(200000):
    g=10**random.uniform(-3,3); al=random.uniform(-1,1); be=random.uniform(-1,1)
    if random.random()<0.3: al=math.copysign(1-10**random.uniform(-8,0),al)
    if random.random()<0.3: be=math.copysign(1-10**random.uniform(-8,0),be)
    r=f(al/math.sqrt(g),be/math.sqrt(g),g)
    if r>best: best=r;arg=(al,be,g)
print(best,arg)
