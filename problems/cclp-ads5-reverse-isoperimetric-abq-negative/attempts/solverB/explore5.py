import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
import mpmath as mp
mp.mp.dps=60
rng=np.random.default_rng(3)
def parts(a,b,p,G):
    x,y=a*a,b*b; q=-p
    W=(1+x)*(1+y)*(3+(x+y)*(1-2*G)+x*y*G*(G-2))-2*a*b*q*(-2+(x+y)*(G-1)+2*x*y*G)+q*q*(x+y-2*x*y*G)
    N=(1+x)*(1+y)+a*b*q
    return W,N,W**3-27*N**4*(1-G*x)**2*(1-G*y)**2
def mapz(z,M=mp):
    z=[M.mpf(v) for v in z] if M is mp else z
    G=M.exp(5*M.tanh(z[0]/5)); a=1/(1+M.exp(-6*M.tanh(z[1]/6)))/M.sqrt(G); b=1/(1+M.exp(-6*M.tanh(z[2]/6)))/M.sqrt(G); p=M.exp(6*M.tanh(z[3]/6))
    return a,b,p,G
def obj(z):
    a,b,p,G=mapz(z,np)
    W,N,f=parts(a,b,p,G); x,y=a*a,b*b
    return f/((x+y)*(W**3+27*N**4*(1-G*x)**2*(1-G*y)**2))
res=[]
for k in range(1500):
    z0=rng.uniform(-8,8,4)
    r=minimize(obj,z0,method='Nelder-Mead',options={'maxiter':4000,'xatol':1e-12,'fatol':1e-16})
    res.append((r.fun,tuple(r.x)))
res.sort()
for fval,z in res[:8]:
    a,b,p,G=mapz(z)
    W,N,f=parts(a,b,p,G)
    T=1+G*(2+a*a+b*b)-(a*b-p)**2
    print(float(fval), 'a,b,p,G',[mp.nstr(v,6) for v in (a,b,p,G)],'Ga2',mp.nstr(G*a*a,4),mp.nstr(G*b*b,4),'T',mp.nstr(T,4),'N',mp.nstr(N,4),'F',mp.nstr(f,6))
