import sympy as sp
r,a,b,q,G=sp.symbols('r a b q G',real=True)
Xa=1-a**2*G; Xb=1-b**2*G
pi=sp.pi
A=2*pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(Xa*Xb*r)
V=(pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*G*r**2)+a**2*b**2*G*(G*r**2-2))/(6*Xa**2*Xb**2*r**2)
  - pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(G*r**2-1)+2*a**2*b**2*G)/(3*Xa**2*Xb**2*r**2)
  + pi**2*q**2*(a**2+b**2-2*a**2*b**2*G)/(6*Xa**2*Xb**2*r**2))
R12=(2*V/pi**2)**3*(2*pi**2/A)**4
# r=1 normal form
al=1+a**2; be=1+b**2; s=a**2+b**2; P=a**2*b**2
N=al*be+a*b*q
W=al*be*(3+s*(1-2*G)+P*G*(G-2)) - 2*a*b*q*(-2+s*(G-1)+2*P*G) + q**2*(s-2*P*G)
print("R12 normal form:", sp.simplify(R12.subs(r,1) - W**3/(27*N**4*Xa**2*Xb**2)))
u=al*be*Xa*Xb; Xq=al**2+(al*b+a*q)**2; Yq=be**2+(be*a+b*q)**2
v=Xb*Xq; w=Xa*Yq
print("W-(u+v+w):", sp.expand(W-(u+v+w)))
print("step3:", sp.expand(al*be*Xq*Yq - N**4 - q**2*(s*N**2+P*q**2)))
# general r homogeneous version
al_=r**2+a**2; be_=r**2+b**2
N_=al_*be_+a*b*q
u_=al_*be_*Xa*Xb; Xq_=al_**2+(al_*b+a*q)**2; Yq_=be_**2+(be_*a+b*q)**2
# guess general: W_ r^? ; test R12 = (u+v+w)^3/(27 N^4 Xa^2Xb^2) * r^k ?
cand=(u_*r**2+Xb*Xq_*r**0+Xa*Yq_)  # placeholder
print("R12*(27N^4Xa^2Xb^2) at general r vs r=1 scaled:")
lam=sp.symbols('lam',positive=True)
sc={r:lam*r,a:lam*a,b:lam*b,q:lam**2*q,G:G/lam**2}
print("scale invariance:", sp.simplify(R12.subs(sc,simultaneous=True)-R12))
