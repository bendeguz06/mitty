import numpy as np,json
from qbw import *
rng=np.random.default_rng(12345)
qs=[-5,-3,-2,-1.5,-1.1,-1,-0.9,-0.5,0,0.3,0.5,1,1.5,2,3,5,10]
res={}
def rec(name,q,r):
    k=(name,q); res[k]=max(res.get(k,-9),r)
for q in qs:
    for s in [1,3,10,30,100,1000]:
        for b in [-10,-1,-.1,0,.1,1,10]:
            A=np.array([[0,s,0],[0,-1,0],[0,0,1]],complex);B=np.array([[-q,0,0],[b,1,0],[0,0,0]],complex)
            rec('patil_raw',q,ratio(A,B,q))
            # also with q'->varied first entry
            for t in [-q,q,1,-1,0]:
                B2=B.copy();B2[0,0]=t; rec('patil_varB00',q,ratio(A,B2,q))
            r,A1,B1=opt(A,B,q,True); rec('patil_polish_c',q,r)
            r,A1,B1=opt(A.real.astype(complex),B.real.astype(complex),q,False); rec('patil_polish_r',q,r)
    # nilpotent / Jordan / rank-one+diag, n=3..6, random + local opt
    for n in [3,4,5,6]:
        for kind in range(12):
            for cp in [True,False]:
                g=lambda: (rng.standard_normal((n,n))+(1j*rng.standard_normal((n,n)) if cp else 0)).astype(complex)
                if kind<3: A=np.triu(g(),1);B=np.triu(g(),1) if kind==0 else (np.tril(g(),-1) if kind==1 else np.triu(g(),1)+np.diag(g().diagonal()))
                elif kind<6:
                    u=g()[:,0];v=g()[:,0];A=np.outer(u,v.conj())+np.diag(g().diagonal())*rng.random();B=g()
                elif kind<8:
                    J=np.diag(np.ones(n-1),1).astype(complex);A=J+np.diag(g().diagonal())*0.5;B=J.T+0.3*g()
                elif kind<10: # embed n=2 extremiser: random 2x2 opt, pad, perturb
                    r2,A2,B2=opt(*randinit(rng,2,cp,0),q,cp)
                    A=np.zeros((n,n),complex);B=np.zeros((n,n),complex);A[:2,:2]=A2;B[:2,:2]=B2
                    e=10**rng.uniform(-4,-1);A+=e*g();B+=e*g()
                else:
                    A=g()*np.exp(3*rng.standard_normal((n,n)));B=g()*np.exp(3*rng.standard_normal((n,n)))
                if not cp: A,B=A.real.astype(complex),B.real.astype(complex)
                r0=ratio(A,B,q); rec(f'struct_n{n}_raw',q,r0)
                r,A1,B1=opt(A,B,q,cp); rec(f'struct_n{n}_{"c" if cp else "r"}_polish',q,r)
mx=max(res.values())
print("max over all structured:",mx-1)
by={}
for (nm,q),r in res.items(): by.setdefault(nm,[]).append((r-1,q))
for nm,v in sorted(by.items()): print(nm,"max(ratio-1)=%.3e at q=%s"%max(v))
