from base import *
W,N,F=Fpoly(1,a,b,-p,sp.sqrt(G))
F=sp.expand(F)
P=sp.Poly(F,a,b,p,G)
print('terms',len(P.terms()), 'deg', P.total_degree(), [P.degree(v) for v in (a,b,p,G)])
# low-order in a,b: substitute a=e*A,b=e*B
e,A,B=sp.symbols('e A B')
Fe=sp.expand(F.subs({a:e*A,b:e*B}))
for k in range(0,5):
    c=sp.factor(Fe.coeff(e,k))
    print(k,c)
