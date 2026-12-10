from base import *
x,y,t=sp.symbols('x y t',positive=True)
W,N,F=Fpoly(1,a,b,-p,sp.sqrt(G))
W=sp.expand(W); N=sp.expand(N)
Q,R=sp.div(sp.Poly(W,p),sp.Poly(N,p))
print('Q=',sp.factor(Q.as_expr()))
print('R=',sp.factor(R.as_expr()))
X=(1-G*a**2)*(1-G*b**2)
u=[(1+a**2)*(1-G*b**2),(1+b**2)*(1-G*a**2),X]
print(sp.expand(W.subs(p,0)-(1+a**2)*(1+b**2)*sum(u)))
