import numpy as np
rng=np.random.default_rng(1)
n=2000000
G=np.exp(rng.uniform(-12,8,n))
ua=rng.uniform(0,1,n)**rng.choice([1,0.1,3],n); ub=rng.uniform(0,1,n)**rng.choice([1,0.1,3],n)
a=np.sqrt(ua/G); b=np.sqrt(ub/G)
p=a*b; s=a*a+b*b; Xa=1-ua; Xb=1-ub
W0=(1+a*a)*(1+b*b)*(3+s*(1-2*G)+p*p*G*(G-2))
W1=2*p*(-2+s*(G-1)+2*p*p*G)
kap=27**0.25*np.sqrt(Xa*Xb)
fp=0.75*W0**-0.25*W1+kap*p
m=fp<0
print(m.mean())
idx=np.where(m)[0]
for i in idx[:20]:
    print(G[i],ua[i],ub[i],a[i],b[i],fp[i]/p[i])
