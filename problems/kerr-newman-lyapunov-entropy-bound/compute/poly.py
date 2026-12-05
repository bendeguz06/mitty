from fractions import Fraction as Fr
from collections import defaultdict
# bivariate polys in (x,p): dict {(i,j):coef}
def add(a,b,s=1):
    r=defaultdict(Fr); 
    for k,v in a.items(): r[k]+=v
    for k,v in b.items(): r[k]+=s*v
    return {k:v for k,v in r.items() if v!=0}
def mul(a,b):
    r=defaultdict(Fr)
    for (i,j),v in a.items():
        for (k,l),w in b.items(): r[(i+k,j+l)]+=v*w
    return {k:v for k,v in r.items() if v!=0}
def sc(a,c): return {k:v*c for k,v in a.items()}
def pw(a,n):
    r={(0,0):Fr(1)}
    for _ in range(n): r=mul(r,a)
    return r
def ev(a,x,p): return sum(v*x**i*p**j for (i,j),v in a.items())
X={(1,0):Fr(1)}; P={(0,1):Fr(1)}; ONE={(0,0):Fr(1)}
def lin(*t):
    r={}
    for c,m in t: r=add(r,sc(m,Fr(c)))
    return r
