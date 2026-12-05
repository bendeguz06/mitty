"""Check R^12 = W^3/(27 N^4 Xa^2 Xb^2) against the statement formulas at random rational points (exact),
including the scaling invariance r+ -> 1."""
import random
from fractions import Fraction as Fr
from exact_checks import formulas
from poly import F, W, N, ev, Xa, Xb
random.seed(2)
ok=0; n=50
for _ in range(n):
    r=Fr(random.randint(1,30),random.randint(1,9)); g=Fr(random.randint(1,30),random.randint(1,20))
    a=Fr(random.randint(-99,99),100)/g; b=Fr(random.randint(-99,99),100)/g; q=Fr(random.randint(-50,50),random.randint(1,9))
    A,V,_,_=formulas(r,a,b,q,g)
    R12=(2*V)**3/(A/2)**4
    vals=(a/r,b/r,q/r**2,(g*r)**2)
    R12b=ev(W,vals)**3/(27*ev(N,vals)**4*ev(Xa,vals)**2*ev(Xb,vals)**2)
    ok+= (R12==R12b)
print(f"R^12 identity (with scaling r+->1): {ok}/{n}")
print("number of monomials in F:",len(F), " max total degree:",max(sum(k) for k in F))
