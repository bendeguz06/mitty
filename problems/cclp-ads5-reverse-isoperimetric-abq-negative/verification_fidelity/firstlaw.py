import sympy as sp
r,a,b,q,g=sp.symbols('r a b q g',positive=True)
G=g**2
Xa=1-a**2*G; Xb=1-b**2*G
pi=sp.pi
m=((r**2+a**2)*(r**2+b**2)*(1+G*r**2)+q**2+2*a*b*q)/(2*r**2)
E=(m*pi*(2*Xa+2*Xb-Xa*Xb)+2*pi*q*a*b*G*(Xa+Xb))/(4*Xa**2*Xb**2)
S=pi**2*((r**2+a**2)*(r**2+b**2)+a*b*q)/(2*Xa*Xb*r)
Ja=pi*(2*a*m+q*b*(1+a**2*G))/(4*Xa**2*Xb)
Jb=pi*(2*b*m+q*a*(1+b**2*G))/(4*Xb**2*Xa)
Q=sp.sqrt(3)*pi*q/(4*Xa*Xb)
D=(r**2+a**2)*(r**2+b**2)+a*b*q
T=(r**4*(1+G*(2*r**2+a**2+b**2))-(a*b+q)**2)/(2*pi*r*D)
Phi=sp.sqrt(3)*q*r**2/D
Oa=(a*(r**2+b**2)*(1+G*r**2)+b*q)/D
Ob=(b*(r**2+a**2)*(1+G*r**2)+a*q)/D
Lam=-4*G
vars_=[r,a,b,q]
for v in vars_:
    form=sp.diff(E,v)-T*sp.diff(S,v)-Oa*sp.diff(Ja,v)-Ob*sp.diff(Jb,v)-Phi*sp.diff(Q,v)
    print(v, sp.simplify(form))
form_g=sp.diff(E,g)-T*sp.diff(S,g)-Oa*sp.diff(Ja,g)-Ob*sp.diff(Jb,g)-Phi*sp.diff(Q,g)
Theta=sp.simplify(form_g/sp.diff(Lam,g))
V=sp.simplify(-16*pi*Theta/3)
Vst=(pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*G*r**2)+a**2*b**2*G*(G*r**2-2))/(6*Xa**2*Xb**2*r**2)
     -pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(G*r**2-1)+2*a**2*b**2*G)/(3*Xa**2*Xb**2*r**2)
     +pi**2*q**2*(a**2+b**2-2*a**2*b**2*G)/(6*Xa**2*Xb**2*r**2))
print('V - Vstatement =', sp.simplify(V-Vst))
# CGKP Theta expression with Theta0 interpreted with CCLP m
def Theta0_with(mm):
    return (mm*2*pi**2/(8*pi*Xa*Xb))*(1/Xa+1/Xb+1-3/(1+G*r**2))/Lam
extra=-a*b*q*pi/(16*Xa**2*Xb**2*r**2)*(2*r**2+a**2+b**2-G*(r**2*(a**2+b**2)+2*a**2*b**2)) - pi*q**2*(a**2+b**2-2*a**2*b**2*G)/(32*Xa**2*Xb**2*r**2)
mK=(r**2+a**2)*(r**2+b**2)*(1+G*r**2)/(2*r**2)
for name,mm in [('Theta0 with Kerr m',mK),('Theta0 with CCLP m',m)]:
    Th=Theta0_with(mm)+extra
    print(name, ' V_cgkp - Vfirstlaw =', sp.simplify(-16*pi*Th/3 - V))
# A
A=4*S
print('A', sp.simplify(A-2*pi**2*D/(Xa*Xb*r)))
