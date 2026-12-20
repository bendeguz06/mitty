import mpmath as mp, random
mp.mp.dps=60
def RR(r,a,b,q,g):
    Xa=1-a*a*g*g; Xb=1-b*b*g*g; N=(r*r+a*a)*(r*r+b*b)+a*b*q
    A=2*mp.pi**2*N/(Xa*Xb*r)
    D=Xa**2*Xb**2*r*r
    V=(mp.pi**2*(r*r+a*a)*(r*r+b*b)*(3*r*r+(a*a+b*b)*(1-2*g*g*r*r)+a*a*b*b*g*g*(g*g*r*r-2))/(6*D)
       -mp.pi**2*a*b*q*(-2*r*r+(a*a+b*b)*(g*g*r*r-1)+2*a*a*b*b*g*g)/(3*D)
       +mp.pi**2*q*q*(a*a+b*b-2*a*a*b*b*g*g)/(6*D))
    T=(r**4*(1+g*g*(2*r*r+a*a+b*b))-(a*b+q)**2)/(2*mp.pi*r*N)
    return (4*V/(2*mp.pi**2))**mp.mpf(0.25)*(2*mp.pi**2/A)**(mp.mpf(1)/3), T, N, V
random.seed(1)
best=(10,None)
for i in range(200000):
    g=mp.mpf(1); r=mp.mpf(10)**random.uniform(-3,3)
    a=(1-mp.mpf(10)**random.uniform(-12,0))*random.choice([1,-1]); b=(1-mp.mpf(10)**random.uniform(-12,0))*random.choice([1,-1])
    if random.random()<0.3: b=mp.mpf(10)**random.uniform(-8,0)*random.choice([1,-1])
    # q chosen on outer-horizon domain T>=0: |ab+q|<= r^2 sqrt(1+2r^2+a^2+b^2), abq<0
    h=r*r*mp.sqrt(1+2*r*r+a*a+b*b)
    t=random.choice([random.uniform(-1,1), 1-10**random.uniform(-15,0), -1+10**random.uniform(-15,0)])
    q=-a*b+h*t
    if a*b*q>=0: continue
    R,T,N,V=RR(r,a,b,q,g)
    if N<=0: continue
    if T<0: continue
    if R<best[0]: best=(R,(r,a,b,q,T))
print(mp.nstr(best[0],30)); print([mp.nstr(x,10) for x in best[1]])
# boundary tests
for (r,a,b,q) in [(1,0.999999999999,-0.999999999999,None),(1e-3,0.5,-0.5,None),(1e3,0.9,-0.9,None),(1,1e-9,-1e-9,None)]:
    r,a,b=mp.mpf(r),mp.mpf(a),mp.mpf(b)
    h=r*r*mp.sqrt(1+2*r*r+a*a+b*b)
    for q in [-a*b+h, -a*b-h]:
        R,T,N,V=RR(r,a,b,q,1)
        print(mp.nstr(r,5),mp.nstr(a,12),mp.nstr(q,8),'abq',mp.nstr(a*b*q,5),'R',mp.nstr(R,20),'T',mp.nstr(T,5),'N',mp.nstr(N,5))
