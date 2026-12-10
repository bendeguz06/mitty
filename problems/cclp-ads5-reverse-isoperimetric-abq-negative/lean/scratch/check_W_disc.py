"""Is W > 0 for every real q (no horizon/sign condition)? r+ = 1, u = G a^2, v = G b^2 in (0,1), G = g^2 > 0.
W = K0 + K1 q + K2 q^2 with K0 > 0 and K2 > 0 (shown by hand); test sign of disc = K1^2 - 4 K0 K2 by sympy + scan."""
import sympy as sp, random
a,b,G=sp.symbols('a b G',positive=True)
s=a**2+b**2;p=a**2*b**2
K0=(1+a**2)*(1+b**2)*(3+s*(1-2*G)+p*G*(G-2))
K1=-2*a*b*(-2+s*(G-1)+2*p*G)
K2=s-2*p*G
disc=sp.expand(K1**2-4*K0*K2)
u,v=sp.symbols('u v',positive=True)
d_uv=sp.factor(sp.expand(disc.subs({a:sp.sqrt(u/G),b:sp.sqrt(v/G)})*G**4))
print("G^4*disc in (u,v,G):",d_uv)
random.seed(3); mx=None
for _ in range(20000):
    U=sp.Rational(random.randint(1,999),1000); Vv=sp.Rational(random.randint(1,999),1000); GG=sp.Rational(random.randint(1,10**6),random.randint(1,10**6))
    val=d_uv.subs({u:U,v:Vv,G:GG})
    if mx is None or val>mx[0]: mx=(val,U,Vv,GG)
print("max G^4*disc over 20000 rational samples:",float(mx[0]),"at u,v,G=",mx[1:])
