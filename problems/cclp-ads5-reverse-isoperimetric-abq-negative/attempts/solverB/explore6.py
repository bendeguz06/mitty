import numpy as np, warnings
warnings.filterwarnings('ignore')
from scipy.optimize import minimize
rng=np.random.default_rng(4)
def parts(a,b,q,G):
    x,y=a*a,b*b
    W=(1+x)*(1+y)*(3+(x+y)*(1-2*G)+x*y*G*(G-2))-2*a*b*q*(-2+(x+y)*(G-1)+2*x*y*G)+q*q*(x+y-2*x*y*G)
    N=(1+x)*(1+y)+a*b*q
    return W,N,W**3-27*N**4*(1-G*x)**2*(1-G*y)**2
def run(mode):
    def mapz(z):
        G=np.exp(5*np.tanh(z[0]/5))
        if mode=='inbox':
            a=1/(1+np.exp(-6*np.tanh(z[1]/6)))/np.sqrt(G); b=1/(1+np.exp(-6*np.tanh(z[2]/6)))/np.sqrt(G)
        else:
            a=np.exp(4*np.tanh(z[1]/4)); b=np.exp(4*np.tanh(z[2]/4))
        q=6*np.sinh(np.tanh(z[3]/6)*3)
        return a,b,q,G
    def obj(z):
        a,b,q,G=mapz(z); W,N,f=parts(a,b,q,G)
        return f/(W**2+N**2)**1.5/(1+abs(q))**3
    best=[]
    for k in range(600):
        r=minimize(obj,rng.uniform(-8,8,4),method='Nelder-Mead',options={'maxiter':3000})
        best.append((r.fun,mapz(r.x)))
    best.sort(key=lambda t:t[0])
    for v,(a,b,q,G) in best[:4]:
        print(mode,v,'a b q G',a,b,q,G,'Ga2',G*a*a,G*b*b,'T',1+G*(2+a*a+b*b)-(a*b+q)**2,'abq',a*b*q)
run('inbox'); run('free')
