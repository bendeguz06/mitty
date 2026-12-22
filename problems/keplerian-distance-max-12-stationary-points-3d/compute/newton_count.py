# independent reference: exact resultant-free count, eigen/companion via FFT interpolation of degree-16 polynomial is delicate; use Newton from a grid
import numpy as np
def ell(p):
    e1,e2,a,I,w1,w2=p
    def fr(w,I):
        c,s=np.cos(w),np.sin(w); return np.array([c,s*np.cos(I),s*np.sin(I)]),np.array([-s,c*np.cos(I),c*np.sin(I)])
    P1,Q1=fr(w1,0.);P2,Q2=fr(w2,I)
    return (P1,Q1*np.sqrt(1-e1*e1),e1,1.),(P2,Q2*np.sqrt(1-e2*e2),e2,a)
def pts(p,G=150):
    (P1,Q1,e1,a1),(P2,Q2,e2,a2)=ell(p)
    k,l,m,n=P1@P2,P1@Q2,Q1@P2,Q1@Q2
    g=2*np.pi*(np.arange(G)+.5)/G;u,v=[x.ravel() for x in np.meshgrid(g,g)]
    def H(u,v):
        cu,su,cv,sv=np.cos(u),np.sin(u),np.cos(v),np.sin(v);x,y,X,Y=cu-e1,su,cv-e2,sv
        Fu=(1-e1*cu)*e1*su-a2*(-su*(k*X+l*Y)+cu*(m*X+n*Y))
        Fv=a2*a2*(1-e2*cv)*e2*sv-a2*(-sv*(k*x+m*y)+cv*(l*x+n*y))
        Fuu=e1*cu-e1*e1*np.cos(2*u)+a2*(cu*(k*X+l*Y)+su*(m*X+n*Y))
        Fvv=a2*a2*(e2*cv-e2*e2*np.cos(2*v))+a2*(cv*(k*x+m*y)+sv*(l*x+n*y))
        Fuv=-a2*(-su*(-sv*k+cv*l)+cu*(-sv*m+cv*n))
        return Fu,Fv,Fuu,Fuv,Fvv
    for _ in range(60):
        a,b,A,B,C=H(u,v);d=A*C-B*B;d=np.where(abs(d)<1e-300,1e-300,d);s=(C*a-B*b)/d;t=(A*b-B*a)/d;f=np.minimum(1,.3/np.maximum(np.hypot(s,t),1e-300));u=u-f*s;v=v-f*t
    a,b,A,B,C=H(u,v);ok=(np.hypot(a,b)<1e-12)&(np.hypot(s,t)<1e-9);u,v=u[ok]%(2*np.pi),v[ok]%(2*np.pi);d=(A*C-B*B)[ok];tr=(A+C)[ok]
    out=[];sg=[]
    for x,y,D,T in zip(u,v,d,tr):
        if all(abs(np.exp(1j*x)-np.exp(1j*z))+abs(np.exp(1j*y)-np.exp(1j*w))>1e-6 for z,w in out): out.append((x,y));sg.append(-1 if D<0 else 1)
    return out,sum(sg)
if __name__=='__main__':
    print(len(pts((.5,1e-9,.5,np.pi/2,0,0))[0]),len(pts((.5,1e-9,.5,np.pi/2,np.pi/2,0))[0]))
    r=np.random.default_rng(1)
    for _ in range(5):
        o,s=pts((*np.sqrt(r.random(2)),np.exp(3*(r.random()-.5)),np.arccos(2*r.random()-1),*2*np.pi*r.random(2)));print(len(o),'index sum',s)
