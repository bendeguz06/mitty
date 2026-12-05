"""Counterexample search for R>=1 (CCLP AdS5, abq<0), r+=1 scaling.  FLOAT stage (heuristic), the best
points are re-evaluated/refined in 60-digit Decimal by refine.py.
WLOG a,b>0, q<0 (symmetries (a,b,q)->(-a,-b,q), (a,b,q)->(a,-b,-q), a<->b preserve A,V,T).
Domain: g>0, a,b in (0,1/g), q in [-ab-h, min(0,-ab+h)), h = sqrt(1+g^2(2+a^2+b^2))  (corrected horizon cond.)
plus N>0, W>0 checked.
Scenarios restrict sub-families (boundaries).  Objective: log R^12 = 3 log W - log 27 - 4 log N - 2 log Xa - 2 log Xb.
Usage: python search.py SEED NSTARTS
"""
import math, random, sys, json

def sig(x):
    if x > 40: return 1.0
    if x < -40: return 0.0
    return 1/(1+math.exp(-x))

def R12parts(a,b,q,g):
    G=g*g; s=a*a+b*b; p=a*a*b*b; abq=a*b*q
    Xa=1-G*a*a; Xb=1-G*b*b
    N=(1+a*a)*(1+b*b)+abq
    W=((1+a*a)*(1+b*b)*(3+s*(1-2*G)+p*G*(G-2)) - 2*abq*(-2+s*(G-1)+2*p*G) + q*q*(s-2*p*G))
    return W,N,Xa,Xb

def logR12(a,b,q,g):
    W,N,Xa,Xb=R12parts(a,b,q,g)
    if W<=0 or N<=0 or Xa<=0 or Xb<=0: return None
    return 3*math.log(W)-math.log(27)-4*math.log(N)-2*math.log(Xa)-2*math.log(Xb)

def decode(x, sc):
    u,al,be,ga = x
    g=math.exp(u)
    a=sig(al)/g
    b=a if sc.get('a_eq_b') else sig(be)/g
    if 'ag' in sc: a=sc['ag']/g
    if 'bg' in sc: b=sc['bg']/g
    h=math.sqrt(1+g*g*(2+a*a+b*b))
    lo=-a*b-h; hi=min(0.0,-a*b+h)
    if sc.get('extremal'): q=lo
    elif 'qfrac' in sc: q=lo+(hi-lo)*sc['qfrac']
    else: q=lo+(hi-lo)*sig(ga)
    return a,b,q,g

def obj(x, sc):
    a,b,q,g=decode(x,sc)
    if not (a*b*q<0): return 1e9
    v=logR12(a,b,q,g)
    if v is None: return 1e9
    d=sc.get('delta',0.0)
    if a*a+b*b<d*d: v+=1e3*(d*d-a*a-b*b)
    if 'gmin' in sc and g<sc['gmin']: v+=10*(sc['gmin']-g)
    return v

def nm(f,x0,step=1.0,iters=3000,tol=1e-14):
    n=len(x0); pts=[x0[:]]
    for i in range(n):
        y=x0[:]; y[i]+=step; pts.append(y)
    vals=[f(p) for p in pts]
    for it in range(iters):
        o=sorted(range(n+1),key=lambda i:vals[i]); pts=[pts[i] for i in o]; vals=[vals[i] for i in o]
        if abs(vals[-1]-vals[0])<tol and it>200: break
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
 'full':{},
 'full_d0.1':{'delta':0.1},
 'full_d0.3':{'delta':0.3},
 'full_d1':{'delta':1.0},
 'extremal':{'extremal':True},
 'extremal_d0.3':{'extremal':True,'delta':0.3},
 'a_eq_b':{'a_eq_b':True},
 'a_eq_b_d0.3':{'a_eq_b':True,'delta':0.3},
 'a_eq_b_extremal':{'a_eq_b':True,'extremal':True},
 'ag0.999':{'ag':0.999},
 'ag0.99999':{'ag':0.99999},
 'ag_bg_0.9999':{'ag':0.9999,'bg':0.9999},
 'ag0.9999_extremal':{'ag':0.9999,'extremal':True},
 'qfrac0.01_d0.3':{'qfrac':0.01,'delta':0.3},
 'large_g_d0.3':{'gmin':5.0,'delta':0.3},
}

if __name__=='__main__':
    seed=int(sys.argv[1]); ns=int(sys.argv[2])
    random.seed(seed)
    out={}
    for name,sc in SCEN.items():
        best=None
        for k in range(ns):
            x0=[random.uniform(-4,4),random.uniform(-6,6),random.uniform(-6,6),random.uniform(-6,6)]
            x,v=nm(lambda x:obj(x,sc),x0)
            x,v=nm(lambda x:obj(x,sc),x,step=0.1)
            if best is None or v<best[1]: best=(x,v)
        a,b,q,g=decode(best[0],sc)
        lr=logR12(a,b,q,g)
        out[name]={'a':a,'b':b,'q':q,'g':g,'R':math.exp(lr/12) if lr is not None else None,'obj':best[1],
                   'Tnum':1+g*g*(2+a*a+b*b)-(a*b+q)**2}
        print(f"{name:22s} minR={out[name]['R']!r:24} a={a:.6g} b={b:.6g} q={q:.6g} g={g:.6g} ag={a*g:.6g} bg={b*g:.6g} Hnum={out[name]['Tnum']:.3g}",flush=True)
    json.dump(out,open(f'search_seed{seed}.json','w'),indent=1)
