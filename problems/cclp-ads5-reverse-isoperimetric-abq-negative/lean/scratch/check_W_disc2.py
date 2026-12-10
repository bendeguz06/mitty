"""Coefficients of G^4 disc/(4G) = c2 G^2 + c1 G + c0 in (u,v) = (G a^2, G b^2) in (0,1)^2; substitute
u = 1 - U, v = 1 - V (U, V in (0,1)) and inspect signs."""
import sympy as sp
u,v,G,U,V=sp.symbols('u v G U V',positive=True)
expr=sp.sympify(open('problems/cclp-ads5-reverse-isoperimetric-abq-negative/lean/scratch/check_W_disc.out').read().split('G^4*disc in (u,v,G):')[1].split('\n')[0],locals={'u':u,'v':v,'G':G})
core=sp.expand(expr/(4*G))
P=sp.Poly(core,G)
for k,c in zip(range(P.degree(),-1,-1),P.all_coeffs()):
    cf=sp.factor(c); cUV=sp.expand(c.subs({u:1-U,v:1-V}))
    print(f"c{k} =",cf)
    print(f"   in U=1-u,V=1-v:",sp.factor(cUV))
