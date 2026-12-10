from base import *
x,w=sp.symbols('x w',nonnegative=True)
W,N,F=Fpoly(1,a,a,q,sp.sqrt(G))
F=sp.expand(F)
Fx=sp.expand(F.subs(G,w/a**2))
Fx=sp.expand(sp.simplify(Fx))
print(Fx.has(1/a))
Fx=sp.expand(Fx.subs(a,sp.sqrt(x)))
print(sp.factor(Fx))
