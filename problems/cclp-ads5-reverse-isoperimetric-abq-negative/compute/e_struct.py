"""(e) structural observations on F = W^3 - 27 N^4 Xa^2 Xb^2 (r+=1), sympy. Run from compute/ dir."""
import sympy as sp
from poly import F as Fd, VARS
a,b,q,G=sp.symbols('a b q G')
F=sum(sp.Rational(c.numerator,c.denominator)*a**k[0]*b**k[1]*q**k[2]*G**k[3] for k,c in Fd.items())
print("terms",len(sp.Poly(F,a,b,q,G).terms()))
print("degree in q:",sp.degree(F,q)," in G:",sp.degree(F,G))
Fg0=sp.factor(F.subs(G,0)); print("F at G=0 (ungauged):",Fg0)
Fab=sp.factor(F.subs(b,a)); print("F at a=b: factor structure (truncated):",str(Fab)[:800])
# F at q=0 (Kerr-AdS)
print("F(q=0):",sp.factor(F.subs(q,0)))
# extremal T=0 : H = 1+G(2+a^2+b^2)-(ab+q)^2=0 -> G = ((ab+q)^2-1)/(2+a^2+b^2)
H=1+G*(2+a**2+b**2)-(a*b+q)**2
Gs=sp.solve(H,G)[0]
Fe=sp.factor(sp.together(F.subs(G,Gs)))
print("F on T=0 (G eliminated), numerator factors:")
num,den=sp.fraction(Fe); print(" den:",sp.factor(den)); print(" num factors:",[ (str(f)[:200],m) for f,m in sp.factor_list(num)[1]])
# a=b=0 locus
print("F(a=0,b=0):",sp.factor(F.subs({a:0,b:0})))
print("F(b=0):",sp.factor(F.subs(b,0)))
