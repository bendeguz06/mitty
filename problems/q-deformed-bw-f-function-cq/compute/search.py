import sys,json,time,numpy as np
from qbw import *
n=int(sys.argv[1]);cplx=sys.argv[2]=='c';starts=int(sys.argv[3]);seed=int(sys.argv[4])
qs=[-5,-3,-2,-1.5,-1.1,-1.01,-1,-0.99,-0.9,-0.5,-0.2,0,0.2,0.5,0.8,0.95,1,1.05,1.5,2,3,5,10,50]
rng=np.random.default_rng(seed*1000+n+(7 if cplx else 0))
out={}
t=time.time()
for q in qs:
    best=(-1,None);hist=[]
    for s in range(starts):
        A0,B0=randinit(rng,n,cplx,s%5)
        if not cplx: A0,B0=A0.real.astype(complex),B0.real.astype(complex)
        r,A,B=opt(A0,B0,q,cplx)
        hist.append(r)
        if r>best[0]: best=(r,(A,B))
    h=np.array(hist)
    out[q]=dict(best=best[0],excess=best[0]-1,frac_near1=float((h>1-1e-6).mean()),median=float(np.median(h)))
    if best[0]>1+1e-9:
        A,B=best[1]; np.save(f"viol_n{n}_{'c' if cplx else 'r'}_q{q}_A.npy",A);np.save(f"viol_n{n}_{'c' if cplx else 'r'}_q{q}_B.npy",B)
    print(n,'c' if cplx else 'r',q,"best-1=%.3e"%(best[0]-1),"frac>1-1e-6=%.2f"%out[q]['frac_near1'],flush=True)
json.dump({str(k):v for k,v in out.items()},open(f"res_n{n}_{'c' if cplx else 'r'}_s{seed}.json","w"),indent=1)
print("time",time.time()-t)
