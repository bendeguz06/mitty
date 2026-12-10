import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(2)
def parts(a,b,p,G):
    x,y=a*a,b*b; q=-p
    W=(1+x)*(1+y)*(3+(x+y)*(1-2*G)+x*y*G*(G-2))-2*a*b*q*(-2+(x+y)*(G-1)+2*x*y*G)+q*q*(x+y-2*x*y*G)
    N=(1+x)*(1+y)+a*b*q
    return W,N,W**3-27*N**4*(1-G*x)**2*(1-G*y)**2
n=2000000
G=np.exp(rng.uniform(-8,4,n))
a=rng.uniform(0,1,n)/np.sqrt(G); b=rng.uniform(0,1,n)/np.sqrt(G)
p=rng.uniform(-1,1,n)*np.exp(rng.uniform(-6,6,n))
W,N,f=parts(a,b,p,G)
print('neg p: F<0 count',((f<0)&(p<0)).sum(), ' F<0 with p>0',((f<0)&(p>0)).sum())
# normalized objective: F/(W^3+27N^4X^2) minimize over p>0 domain
def obj(z):
    G=np.exp(z[0]); a=1/(1+np.exp(-z[1]))/np.sqrt(G); b=1/(1+np.exp(-z[2]))/np.sqrt(G); p=np.exp(z[3])
    W,N,f=parts(a,b,p,G)
    x,y=a*a,b*b
    return f/((x+y)*(W**3+27*N**4*(1-G*x)**2*(1-G*y)**2))
best=(1e9,None)
for k in range(3000):
    z0=rng.uniform([-8,-6,-6,-6],[4,6,6,6])
    r=minimize(obj,z0,method='Nelder-Mead',options={'maxiter':3000,'xatol':1e-10,'fatol':1e-14})
    if r.fun<best[0]: best=(r.fun,r.x)
print(best)
z=best[1];G=np.exp(z[0]); a=1/(1+np.exp(-z[1]))/np.sqrt(G); b=1/(1+np.exp(-z[2]))/np.sqrt(G); p=np.exp(z[3])
print('G a b p',G,a,b,p,'Ga2',G*a*a,G*b*b,'T',1+G*(2+a*a+b*b)-(a*b-p)**2, parts(a,b,p,G))
