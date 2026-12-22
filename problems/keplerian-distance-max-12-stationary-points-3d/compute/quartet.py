"""Direction 1 test: start near-coplanar, where 4 solutions sit at cos u = 1/e1, tilt to inclination I1,
turn omega_1 through a full circle, tilt back. Follow the 4. Do they become real? Do they come back as the same 4?
A path is dropped as unresolved if a step's root matching is ambiguous."""
import sys,time,collections,numpy as np
N=20; Z=np.exp(2j*np.pi*np.arange(N)/N)
def rts(p):
    e1,e2,a,I,w1,w2=p; b1=np.sqrt(1-e1*e1);b2=np.sqrt(1-e2*e2);c1,s1,c2,s2,ci=np.cos(w1),np.sin(w1),np.cos(w2),np.sin(w2),np.cos(I)
    k,l,m,n=c1*c2+s1*s2*ci,-c1*s2+s1*c2*ci,-s1*c2+c1*s2*ci,s1*s2+c1*c2*ci
    cu,su=Z.real,Z.imag; x,y=cu-e1,b1*su; P=a*(-su*k+b1*cu*m); Q=a*b2*(-su*l+b1*cu*n); R=(1-e1*cu)*e1*su+e2*P
    A,B,C=a*a*e2+a*(x*k+y*m),-a*b2*(x*l+y*n),-a*a*e2*e2
    q=[(P-1j*Q)/2,-R+0j,(P+1j*Q)/2]; f=[np.full(N,C/4j),(B-1j*A)/2,np.zeros(N),(B+1j*A)/2,np.full(N,-C/4j)]
    M=np.zeros((N,6,6),complex)
    for i in range(4):
        for j in range(3): M[:,i,i+j]=q[j]
    for i in range(2):
        for j in range(5): M[:,4+i,i+j]=f[j]
    c=np.fft.fft(np.linalg.det(M))/N
    return np.roots([c[d%N] for d in range(8,-9,-1)])
def match(r0,r1):
    D=abs(r0[:,None]-r1[None,:])/(1+abs(r0[:,None])); j=D.argmin(1)
    if len(set(j))<16: return None
    s=np.partition(D,1,axis=1); 
    return None if (s[:,0]>.35*s[:,1]).any() else r1[j]
def follow(r,f,t0,t1,mark,h=1e-3):
    """adaptive steps; near a double root the pair is indistinguishable: let a real/non-real change pass if both or neither root is marked"""
    t=t0; hit=False
    while t<t1:
        s=min(h,t1-t); q=rts(f(t+s)); m=match(r,q)
        if m is None:
            if s>2e-7: h=s/2; continue
            # force the best assignment, only safe when the close pair carries equal marks
            D=abs(r[:,None]-r[None,:])/(1+abs(r[:,None]))+np.eye(16)*9; i,j=np.unravel_index(D.argmin(),D.shape)
            if mark[i]!=mark[j]: return None,hit,'collides with outside root'
            from scipy.optimize import linear_sum_assignment as L
            k=1e-5; q=rts(f(min(t+k,t1))); s=k; m=q[L(abs(r[:,None]-q[None,:]))[1]]
        r=m; t+=s; h=min(h*1.5,4e-3); hit|=bool((abs(abs(r[mark])-1)<1e-9).any())
    return r,hit,''
if __name__=='__main__':
    g=np.random.default_rng(int(sys.argv[1])); T=time.time(); C=collections.Counter()
    while time.time()-T<50:
        e1,e2=g.uniform(.15,.85,2);a=np.exp(g.uniform(-.9,.9));w=2*np.pi*g.random();I1=g.uniform(.3,2.6);I0=.01
        r=rts((e1,e2,a,I0,w,0)); b=np.sqrt(1-e1*e1); near=np.argsort(np.minimum(abs(r-(1-b)/e1)/((1-b)/e1),abs(r-(1+b)/e1)/((1+b)/e1)))
        mark=np.zeros(16,bool); mark[near[:4]]=True; st=r.copy(); hit=False; why=''
        for f in (lambda t:(e1,e2,a,I0+(I1-I0)*t,w,0),lambda t:(e1,e2,a,I1,w+2*np.pi*t,0),lambda t:(e1,e2,a,I1+(I0-I1)*t,w,0)):
            r,h,why=follow(r,f,0,1,mark); hit|=h
            if r is None: break
        if r is None: C[why+(' (after becoming real)' if hit else '')]+=1; continue
        back=abs(r[mark][:,None]-st[None,:]).argmin(1); same=set(back)==set(np.flatnonzero(mark))
        C[('quartet became real' if hit else 'stayed non-real')+', '+('same 4 return' if same else 'DIFFERENT 4 return')]+=1
    print(dict(C))
