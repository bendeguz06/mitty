"""Tasks 1-2: counterexample hunt for (L_{n,m}) and (E_{n,m}). Floating point heuristic search.
usage: python hunt.py KIND n m d FIELD NSTARTS SEED [TAG]
KIND: L (alpha,beta Hermitian, f=log(A_{n,m}(e^a,e^b)/Tr e^{na+mb}))
      E (A=e^a,B=e^b PD, f=log(A_{n,m}(A,B)/Tr(A^{n/m}B)^m))
      Er (A=MM*, B=NN* with rank r<d, f = A_{nm}/Tr(..) - 1 ; rank-deficient PSD)
FIELD: c (complex) or r (real)
Two objective modes per start: 'f' (minimise f) and 'h' (minimise f/||[a,b]||^2, local tightness)."""
import sys, json, itertools, time
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import eigh
from multiprocessing import Pool

def compositions(n,m):
    if m==1: yield (n,); return
    for c in range(n+1):
        for r in compositions(n-c,m-1): yield (c,)+r

def herm(p,d,cplx):
    H=np.zeros((d,d),complex if cplx else float)
    iu=np.triu_indices(d,1)
    k=len(iu[0])
    H[np.diag_indices(d)]=p[:d]
    if cplx: H[iu]=p[d:d+k]+1j*p[d+k:d+2*k]
    else: H[iu]=p[d:d+k]
    H=H+np.triu(H,1).conj().T
    return H
