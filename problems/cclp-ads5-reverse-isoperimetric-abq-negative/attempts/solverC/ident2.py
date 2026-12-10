import sympy as sp
from defs import *
u,v=sp.symbols('u v',positive=True)
x2=(1+u)**2+(b*(1+u)-a*Q)**2
y2=(1+v)**2+(a*(1+v)-b*Q)**2
D=sp.expand((1+a**2)*(1+b**2)*x2*y2-N**4)
E=sp.expand(sp.cancel(D/Q**2)).subs({a**2:u,b**2:v})
E=sp.expand(E.subs(u,a**2).subs(v,b**2))
P=sp.Poly(E,Q)
c2,c1,c0=[P.coeff_monomial(Q**k) for k in (2,1,0)]
for c in (c2,c1,c0): print(sp.factor(c))
disc=sp.factor(sp.expand(c1**2-4*c2*c0))
print('disc',disc)
