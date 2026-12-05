import sys, time
from fractions import Fraction as F
from pn_poly import *
for n in (3,4,5):
    t=time.time()
    b=build(n); P=b['P']
    deg=max(i+j for i,j in P)
    q=P; cnt={}
    for kind in ('YX','YX','1Y','1Y'):
        q2,ok=divide_linear_factor(q,kind)
        if not ok: print('n',n,'not divisible by',kind); break
        q=q2
    R=q
    # further divisibility
    extra=[]
    for kind in ('YX','1Y'):
        _,ok=divide_linear_factor(R,kind); extra.append((kind,ok))
    from math import gcd
    g=0
    for v in R.values(): g=gcd(g,abs(v))
    degR=max(i+j for i,j in R)
    w0=min(i+j for i,j in R)
    # order at (1,1): substitute X=1-u, Y=1-v -> min total degree
    print('n',n,'degP',deg,'degR',degR,'nnz R',len(R),'extra divisible',extra,'omega0',w0,'content',g, 'time',round(time.time()-t,2))
    # grid sign check (exact) on R
    M=40; neg=[]; mn=None
    for a in range(0,M+1):
        for c in range(a,M+1):
            X=F(a,M);Y=F(c,M)
            v=peval(R,X,Y)
            if mn is None or v<mn[0]: mn=(v,X,Y)
            if v<0: neg.append((X,Y))
    print('  grid',M,'neg points',len(neg),'min at',mn[1],mn[2],float(mn[0]/g))
    if neg: print('  first neg', neg[:10])
