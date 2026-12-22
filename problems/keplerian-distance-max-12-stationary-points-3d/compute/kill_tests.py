"""Kill tests for the probe's directions. Usage: kill_tests.py SEARCH_BINARY SEED
A: (minima, maxima) statistics. B: negative index of the Hermite trace form on small function sets.
C: are the non-real solutions near the isotropic points cos u = 1/e1, cos v = 1/e2?"""
import sys,subprocess,collections,time,numpy as np,mpmath as mp
import newton_count as nc
mp.mp.dps=50
def sample(r,N,ex):
    if ex: e=1-10**(-4*r.random((N,2))); a=np.exp(6*(r.random(N)-.5)); I=np.where(r.random(N)<.5,10**(-3*r.random(N)),np.arccos(2*r.random(N)-1))
    else: e=np.sqrt(r.random((N,2))); a=np.exp(3*(r.random(N)-.5)); I=np.arccos(2*r.random(N)-1)
    w=2*np.pi*r.random((N,2)); return np.column_stack([e,a,I,w])
def counts(L,g=512):
    return np.array([int(x) for x in subprocess.run([sys.argv[1],str(g)],input='\n'.join(' '.join(map(repr,map(float,p))) for p in L),text=True,capture_output=True).stdout.split()])
def types(p):
    pt,_=nc.pts(p); (P1,Q1,e1,_),(P2,Q2,e2,a2)=nc.ell(p); mn=mx=0
    f=lambda u,v:.5*np.sum((P1*(np.cos(u)-e1)+Q1*np.sin(u)-a2*(P2*(np.cos(v)-e2)+Q2*np.sin(v)))**2)
    k,l,m,n=P1@P2,P1@Q2,Q1@P2,Q1@Q2
    for u,v in pt:
        cu,su,cv,sv=np.cos(u),np.sin(u),np.cos(v),np.sin(v);x,X=cu-e1,cv-e2
        A=e1*cu-e1*e1*np.cos(2*u)+a2*(cu*(k*X+l*sv)+su*(m*X+n*sv));C=a2*a2*(e2*cv-e2*e2*np.cos(2*v))+a2*(cv*(k*x+m*su)+sv*(l*x+n*su));B=-a2*(-su*(-sv*k+cv*l)+cu*(-sv*m+cv*n))
        if A*C-B*B>0: mn+=A>0; mx+=A<0
    return len(pt),mn,mx
def roots(p):
    e1,e2,a,I,w1,w2=map(mp.mpf,map(float,p)); b1=mp.sqrt(1-e1**2); b2=mp.sqrt(1-e2**2)
    c1,s1,c2,s2,ci=mp.cos(w1),mp.sin(w1),mp.cos(w2),mp.sin(w2),mp.cos(I)
    k,l,m,n=c1*c2+s1*s2*ci,-c1*s2+s1*c2*ci,-s1*c2+c1*s2*ci,s1*s2+c1*c2*ci
    def q4(z):
        cu,su=(z+1/z)/2,(z-1/z)/(2j); x,y=cu-e1,b1*su; P=a*(-su*k+b1*cu*m); Q=a*b2*(-su*l+b1*cu*n); R=(1-e1*cu)*e1*su+e2*P
        A,B,C=a*a*e2+a*(x*k+y*m),-a*b2*(x*l+y*n),-a*a*e2*e2
        return [(P-1j*Q)/2,-R,(P+1j*Q)/2],[C/4j,(B-1j*A)/2,mp.mpf(0),(B+1j*A)/2,-C/4j]
    def G(z):
        q,f=q4(z); M=mp.zeros(6)
        for i in range(4):
            for j in range(3): M[i,i+j]=q[j]
        for i in range(2):
            for j in range(5): M[4+i,i+j]=f[j]
        return mp.det(M)
    N=18; zs=[mp.expjpi(mp.mpf(2*j)/N) for j in range(N)]; g=[G(z) for z in zs]
    cf=[sum(g[j]*zs[j]**(-d) for j in range(N))/N for d in range(8,-9,-1)]
    out=[]
    for z in mp.polyroots(cf,maxsteps=1000,extraprec=300):
        q,f=q4(z); d=mp.sqrt(q[1]**2-4*q[0]*q[2]); W=min([(-q[1]+d)/(2*q[0]),(-q[1]-d)/(2*q[0])],key=lambda W:abs(mp.polyval(f,W))/(1+abs(W))**4)
        out.append((z,W))
    return out
def tests(p):
    e1,e2=p[:2]; R=roots(p); re=[abs(abs(z)-1)<1e-18 and abs(abs(W)-1)<1e-18 for z,W in R]
    F=[]
    for z,W in R:
        cu,su,cv,sv=(z+1/z)/2,(z-1/z)/2j,(W+1/W)/2,(W-1/W)/2j
        F.append([mp.mpf(1),su,cu,sv,cv,su*sv,su*cv,cu*sv,cu*cv,cu*cu,su*cu,cv*cv,sv*cv])
    F=mp.matrix(F); idx=[]
    for m in (5,9,13):
        A=F[:,:m]; Gm=A.T*A; H=mp.matrix(m,m)
        for i in range(m):
            for j in range(m): H[i,j]=mp.re(Gm[i,j])/mp.sqrt(sum(abs(A[t,i])**2 for t in range(16))*sum(abs(A[t,j])**2 for t in range(16)))
        idx.append(sum(1 for x in mp.eigsy(H,eigvals_only=True) if x<-mp.mpf(10)**-25))
    s=[float(mp.sqrt(abs((z+1/z)/2-1/mp.mpf(float(e1)))**2+abs((W+1/W)/2-1/mp.mpf(float(e2)))**2)) for z,W in R]
    near=sorted(range(16),key=lambda i:s[i])[:4]
    return sum(re),idx,all(not re[i] for i in near)
if __name__=='__main__':
    seed=int(sys.argv[2]); r=np.random.default_rng(seed); t0=time.time(); A=collections.Counter(); B=collections.Counter(); C=collections.Counter(); ok=0
    ty=collections.Counter()
    for ex in (0,1):
        L=sample(r,120000,ex); c=counts(L); nm='extreme' if ex else 'uniform'
        for want,m in ((12,25),(10,12),(8,6),(6,6)):
            for i in np.flatnonzero(c==want)[:m]:
                if time.time()-t0>(35 if not ex else 85): break
                ty[types(L[i])]+=1
                nr,idx,iso=tests(L[i])
                for s,x in zip(('5','9','13'),idx): B[(s,'negative index >=2' if x>=2 else 'FAILS')]+=1; 
                C[(nr,'4 nearest isotropic all non-real' if iso else 'NOT')]+=1
    print('A',sorted(ty.items())); print('B',sorted(B.items())); print('C',sorted(C.items()))
