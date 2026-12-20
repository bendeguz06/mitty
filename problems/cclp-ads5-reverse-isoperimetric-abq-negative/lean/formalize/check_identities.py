"""Sympy checks of the polynomial identities used by the Lean candidates (homogeneous in rp)."""
import sympy as sp
rp, a, b, q, g, pi = sp.symbols('rp a b q g pi')
y = rp**2; s = a**2 + b**2
Xa = 1 - a**2*g**2; Xb = 1 - b**2*g**2
al = rp**2 + a**2; be = rp**2 + b**2
N = al*be + a*b*q
W1 = 3*rp**2 + s*(1 - 2*g**2*rp**2) + a**2*b**2*g**2*(g**2*rp**2 - 2)
W2 = -2*rp**2 + s*(g**2*rp**2 - 1) + 2*a**2*b**2*g**2
W3 = a**2 + b**2 - 2*a**2*b**2*g**2
W = al*be*W1 - 2*a*b*q*W2 + q**2*W3
u = al*be*Xa*Xb*rp**2
Xq = al**2*rp**2 + (al*b + a*q)**2
Yq = be**2*rp**2 + (be*a + b*q)**2
v = Xb*Xq; w = Xa*Yq
D = q**2*((a**2 + b**2)*rp**2*N**2 + a**2*b**2*q**2*rp**4)
print("W = u+v+w:", sp.expand(W - (u + v + w)) == 0)
print("al be Xq Yq - N^4 = D:", sp.expand(al*be*Xq*Yq - N**4 - D) == 0)
U, V, Wv = sp.symbols('U V Wv')
S = U + V + Wv
cert = (S*((U - V)**2 + (V - Wv)**2 + (Wv - U)**2))/2 + 3*(U*(V - Wv)**2 + V*(Wv - U)**2 + Wv*(U - V)**2)
print("AMGM cert:", sp.expand(S**3 - 27*U*V*Wv - cert) == 0)
F = W**3 - 27*rp**2*N**4*Xa**2*Xb**2
# area-pos certificate
p = a*b; f1 = rp**4*(1 + g**2*(2*rp**2 + a**2 + b**2)) - (a*b + q)**2; f2 = -N
K = y**2 + 2*y*a**2 + a**4 + b**2*(2*y + s)*Xa
print("area cert:", sp.expand(y**2*K + p**2*f1 + f2**2 + 2*y*(y + s)*f2) == 0)
