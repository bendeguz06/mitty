"""(d) large stratified random scan in mpmath (80 digits; recheck at 400 digits if R^12-1 < 1e-6 relative to a^2+b^2 scale
or <=0), r+=1 units, abq<0, T>=0 (corrected T), Xa,Xb>0, N,W>0.  Records min R^12-1, min (R^12-1)/(a^2+b^2),
count of violations (R^12-1<=0 at 400 digits, with a^2+b^2>0).  Usage: d_random.py SEED NPER"""
import sys, json, random
from mpmath import mp, mpf, exp, sqrt
from multiprocessing import Pool
import d_search as D
mp.dps=80
def sample(rnd, mode):
    sig=lambda z: 1/(1+exp(-mpf(z)))
    u=rnd.uniform(-14,14)
    ea=rnd.uniform(-40,25); eb=rnd.uniform(-40,25)
    if mode==1: ea=rnd.uniform(5,35)           # ag -> 1
    if mode==2: ea=rnd.uniform(5,35); eb=rnd.uniform(5,35)
    if mode==3: eb=ea
    if mode==4: eb=ea-rnd.uniform(5,60)        # b << a
    if mode==5: u=rnd.uniform(-14,-2)          # small g
    if mode==6: u=rnd.uniform(2,14)
    w=0 if mode==7 else rnd.choice([rnd.uniform(0,3),rnd.uniform(0,60),rnd.uniform(0,150)])  # t=exp(-w): w large ~ extremal
    if mode==7: w=rnd.uniform(40,200)
    g=exp(mpf(u)); xa=sig(ea); xb=sig(eb)
    a=xa/g;b=xb/g
    h=sqrt(1+g*g*(2+a*a+b*b)); q0=-(a*b+h); q1=min(mpf(0),-a*b+h)
    t=exp(-mpf(w)) if mode!=8 else mpf(rnd.random())
    return a,b,q0+(q1-q0)*t,g
def work(args):
    seed,n=args; rnd=random.Random(seed); mp.dps=80
    best=None;bestr=None;viol=[];cnt=0;minrel=mpf(10)**9
    for i in range(n):
        mode=i%9
        a,b,q,g=sample(rnd,mode)
        d=D.L(a,b,q,g)
        if d is None: continue
        cnt+=1
        sc=a*a+b*b
        if d<=mpf(10)**-6*sc*0+mpf(10)**-40 or d<mpf(10)**-6*sc:
            mp.dps=400
            a2,b2,q2,g2=a,b,q,g
            # recompute point exactly from stored 80-digit values (same rational point) at 400 digits
            d=D.L(a2,b2,q2,g2); mp.dps=80
            if d is None: continue
        if d<=0: viol.append([mp.nstr(x,30) for x in (a,b,q,g)])
        rel=d/sc if sc>0 else None
        if rel is not None and rel<minrel: minrel=rel; bestr=[mp.nstr(x,20) for x in (a,b,q,g)]+[mode]
        if best is None or d<best[0]: best=(d,[mp.nstr(x,20) for x in (a,b,q,g)]+[mode])
    return cnt,mp.nstr(best[0],8),best[1],mp.nstr(minrel,8),bestr,viol[:5],len(viol)
if __name__=='__main__':
    seed=int(sys.argv[1]); n=int(sys.argv[2])
    with Pool(6) as P: res=P.map(work,[(seed*100+i,n) for i in range(6)])
    tot=sum(r[0] for r in res)
    print("admissible points evaluated:",tot,"violations:",sum(r[6] for r in res))
    print("min R^12-1:",min(res,key=lambda r:mpf(r[1]))[1:3])
    print("min (R^12-1)/(a^2+b^2):",min(res,key=lambda r:mpf(r[3]))[3:5])
    json.dump(res,open(f'd_random_seed{seed}.json','w'),indent=1)
