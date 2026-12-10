# Exact certificate check for cclp-rii-core-poly (general rp, g, a, b, q).
from base import *
W,N,F=Fpoly(rp,a,b,q,g)
x,y=a**2,b**2
Xa=1-g**2*x; Xb=1-g**2*y; X=Xa*Xb
N0=(rp**2+x)*(rp**2+y); D=N0
U1=Xb*N**2/(rp**2+y)
U2=Xa*N**2/(rp**2+x)
U3=rp**2*N0*X
R=sp.factor(sp.together(W-U1-U2-U3))
print('R =',R)
Rclaim=q**2*(rp**2*(x-y)**2 + y*(rp**2+x)*Xa*rp**2 + x*(rp**2+y)*Xb*rp**2)/D
print('R == Rclaim:', sp.simplify(W-U1-U2-U3-Rclaim)==0)
print('U1*U2*U3 == rp^2 N^4 X^2:', sp.simplify(U1*U2*U3-rp**2*N**4*X**2)==0)
