from region_opt_lib import *
N=1500; m=[D(0)]*4; L=[None]*4
for i in range(1,N+1):
  p=D(i)/D(N)-D(1)/D(2*N)
  for j in range(3000):
    x=p+D('0.0005')+D(j)*D('0.0025')
    if point(x,p) is None: continue
    l=lam2(x,p)
    s=(1-p).sqrt()
    vs=(4*l*(4-p), 27*l*(4-p)/4, 4*l*(1+s)**2, 27*l*(1+s)**2/4)
    for k,v in enumerate(vs):
      if v>m[k]: m[k]=v; L[k]=(x,p)
for k,nm in enumerate(["4l2(4-p)","27l2(4-p)/4","4l2(1+s)^2","27l2(1+s)^2/4"]): print(nm,m[k],L[k])
