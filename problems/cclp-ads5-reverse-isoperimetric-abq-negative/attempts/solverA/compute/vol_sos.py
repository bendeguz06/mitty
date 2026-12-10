import sympy as sp
y,a,b,q,G=sp.symbols('y a b q G')
u,v=a**2,b**2; s=u+v
K0=(y+u)*(y+v)*(3*y+s*(1-2*G*y)+u*v*G*(G*y-2))
W1=-2*y+s*(G*y-1)+2*u*v*G
K2=s-2*u*v*G
W=sp.expand(K0-2*a*b*q*W1+q**2*K2)
Xa=1-a**2*G; Xb=1-b**2*G
R=sp.expand(W-Xb*(a*q+b*(y+a**2))**2-Xa*(b*q+a*(y+b**2))**2)
print(sp.factor(R))
