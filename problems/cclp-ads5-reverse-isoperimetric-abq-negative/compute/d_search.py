"""(d) Stable counterexample search, mpmath 60 digits for every evaluation (no float cancellation).
r+ = 1 normalisation (scaling invariance), WLOG a,b>0,q<0 (abq<0; sign symmetries of A,V,T).
Variables (all in r+=1 units): G=g^2 via u=ln g; xa=a g=1-exp(-sa) (sa=ln 1/(1-ag)), xb likewise;
q = q0 + (q1-q0)*t, q0=-(ab+h) is the extremal T=0 value, h=sqrt(1+g^2(2+a^2+b^2)),
q1=min(0,-ab+h); t = exp(-w) in (0,1] (w>=0 free, log-scale: w large = extremal).
Admissible: abq<0, T_num>=0 (corrected T; = outer horizon, see report (b)), Xa,Xb>0, N(=A Xa Xb/2pi^2)>0, W(=>V>0)>0.
Objective: L = log10(R^12 - 1) (mp). If R^12-1 <= 0 anywhere -> flagged VIOLATION candidate (recorded exactly).
Scenarios add constraints/fixings. Usage: d_search.py SEED NSTART  (multiprocess over scenarios)"""
import sys, json, random, math
from mpmath import mp, mpf, sqrt, log, exp
from multiprocessing import Pool
mp.dps=80
ONE=mpf(1)

def decode(x, sc):
    u, sa, sb, w = x
    u=max(min(u, 30), -30)             # g in [1e-13, 1e13]
    g=exp(mpf(u))
    sa=min(max(sa,-80),40); sb=min(max(sb,-80),40); w=min(max(w,0),200)
    sig=lambda z: 1/(1+exp(-mpf(z)))
    xa=mpf(sc['ag']) if sc.get('ag') is not None else sig(sa)
    xb=mpf(sc['bg']) if sc.get('bg') is not None else sig(sb)
    if sc.get('bsmall') is not None: xb=xa*mpf(10)**(-sc['bsmall'])
    if sc.get('a_eq_b'): xb=xa
    a=xa/g; b=xb/g
    h=sqrt(1+g*g*(2+a*a+b*b))
    q0=-(a*b+h); q1=min(mpf(0),-a*b+h)
    if sc.get('extremal'): t=mpf(10)**(-40)
    else: t=exp(-mpf(w))
    q=q0+(q1-q0)*t
    return a,b,q,g

def L(a,b,q,g):
    """returns (log10(R12-1) , R12-1, admissible-flag-info)"""
    G=g*g; s=a*a+b*b; p=a*a*b*b; abq=a*b*q
    Xa=1-G*a*a; Xb=1-G*b*b
    N=(1+a*a)*(1+b*b)+abq
    W=((1+a*a)*(1+b*b)*(3+s*(1-2*G)+p*G*(G-2))-2*abq*(-2+s*(G-1)+2*p*G)+q*q*(s-2*p*G))
    Tn=1+G*(2+s)-(a*b+q)**2
    if not(abq<0 and Xa>0 and Xb>0 and N>0 and W>0 and Tn>=0): return None
    R12=W**3/(27*N**4*Xa**2*Xb**2)
    return R12-1

def obj(x, sc):
    a,b,q,g=decode(x,sc)
    d=L(a,b,q,g)
    if d is None: return 1e6
    pen=0.0
    dl=sc.get('delta')
    if dl is not None:
        m=a*a+b*b       # distance from static (a,b -> 0) in r+=1 units; R=1 identically at a=b=0
        if m<dl: return 1e6
    if d<=0:
        # precision check: recompute at 400 digits; only a negative value there counts as a violation candidate
        old=mp.dps; mp.dps=400
        a2,b2,q2,g2=decode(x,sc); d2=L(a2,b2,q2,g2); mp.dps=old
        if d2 is not None and d2<=0: return -1e3+pen
        if d2 is None: return 1e6
        return float(log(d2,10))+pen
    return float(log(d,10)) + pen

