"""Certified-precision count: resultant in s=tan(u/2) of the two gradient equations, real roots at 60 digits.
Usage: exact_count.py e1 e2 a I w1 w2  (six numbers; ellipse 1 has semi-major axis 1)"""
import sys, mpmath as mp
mp.mp.dps=80
def count(p):
    e1,e2,a,I,w1,w2=map(mp.mpf,p); b1=mp.sqrt(1-e1**2); b2=mp.sqrt(1-e2**2)
    c1,s1,c2,s2,ci=mp.cos(w1),mp.sin(w1),mp.cos(w2),mp.sin(w2),mp.cos(I)
    k,l,m,n=c1*c2+s1*s2*ci,-c1*s2+s1*c2*ci,-s1*c2+c1*s2*ci,s1*s2+c1*c2*ci
    # dF/du=0: P cv + Q sv = R.  dF/dv=0: A sv + B cv + C sv cv = 0.
    def co(cu,su):
        x,y=cu-e1,b1*su; P=a*(-su*k+b1*cu*m); Q=a*b2*(-su*l+b1*cu*n); R=(1-e1*cu)*e1*su+e2*P
        return P,Q,R,a*a*e2+a*(x*k+y*m),-a*b2*(x*l+y*n),-a*a*e2*e2
    def G(z): # eliminate v with W=e^{iv}: line gives quadratic, second gives quartic; resultant via the two line roots
        cu,su=(z+1/z)/2,(z-1/z)/(2j); P,Q,R,A,B,C=co(cu,su)
        q=[(P-1j*Q)/2,-R,(P+1j*Q)/2]; f=[C/4j,(B-1j*A)/2,mp.mpf(0),(B+1j*A)/2,-C/4j]
        # Sylvester determinant 6x6
        M=mp.zeros(6)
        for i in range(4):
            for j in range(3): M[i,i+j]=q[j]
        for i in range(2):
            for j in range(5): M[4+i,i+j]=f[j]
        return mp.det(M)
    N=40; zs=[mp.expjpi(mp.mpf(2*j)/N) for j in range(N)]; g=[G(z) for z in zs]
    cf={d:sum(g[j]*zs[j]**(-d) for j in range(N))/N for d in range(-19,20)}
    mx=max(abs(x) for x in cf.values()); D=max(abs(d) for d in cf if abs(cf[d])>mx*mp.mpf(10)**-55)
    r=mp.polyroots([cf[d] for d in range(D,-D-1,-1)],maxsteps=2000,extraprec=400)
    uni=[z for z in r if abs(abs(z)-1)<mp.mpf(10)**-20]
    real=0
    for z in uni:
        th=mp.arg(z);P,Q,R,*_=co(mp.cos(th),mp.sin(th))
        real+= abs(R)<=mp.sqrt(P*P+Q*Q)   # v is then real
    off=min([abs(abs(z)-1) for z in r if z not in uni] or [mp.inf])
    return real,2*D,mp.nstr(off,3)
if __name__=='__main__': print(*count(sys.argv[1:7]))
