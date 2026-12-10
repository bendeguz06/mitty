import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]))
from scan2 import parts
# F/(scale) over Q grid all real, find negatives
n=0;neg=[]
for it in range(100000):
    G=np.exp(rng.uniform(-10,6))
    ua=rng.uniform(0,1)**rng.choice([1,0.2,4]); ub=rng.uniform(0,1)**rng.choice([1,0.2,4])
    a=np.sqrt(ua/G); b=np.sqrt(ub/G)
    p,W0,W1,W2,N0,kap,h=parts(a,b,G)
    Qn=N0/p
    Q=np.concatenate([np.linspace(-3*Qn,3*Qn,2001), Qn*np.exp(np.linspace(-20,5,500))])
    W=W0+W1*Q+W2*Q*Q; N=N0-p*Q
    F=W**3-kap**4*N**4
    sc=W**3+kap**4*N**4
    m=np.argmin(F/sc)
    if F[m]/sc[m]<-1e-9: neg.append((F[m]/sc[m],G,ua,ub,Q[m],Qn,p+h,W[m]))
print(len(neg))
neg.sort()
for x in neg[:10]:print(x)
