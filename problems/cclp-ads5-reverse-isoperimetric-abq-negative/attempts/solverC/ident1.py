import sympy as sp
from defs import *
u,v=a**2,b**2
x2=(1+u)**2+(b*(1+u)-a*Q)**2
y2=(1+v)**2+(a*(1+v)-b*Q)**2
Wd=Xb*x2+Xa*y2+(1+u)*(1+v)*Xa*Xb
print('W identity:',sp.expand(W-Wd)==0)
D=sp.factor(sp.expand((1+u)*(1+v)*x2*y2-N**4))
print(D)
