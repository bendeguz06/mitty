from sympy import *
r,a,b,q,g=symbols('r a b q g',positive=True)
Xa=1-a**2*g**2; Xb=1-b**2*g**2
m=((r**2+a**2)*(r**2+b**2)*(1+g**2*r**2)+q**2+2*a*b*q)/(2*r**2)
E=(m*pi*(2*Xa+2*Xb-Xa*Xb)+2*pi*q*a*b*g**2*(Xa+Xb))/(4*Xa**2*Xb**2)
D=(r**2+a**2)*(r**2+b**2)+a*b*q
S=pi**2*D/(2*Xa*Xb*r)
Ja=pi*(2*a*m+q*b*(1+a**2*g**2))/(4*Xa**2*Xb)
Jb=pi*(2*b*m+q*a*(1+b**2*g**2))/(4*Xb**2*Xa)
Q=sqrt(3)*pi*q/(4*Xa*Xb)
T=(r**4*(1+g**2*(2*r**2+a**2+b**2))-(a*b+q)**2)/(2*pi*r*D)
Phi=sqrt(3)*q*r**2/D
Oa=(a*(r**2+b**2)*(1+g**2*r**2)+b*q)/D
Ob=(b*(r**2+a**2)*(1+g**2*r**2)+a*q)/D
G=g**2
V=(pi**2*(r**2+a**2)*(r**2+b**2)*(3*r**2+(a**2+b**2)*(1-2*G*r**2)+a**2*b**2*G*(G*r**2-2))/(6*Xa**2*Xb**2*r**2)
 - pi**2*a*b*q*(-2*r**2+(a**2+b**2)*(G*r**2-1)+2*a**2*b**2*G)/(3*Xa**2*Xb**2*r**2)
 + pi**2*q**2*(a**2+b**2-2*a**2*b**2*G)/(6*Xa**2*Xb**2*r**2))
P=3*g**2/(4*pi)
import random
for x in [r,a,b,q,g]:
  expr=diff(E,x)-T*diff(S,x)-Oa*diff(Ja,x)-Ob*diff(Jb,x)-Phi*diff(Q,x)-V*diff(P,x)
  vals={r:Rational(13,10),a:Rational(3,10),b:Rational(-1,2),q:Rational(7,10),g:Rational(4,5)}
  print(x, nsimplify(expr.subs(vals)), simplify(expr))
