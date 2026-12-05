from decimal import Decimal as D, getcontext
import random
getcontext().prec=40
def lam2(x,p): return (x-1)**2*(3*x-4*p)/((x-p)*(x*x+3*x-2*p)**2)
def avals(x,p):
    c=x*x-3*x+2*p
    a2=c*c/(4*(x-p)); return c,a2
def point(x,p):
    c,a2=avals(x,p)
    if c<0 or a2+p>1 or x<=p: return None
    rp=1+(1-p-a2).sqrt()
    return rp,a2
def vals(x,p):
    pt=point(x,p)
    if pt is None: return None
    rp,a2=pt
    l=lam2(x,p); T=rp*rp+a2
    return 4*l*T, 27*l*T/4, rp, a2, 4*l*(2*x-p)  # last: sufficient (r+<=x)
best=[D(-1)]*3; loc=[None]*3; viol_out=0; n=0; suf_bad=0
N=1500
for i in range(1,N+1):
  p=D(i)/D(N)*D(1)  # q^2 in (0,1]
  p=p-D(1)/D(2*N)
  for j in range(0,3000):
    x=p+D('0.0005')+D(j)*D('0.0025')
    v=vals(x,p)
    if v is None: continue
    n+=1
    if v[2]>=x: viol_out+=1
    if v[4]>1: suf_bad+=1
    for k,val in enumerate((v[0],v[1],v[4])):
      if val>best[k]: best[k]=val; loc[k]=(x,p,v[2],v[3])
print("points",n,"r+>=r0 count",viol_out,"suff>1 count",suf_bad)
for k,nm in enumerate(["4l2T","27l2T/4","4l2(2r0-q2)"]): print(nm,best[k],loc[k])
