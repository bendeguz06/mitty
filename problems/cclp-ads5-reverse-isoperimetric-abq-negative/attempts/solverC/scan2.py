import numpy as np
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(2)
def parts(a,b,G):
    p=a*b; s=a*a+b*b
    W0=(1+a*a)*(1+b*b)*(3+s*(1-2*G)+p*p*G*(G-2))
    W1=2*p*(-2+s*(G-1)+2*p*p*G)
    W2=s-2*p*p*G
    N0=(1+a*a)*(1+b*b)
    kap=27**0.25*np.sqrt((1-a*a*G)*(1-b*b*G))
    h=np.sqrt(1+G*(2+s))
    return p,W0,W1,W2,N0,kap,h
def main():
    worst=[]
    cnt=0;bad=0;badh=0
    for it in range(200000):
        G=np.exp(rng.uniform(-10,6))
        ua=rng.uniform(0,1)**rng.choice([1,0.2,4]); ub=rng.uniform(0,1)**rng.choice([1,0.2,4])
        a=np.sqrt(ua/G); b=np.sqrt(ub/G)
        p,W0,W1,W2,N0,kap,h=parts(a,b,G)
        Qn=N0/p  # N=0
        f=lambda Q: ((W0+W1*Q+W2*Q*Q)**0.75-kap*(N0-p*Q))/N0
        res=minimize_scalar(f,bounds=(0,Qn),method='bounded',options={'xatol':1e-12})
        Qs=res.x
        cnt+=1
        if res.fun<0:
            bad+=1
            Qmax=p+h
            if Qs<=Qmax: badh+=1
            worst.append((res.fun,G,ua,ub,Qs,Qmax,Qn))
    print(cnt,bad,badh)
    worst.sort()
    for w in worst[:10]: print(w)
    
if __name__=="__main__": main()
