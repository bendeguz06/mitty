import sympy as sp
a,b,q,G,r,g=sp.symbols('a b q G r g',real=True)
Xa=1-G*a**2; Xb=1-G*b**2; al=1+a**2; be=1+b**2; s=a**2+b**2; P=a**2*b**2
N=al*be+a*b*q
W=al*be*(3+s*(1-2*G)+P*G*(G-2)) - 2*a*b*q*(-2+s*(G-1)+2*P*G) + q**2*(s-2*P*G)
u=al*be*Xa*Xb; Xq=al**2+(al*b+a*q)**2; Yq=be**2+(be*a+b*q)**2
v=Xb*Xq; w=Xa*Yq
print('W=u+v+w:', sp.expand(W-(u+v+w)))
print('identity:', sp.expand(al*be*Xq*Yq-N**4 - q**2*(s*N**2+P*q**2)))
# check W against V with general r (homogeneity): V*6*Xa^2Xb^2 r^2/pi^2 at r=1 == ... 
Xa2=1-a**2*g**2; Xb2=1-b**2*g**2
Vn=((r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*g**2*r**2)+a**2*b**2*g**2*(g**2*r**2-2))
     -2*a*b*q*(-2*r**2+(a**2+b**2)*(g**2*r**2-1)+2*a**2*b**2*g**2)
     +q**2*(a**2+b**2-2*a**2*b**2*g**2))   # = 6 Xa^2Xb^2 r^2 V/pi^2
print('W at r=1 vs V numerator:', sp.expand(Vn.subs(r,1).subs(g**2,G)-W))
# general-r scaling check: R^12 = (2V/pi^2)^3 (2pi^2/A)^4
V=sp.pi**2*Vn/(6*Xa2**2*Xb2**2*r**2); A=2*sp.pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(Xa2*Xb2*r)
R12=(2*V/sp.pi**2)**3*(2*sp.pi**2/A)**4
lam=sp.Rational(7,3)
vals={r:sp.Rational(3,2),a:sp.Rational(1,3),b:-sp.Rational(2,5),q:sp.Rational(5,4),g:sp.Rational(1,2)}
sc={r:vals[r]*lam,a:vals[a]*lam,b:vals[b]*lam,q:vals[q]*lam**2,g:vals[g]/lam}
print('scaling invariance:', sp.simplify(R12.subs(vals)-R12.subs(sc)))