def nm(f,x0,step=1.0,iters=1200,tol=1e-9):
    n=len(x0); pts=[x0[:]]
    for i in range(n):
        y=x0[:]; y[i]+=step; pts.append(y)
    vals=[f(p) for p in pts]
    for it in range(iters):
        o=sorted(range(n+1),key=lambda i:vals[i]); pts=[pts[i] for i in o]; vals=[vals[i] for i in o]
        if abs(vals[-1]-vals[0])<tol and it>100: break
        c=[sum(p[i] for p in pts[:-1])/n for i in range(n)]
        xr=[c[i]+(c[i]-pts[-1][i]) for i in range(n)]; fr=f(xr)
        if fr<vals[0]:
            xe=[c[i]+2*(c[i]-pts[-1][i]) for i in range(n)]; fe=f(xe)
            if fe<fr: pts[-1],vals[-1]=xe,fe
            else: pts[-1],vals[-1]=xr,fr
        elif fr<vals[-2]: pts[-1],vals[-1]=xr,fr
        else:
            xc=[c[i]+0.5*(pts[-1][i]-c[i]) for i in range(n)]; fc=f(xc)
            if fc<vals[-1]: pts[-1],vals[-1]=xc,fc
            else:
                for j in range(1,n+1):
                    pts[j]=[pts[0][i]+0.5*(pts[j][i]-pts[0][i]) for i in range(n)]; vals[j]=f(pts[j])
    i=min(range(n+1),key=lambda i:vals[i]); return pts[i],vals[i]

SCEN={
 'full_d1e-2':{'delta':1e-2}, 'full_d1e-1':{'delta':1e-1}, 'full_d1':{'delta':1.0}, 'full_d10':{'delta':10.0},
 'full_d1e-6':{'delta':1e-6},'full_d1e-12':{'delta':1e-12},
 'extremal_d1e-1':{'extremal':True,'delta':1e-1}, 'extremal_d1':{'extremal':True,'delta':1.0},
 'extremal_d1e-4':{'extremal':True,'delta':1e-4},
 'a_eq_b_d1e-1':{'a_eq_b':True,'delta':1e-1}, 'a_eq_b_d1':{'a_eq_b':True,'delta':1.0},
 'a_eq_b_extr_d1e-1':{'a_eq_b':True,'extremal':True,'delta':1e-1},
 'ag0.999_d1e-2':{'ag':0.999,'delta':1e-2}, 'ag0.999999_d1e-2':{'ag':0.999999,'delta':1e-2},
 'ag0.999999_extr':{'ag':0.999999,'extremal':True,'delta':1e-2},
 'ag_bg_0.99999_d1e-2':{'ag':0.99999,'bg':0.99999,'delta':1e-2},
 'ag_bg_0.99999_extr':{'ag':0.99999,'bg':0.99999,'extremal':True,'delta':1e-2},
 'bsmall1e-3_d1e-2':{'bsmall':3,'delta':1e-2}, 'bsmall1e-8_d1e-2':{'bsmall':8,'delta':1e-2},
 'bsmall1e-8_extr':{'bsmall':8,'extremal':True,'delta':1e-2},
 'bsmall1e-8_ag0.9999':{'bsmall':8,'ag':0.9999,'delta':1e-2},
 'bg0.99999_a_small':{'bg':0.99999,'delta':1e-2},
}

def run(args):
    name,seed,ns=args
    sc=SCEN[name]; rnd=random.Random(seed*1000+hash(name)%997 if False else seed*1000+sum(map(ord,name)))
    best=None
    for k in range(ns):
        x0=[rnd.uniform(-12,12),rnd.uniform(-30,30),rnd.uniform(-30,30),rnd.uniform(0,30)]
        x,v=nm(lambda x:obj(x,sc),x0)
        x,v=nm(lambda x:obj(x,sc),x,step=0.2)
        if v<-900: print('VIOLATION CANDIDATE',name,x,flush=True)
        if best is None or v<best[1]: best=(x,v)
    mp.dps=400
    a,b,q,g=decode(best[0],sc)
    d=L(a,b,q,g)
    rec={'scenario':name,'obj_log10(R12-1)':best[1],'a':mp.nstr(a,20),'b':mp.nstr(b,20),'q':mp.nstr(q,20),'g':mp.nstr(g,20),
         'ag':mp.nstr(a*g,15),'bg':mp.nstr(b*g,15),'R':mp.nstr((1+d)**(ONE/12),15) if d is not None else None,'R12m1_400dps':mp.nstr(d,10) if d is not None else None,
         'R12m1':mp.nstr(d,8) if d is not None else None,'x':best[0]}
    return rec

if __name__=='__main__':
    seed=int(sys.argv[1]); ns=int(sys.argv[2])
    with Pool(14) as P:
        res=P.map(run,[(n,seed,ns) for n in SCEN],chunksize=1)
    for r in res:
        print(f"{r['scenario']:24s} log10(R12-1)={r['obj_log10(R12-1)']:9.3f} R={r['R']} a={r['a'][:10]} b={r['b'][:10]} q={r['q'][:10]} g={r['g'][:10]} ag={r['ag'][:10]} bg={r['bg'][:10]}",flush=True)
    json.dump(res,open(f'd_search_seed{seed}.json','w'),indent=1)
