import sympy as sp, random
a,b,q,G,r=sp.symbols('a b q G r',real=True)
Xa=1-G*a**2; Xb=1-G*b**2; al=1+a**2; be=1+b**2; s=a**2+b**2; P=a**2*b**2
N=al*be+a*b*q
W=al*be*(3+s*(1-2*G)+P*G*(G-2))-2*a*b*q*(-2+s*(G-1)+2*P*G)+q**2*(s-2*P*G)
Xq=al**2+(al*b+a*q)**2; Yq=be**2+(be*a+b*q)**2
print('W=u+v+w:', sp.expand(W-(al*be*Xa*Xb+Xb*Xq+Xa*Yq)))
print('identity:', sp.expand(al*be*Xq*Yq-N**4-q**2*(s*N**2+P*q**2)))
# R^12 from statement A,V at general r, then compare with r=1 normal form via scaling
pi=sp.pi
g2=G
A=2*pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(Xa*Xb*r)
V=(pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*g2*r**2)+a**2*b**2*g2*(g2*r**2-2))/(6*Xa**2*Xb**2*r**2)
   -pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(g2*r**2-1)+2*a**2*b**2*g2)/(3*Xa**2*Xb**2*r**2)
   +pi**2*q**2*(a**2+b**2-2*a**2*b**2*g2)/(6*Xa**2*Xb**2*r**2))
R12=(4*V/(2*pi**2))**3*(2*pi**2/A)**4
print('R12(r=1) - W^3/(27N^4Xa^2Xb^2):', sp.simplify(R12.subs(r,1)-W**3/(27*N**4*Xa**2*Xb**2)))
lam=sp.Symbol('lam',positive=True)
sc=R12.subs({r:lam*r,a:lam*a,b:lam*b,q:lam**2*q,G:G/lam**2},simultaneous=True)
print('scaling invariance:', sp.simplify(sc-R12))
f=sp.lambdify((r,a,b,q,G),R12)
mn=10
for _ in range(200000):
    g=random.uniform(0,3); GG=g*g
    aa=random.uniform(-1,1)/max(g,1e-9)*0.999 if g>0.3 else random.uniform(-3,3)
    bb=random.uniform(-1,1)/max(g,1e-9)*0.999 if g>0.3 else random.uniform(-3,3)
    qq=random.uniform(-10,10)
    rr=random.uniform(0.05,3)
    Nn=(rr**2+aa**2)*(rr**2+bb**2)+aa*bb*qq
    if Nn<=0: continue
    v=f(rr,aa,bb,qq,GG)
    if v<mn: mn=v
print('min R^12 sampled (any sign abq, A>0):',mn)
