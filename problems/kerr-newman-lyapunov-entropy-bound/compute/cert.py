from poly import *
import random
from fractions import Fraction as Fr
xm1=lin((1,X),(-1,ONE)); 
A=lin((3,X),(-4,P)); B=lin((1,X),(-1,P)); C=lin((1,mul(X,X)),(3,X),(-2,P)); Q4=lin((4,ONE),(-1,P))
F=add(sc(mul(B,mul(C,C)),4), sc(mul(pw(xm1,2),mul(A,Q4)),27),-1)
def show(a):
    for j in range(0,5):
        row={(i,jj):v for (i,jj),v in a.items() if jj==j}
        if row: print(" p^%d:"%j, " + ".join(f"({v})x^{i}" for (i,jj),v in sorted(row.items())))
print("F ="); show(F)
# sufficient inequality: 27 l2 (4-p) <=4  <=> F>=0 ; 4 l2(4-p)<=1 is weaker (F/ (27/4)...)
