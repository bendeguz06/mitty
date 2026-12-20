from sympy import *
a,b,q,G,r=symbols('a b q G r',real=True)
g=sqrt(G)
Xa=1-a**2*G; Xb=1-b**2*G
A=2*pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(Xa*Xb*r)
V=(pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*G*r**2)+a**2*b**2*G*(G*r**2-2))/(6*Xa**2*Xb**2*r**2)
 - pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(G*r**2-1)+2*a**2*b**2*G)/(3*Xa**2*Xb**2*r**2)
 + pi**2*q**2*(a**2+b**2-2*a**2*b**2*G)/(6*Xa**2*Xb**2*r**2))
V1=V.subs(r,1); A1=A.subs(r,1)
al=1+a**2; be=1+b**2
N=al*be+a*b*q
s=a**2+b**2;P=a**2*b**2
W=al*be*(3+s*(1-2*G)+P*G*(G-2))-2*a*b*q*(-2+s*(G-1)+2*P*G)+q**2*(s-2*P*G)
print(simplify(2*V1/pi**2 - W/(3*Xa**2*Xb**2)))
print(simplify(A1/(2*pi**2)-N/(Xa*Xb)))
Xq=al**2+(al*b+a*q)**2; Yq=be**2+(be*a+b*q)**2
print(expand(W-(al*be*Xa*Xb+Xb*Xq+Xa*Yq)))
print(expand(al*be*Xq*Yq-N**4-q**2*(s*N**2+P*q**2)))
# scaling check
lam=symbols('lam',positive=True)
R12=lambda V,A:(2*V/pi**2)**3/(A/(2*pi**2))**4
e=R12(V,A); e2=e.subs({r:lam*r,a:lam*a,b:lam*b,q:lam**2*q,G:G/lam**2},simultaneous=True)
print(simplify(e-e2))
