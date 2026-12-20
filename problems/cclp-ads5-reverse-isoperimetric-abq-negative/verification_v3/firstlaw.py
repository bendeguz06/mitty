import sympy as sp, random
r,a,b,q,g=sp.symbols('r a b q g',real=True)
pi=sp.pi
Xa=1-a**2*g**2; Xb=1-b**2*g**2
m=((r**2+a**2)*(r**2+b**2)*(1+g**2*r**2)+q**2+2*a*b*q)/(2*r**2)
E=(m*pi*(2*Xa+2*Xb-Xa*Xb)+2*pi*q*a*b*g**2*(Xa+Xb))/(4*Xa**2*Xb**2)
S=pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(2*Xa*Xb*r)
Ja=pi*(2*a*m+q*b*(1+a**2*g**2))/(4*Xa**2*Xb)
Jb=pi*(2*b*m+q*a*(1+b**2*g**2))/(4*Xb**2*Xa)
Q=sp.sqrt(3)*pi*q/(4*Xa*Xb)
P=3*g**2/(4*pi)
X=[S,Ja,Jb,Q,P]; vars_=[r,a,b,q,g]
Jac=sp.Matrix([[sp.diff(Xi,v) for Xi in X] for v in vars_])  # rows: d/dvar
gE=sp.Matrix([sp.diff(E,v) for v in vars_])
N=(r**2+a**2)*(r**2+b**2)+a*b*q
Tc=(r**4*(1+g**2*(2*r**2+a**2+b**2))-(a*b+q)**2)/(2*pi*r*N)
Tstmt=(r**4*(1+g**2*(r**2+a**2+b**2))-(a*b+q)**2)/(2*pi*r*N)
Om_a=(a*(r**2+b**2)*(1+g**2*r**2)+b*q)/N
Om_b=(b*(r**2+a**2)*(1+g**2*r**2)+a*q)/N
Phi=sp.sqrt(3)*q*r**2/N
D=Xa**2*Xb**2*r**2
Vst=(pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*g**2*r**2)+a**2*b**2*g**2*(g**2*r**2-2))/(6*D)
     -pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(g**2*r**2-1)+2*a**2*b**2*g**2)/(3*D)
     +pi**2*q**2*(a**2+b**2-2*a**2*b**2*g**2)/(6*D))
# exact rational check at random points
for trial in range(6):
    vals={r:sp.Rational(random.randint(1,30),10),a:sp.Rational(random.randint(-9,9),13),b:sp.Rational(random.randint(-9,9),11),q:sp.Rational(random.randint(-40,40),7),g:sp.Rational(random.randint(1,12),13)}
    Jn=Jac.subs(vals); gn=gE.subs(vals)
    y=Jn.LUsolve(gn); y=[sp.nsimplify(sp.simplify(t)) for t in y]
    print(vals, [sp.simplify(y[0]-Tc.subs(vals)), sp.simplify(y[0]-Tstmt.subs(vals)), sp.simplify(y[1]-Om_a.subs(vals)), sp.simplify(y[2]-Om_b.subs(vals)), sp.simplify(y[3]-Phi.subs(vals)), sp.simplify(y[4]-Vst.subs(vals))])
