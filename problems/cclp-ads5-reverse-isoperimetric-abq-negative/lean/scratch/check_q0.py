"""q = 0 slice: F(q=0) = (rp^2+a^2)^3 (rp^2+b^2)^3 (g^2 rp^2+1)^2 K. Is K >= 0 for rp=1, G=g^2>0, u=Ga^2, v=Gb^2 in [0,1),
with or without the q=0 horizon condition B = 1 + G(2+s) - a^2 b^2 >= 0 ?"""
import sympy as sp, random
a,b,g,rp,G,u,v=sp.symbols('a b g rp G u v',positive=True)
K=(a**6*b**6*g**8*rp**2 - 8*a**6*b**6*g**6 - 6*a**6*b**4*g**6*rp**2 + 12*a**6*b**4*g**4 + 12*a**6*b**2*g**4*rp**2 - 6*a**6*b**2*g**2 - 8*a**6*g**2*rp**2 + a**6 - 6*a**4*b**6*g**6*rp**2 + 12*a**4*b**6*g**4 + 6*a**4*b**4*g**4*rp**2 - 12*a**4*b**4*g**2 - 6*a**4*b**2*g**2*rp**2 + 3*a**4*b**2 + 9*a**4*rp**2 + 12*a**2*b**6*g**4*rp**2 - 6*a**2*b**6*g**2 - 6*a**2*b**4*g**2*rp**2 + 3*a**2*b**4 - 9*a**2*b**2*rp**2 - 8*b**6*g**2*rp**2 + b**6 + 9*b**4*rp**2)
Kuv=sp.expand(K.subs({rp:1,a:sp.sqrt(u/G),b:sp.sqrt(v/G),g:sp.sqrt(G)})*G**3)
print("G^3 K(rp=1) in u,v,G:",sp.collect(Kuv,G))
random.seed(1); mn=None; mnH=None
for _ in range(30000):
    U=sp.Rational(random.randint(0,1000),1001); V=sp.Rational(random.randint(0,1000),1001); GG=sp.Rational(random.randint(1,10**5),random.randint(1,10**5))
    val=Kuv.subs({u:U,v:V,G:GG})
    H=1+GG*2+U+V-U*V/GG**2  # G^0: 1+G(2+s)-a^2b^2 with s=(u+v)/G, a^2b^2=uv/G^2
    rel=val/((U+V+GG)**3+1)
    if mn is None or rel<mn[0]: mn=(rel,U,V,GG,H>=0)
    if H>=0 and (mnH is None or rel<mnH[0]): mnH=(rel,U,V,GG)
print("min K/scale (no horizon cond):",float(mn[0]),mn[1:])
print("min K/scale (with q=0 horizon cond):",float(mnH[0]),mnH[1:])
