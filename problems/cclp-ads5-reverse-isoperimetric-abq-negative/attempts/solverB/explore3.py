import numpy as np
rng=np.random.default_rng(1)
def F(a,b,p,G):
    x,y=a*a,b*b; q=-p
    W=(1+x)*(1+y)*(3+(x+y)*(1-2*G)+x*y*G*(G-2))-2*a*b*q*(-2+(x+y)*(G-1)+2*x*y*G)+q*q*(x+y-2*x*y*G)
    N=(1+x)*(1+y)+a*b*q
    return W,N,W**3-27*N**4*(1-G*x)**2*(1-G*y)**2
n=2000000
G=np.exp(rng.uniform(-8,4,n))
a=rng.uniform(0,1,n)/np.sqrt(G); b=rng.uniform(0,1,n)/np.sqrt(G)
p=np.exp(rng.uniform(-6,6,n))
T=1+G*(2+a*a+b*b)-(a*b-p)**2
W,N,f=F(a,b,p,G)
ok=(N>0)
print('N>0 frac',ok.mean(),'T>=0 frac',(T>=0).mean())
bad=(f<0)&ok
print('F<0 w/o T among N>0:',bad.sum(), ' with T:',(bad&(T>=0)).sum())
# where F<0 without T: how far T is
i=np.where(bad)[0][:10]
for j in i: print(a[j],b[j],p[j],G[j],T[j], W[j],N[j])
# with T but W<0?
print('W<0 with T',((W<0)&(T>=0)).sum())
bad2=(f<0)
print('F<0 anywhere',bad2.sum(), 'min N among those', N[bad2].min() if bad2.any() else None, 'max N',N[bad2].max() if bad2.any() else None)
print('ratio p/(t+h) min among F<0', (p/(a*b+np.sqrt(1+G*(2+a*a+b*b))))[bad2].min())
# W<0 region?
print('W<0 count',(W<0).sum(), 'W<0 & N>0', ((W<0)&(N>0)).sum())