def npar(d,cplx): return d+(d*(d-1) if cplx else d*(d-1)//2)

def Aavg(A,B,n,m,comps,Apow=None):
    d=A.shape[0]
    pw=[np.eye(d)]
    for _ in range(n): pw.append(pw[-1]@A)
    s=0.0
    for c in comps:
        M=B@pw[c[0]]
        for j in range(1,m): M=M@B@pw[c[j]]
        s+=np.trace(M).real
    return s/len(comps)

def fL(pa,pb,n,m,d,cplx,comps):
    a=herm(pa,d,cplx); b=herm(pb,d,cplx)
    wa,Va=np.linalg.eigh(a); wb,Vb=np.linalg.eigh(b)
    A=(Va*np.exp(wa))@Va.conj().T; B=(Vb*np.exp(wb))@Vb.conj().T
    L=Aavg(A,B,n,m,comps)
    w=np.linalg.eigvalsh(n*a+m*b)
    # log RHS stable
    lr=w.max()+np.log(np.exp(w-w.max()).sum())
    if L<=0: return -1e3,a,b
    return np.log(L)-lr, a,b

def fE(pa,pb,n,m,d,cplx,comps):
    a=herm(pa,d,cplx); b=herm(pb,d,cplx)
    wa,Va=np.linalg.eigh(a); wb,Vb=np.linalg.eigh(b)
    A=(Va*np.exp(wa))@Va.conj().T; B=(Vb*np.exp(wb))@Vb.conj().T
    L=Aavg(A,B,n,m,comps)
    Ap=(Va*np.exp(wa*n/m))@Va.conj().T
    M=np.linalg.matrix_power(Ap@B,m)
    R=np.trace(M).real
    if L<=0 or R<=0: return -1e3,a,b
    return np.log(L/R),a,b

def fEr(pa,pb,n,m,d,cplx,comps,r):
    # A = M M*, M d x r
    k=d*r
    def mat(p):
        if cplx: return (p[:k]+1j*p[k:2*k]).reshape(d,r)
        return p[:k].reshape(d,r)
    Ma=mat(pa);Mb=mat(pb)
    A=Ma@Ma.conj().T;B=Mb@Mb.conj().T
    L=Aavg(A,B,n,m,comps)
    wa,Va=np.linalg.eigh(A); wa=np.clip(wa,0,None)
    Ap=(Va*wa**(n/m))@Va.conj().T
    R=np.trace(np.linalg.matrix_power(Ap@B,m)).real
    if R<=1e-300: return 0.0,A,B
    return L/R-1,A,B

def make_obj(kind,n,m,d,cplx,comps,mode,rk):
    npa=npar(d,cplx)
    def obj(p):
        if kind=='Er':
            k=d*rk*(2 if cplx else 1)
            f,a,b=fEr(p[:k],p[k:],n,m,d,cplx,comps,rk)
            return f
        fn=fL if kind=='L' else fE
        f,a,b=fn(p[:npa],p[npa:],n,m,d,cplx,comps)
        if mode=='g':
            # scale-free tightness: gap / (upper-reference gap); L: ref = Tr(e^{na}e^{mb}) - Tr e^{na+mb}; E: ref = Tr A^n B^m - Tr(A^{n/m}B)^m
            wa,Va=np.linalg.eigh(a); wb,Vb=np.linalg.eigh(b)
            if kind=='L':
                Ea=(Va*np.exp(n*wa))@Va.conj().T; Eb=(Vb*np.exp(m*wb))@Vb.conj().T
                w=np.linalg.eigvalsh(n*a+m*b); mx=w.max()
                tr_r=np.exp(w-mx).sum()
                ref=np.trace(Ea@Eb).real*np.exp(-mx)-tr_r
                lhs=np.exp(f)*tr_r  # = L/exp(mx)*... f=log(L)-lr, lr=mx+log tr_r
            else:
                A=(Va*np.exp(wa))@Va.conj().T; B=(Vb*np.exp(wb))@Vb.conj().T
                Ea=np.linalg.matrix_power(A,n)@np.linalg.matrix_power(B,m)
                Ap=(Va*np.exp(wa*n/m))@Va.conj().T
                R=np.trace(np.linalg.matrix_power(Ap@B,m)).real
                ref=(np.trace(Ea).real-R)/R; return (np.exp(f)-1)/(ref+1e-12)
            return (lhs-tr_r)/(ref+1e-12)
        if mode=='h':
            c=a@b-b@a; c2=np.linalg.norm(c)**2
            return f/(c2+1e-9)
        return f
    return obj,npa

def rand_herm_spec(d,rng,cplx,spec,eps=None):
    """Hermitian with prescribed eigenvalues spec, rotated by Haar or near-identity unitary."""
    if eps is None:
        Z=rng.normal(size=(d,d))+(1j*rng.normal(size=(d,d)) if cplx else 0)
        Q,R=np.linalg.qr(Z)
    else:
        Hh=rng.normal(size=(d,d))+(1j*rng.normal(size=(d,d)) if cplx else 0)
        Hh=(Hh+Hh.conj().T)/2
        w,V=np.linalg.eigh(Hh); Q=(V*np.exp(1j*eps*w))@V.conj().T
        if not cplx:
            Hh=rng.normal(size=(d,d)); Hh=Hh-Hh.T
            w,V=np.linalg.eig(eps*Hh); Q=np.real((V*np.exp(w))@np.linalg.inv(V))
    return (Q*spec)@Q.conj().T
def to_params(H,d,cplx):
    iu=np.triu_indices(d,1)
    p=list(np.real(np.diag(H)))
    if cplx: p+=list(H[iu].real)+list(H[iu].imag)
    else: p+=list(H[iu].real)
    return np.array(p)

def init(kind,d,cplx,rng,regime,rk):
    if kind=='Er':
        k=d*rk*(2 if cplx else 1)
        s=10**rng.uniform(-1,0.7)
        return rng.normal(size=2*k)*s
    sc=10**rng.uniform(-1,0.9)
    if regime=='random':
        sa=rng.normal(size=d)*sc; sb=rng.normal(size=d)*sc; eps=None
    elif regime=='nearcomm':
        sa=rng.normal(size=d)*sc; sb=rng.normal(size=d)*sc; eps=10**rng.uniform(-2.5,-0.5)
    elif regime=='rank1':
        sa=rng.normal(size=d)*sc; sb=np.zeros(d); sb[0]=rng.uniform(3,15); sb=sb-rng.uniform(0,3); eps=None
        if rng.random()<0.5: sa,sb=sb,sa
    elif regime=='wide':
        sa=np.sort(rng.uniform(-10,10,size=d)); sb=rng.uniform(-10,10,size=d); eps=None if rng.random()<.5 else 10**rng.uniform(-1.5,0)
    elif regime=='large':
        sa=rng.normal(size=d)*sc*4; sb=rng.normal(size=d)*sc*4; eps=None
    else: raise ValueError
    a=rand_herm_spec(d,rng,cplx,sa,None if regime!='nearcomm' else eps)
    b=rand_herm_spec(d,rng,cplx,sb,None)
    if regime=='nearcomm': b=np.diag(sb).astype(a.dtype)  # a rotated slightly from diagonal basis of b
    return np.concatenate([to_params(a,d,cplx),to_params(b,d,cplx)])

def one(args):
    kind,n,m,d,cplx,seed,regime,mode,rk=args
    rng=np.random.default_rng(seed)
    comps=list(compositions(n,m))
    obj,npa=make_obj(kind,n,m,d,cplx,comps,mode,rk)
    p0=init(kind,d,cplx,rng,regime,rk)
    try:
        r=minimize(obj,p0,method='L-BFGS-B',options=dict(maxiter=300,maxfun=60000))
    except Exception as e:
        return None
    p=r.x
    out=dict(seed=seed,regime=regime,mode=mode,val=float(r.fun),f0=float(obj(p0)))
    if kind!='Er':
        fn=fL if kind=='L' else fE
        f,a,b=fn(p[:npa],p[npa:],n,m,d,cplx,comps)
        c=a@b-b@a
        out.update(f=float(f),comm=float(np.linalg.norm(c)),na=float(np.linalg.norm(a)),nb=float(np.linalg.norm(b)),
                   ea=list(map(float,np.linalg.eigvalsh(a))),eb=list(map(float,np.linalg.eigvalsh(b))))
        out['p']=p.tolist()
    else:
        out.update(f=float(r.fun)); out['p']=p.tolist()
    return out

if __name__=='__main__':
    kind,n,m,d,field,ns,seed=sys.argv[1:8]; tag=sys.argv[8] if len(sys.argv)>8 else ''
    n,m,d,ns,seed=int(n),int(m),int(d),int(ns),int(seed); cplx=(field=='c')
    import os
    MODES=tuple(os.environ.get('MODES','f,h').split(','))
    regimes=['random','nearcomm','rank1','wide','large'] if kind!='Er' else ['random']
    rk=max(1,d-1) if kind=='Er' else 0
    jobs=[]
    s=seed*1000003
    for i in range(ns):
        for reg in regimes:
            for mode in (MODES if kind!='Er' else ('f',)):
                s+=1; jobs.append((kind,n,m,d,cplx,s,reg,mode,rk))
    t=time.time()
    with Pool(int(os.environ.get("NPROC","6"))) as P: res=[x for x in P.imap_unordered(one,jobs,chunksize=4) if x]
    name=f"out/hunt{'_'+'-'.join(MODES) if MODES!=('f','h') else ''}_{kind}_{n}{m}_d{d}_{field}{tag}"
    json.dump(res,open(name+'.json','w'))
    print(f"{kind} ({n},{m}) d={d} {field}: {len(res)} runs, time {time.time()-t:.0f}s")
    for mode in MODES:
        rr=[x for x in res if x['mode']==mode]
        if not rr: continue
        rr.sort(key=lambda x:x['val'])
        print(f"  mode {mode}: min objective {rr[0]['val']:.3e}")
        for x in rr[:3]:
            print("    val %.3e f %.3e regime %s comm %s"%(x['val'],x['f'],x['regime'],x.get('comm')))
        negs=[x for x in rr if x['f']<-1e-9 or (mode=='g' and x['val']<-1e-6)]
        print("  runs with f<-1e-9:",len(negs))
        if negs: print("   WORST f",min(x['f'] for x in negs), [x['seed'] for x in negs[:5]])
    # per regime min f
    for reg in regimes:
        v=[x['f'] for x in res if x['regime']==reg]
        print("  regime",reg,"min f",min(v))
