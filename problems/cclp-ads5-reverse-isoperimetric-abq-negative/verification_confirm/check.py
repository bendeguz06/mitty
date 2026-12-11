import sympy as sp, random
r,a,b,q,g=sp.symbols('r a b q g',real=True)
G=g**2
Xa=1-a**2*G; Xb=1-b**2*G
m=((r**2+a**2)*(r**2+b**2)*(1+G*r**2)+q**2+2*a*b*q)/(2*r**2)
E=(m*sp.pi*(2*Xa+2*Xb-Xa*Xb)+2*sp.pi*q*a*b*G*(Xa+Xb))/(4*Xa**2*Xb**2)
Ja=sp.pi*(2*a*m+q*b*(1+a**2*G))/(4*Xa**2*Xb)
Jb=sp.pi*(2*b*m+q*a*(1+b**2*G))/(4*Xb**2*Xa)
Q=sp.sqrt(3)*sp.pi*q/(4*Xa*Xb)
S=sp.pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(2*Xa*Xb*r)
P=3*G/(4*sp.pi)
Astat=2*sp.pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(Xa*Xb*r)
Vstat=(sp.pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*G*r**2)+a**2*b**2*G*(G*r**2-2))/(6*Xa**2*Xb**2*r**2)
  - sp.pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(G*r**2-1)+2*a**2*b**2*G)/(3*Xa**2*Xb**2*r**2)
  + sp.pi**2*q**2*(a**2+b**2-2*a**2*b**2*G)/(6*Xa**2*Xb**2*r**2))
vars_=[r,a,b,q,g]
JM=sp.Matrix([[sp.diff(F,v) for v in vars_] for F in [E,S,Ja,Jb,Q]])
JP=sp.Matrix([[sp.diff(F,v) for v in vars_] for F in [P,S,Ja,Jb,Q]])
print("A=4S:",sp.simplify(Astat-4*S))
random.seed(1)
for i in range(8):
    vals={r:sp.Rational(random.randint(5,30),10),a:sp.Rational(random.randint(-9,9),17),b:sp.Rational(random.randint(-9,9),19),q:sp.Rational(random.randint(-30,30),10),g:sp.Rational(random.randint(1,15),10)}
    if (1-vals[a]**2*vals[g]**2)<=0 or (1-vals[b]**2*vals[g]**2)<=0: continue
    dm=JM.subs(vals).det(); dp=JP.subs(vals).det()
    Vj=sp.nsimplify(sp.simplify(dm/dp))
    print(i, sp.simplify(Vj-Vstat.subs(vals)))
