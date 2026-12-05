from fractions import Fraction as F
import random
# polynomial dict {(i,j):c} in u=1-a, s=r-1
def mul(p,q):
    o={}
    for (a,b),c in p.items():
        for (d,e),f in q.items():
            o[(a+d,b+e)]=o.get((a+d,b+e),0)+c*f
    return o
def add(*ps):
    o={}
    for p in ps:
        for k,c in p.items(): o[k]=o.get(k,0)+c
    return {k:c for k,c in o.items() if c!=0}
def sc(p,k): return {kk:c*k for kk,c in p.items()}
def pw(p,n):
    o={(0,0):1}
    for _ in range(n): o=mul(o,p)
    return o
one={(0,0):1}; u={(1,0):1}; s={(0,1):1}
a=add(one,sc(u,-1)); r=add(one,s)
a2=mul(a,a); r2=mul(r,r)
tma=add(sc(one,2),sc(a,-1))  # 2-a = 1+u
tma2=mul(tma,tma)
P0=add(pw(r,4),mul(add(a2,sc(one,-4)),r2),mul(tma2,add(sc(r,2),sc(one,-1),a2)))
for k in sorted(P0): print(k,P0[k])
# check vs direct
for _ in range(500):
    uu=F(random.randint(0,1000),1000); ss=F(random.randint(0,5000),1000)
    aa=1-uu; rr=1+ss
    d=rr**4+(aa*aa-4)*rr*rr+(2-aa)**2*(2*rr-1+aa*aa)
    assert d==sum(c*uu**i*ss**j for (i,j),c in P0.items())
print("expansion verified")
