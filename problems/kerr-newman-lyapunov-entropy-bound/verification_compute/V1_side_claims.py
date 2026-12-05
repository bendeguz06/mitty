# Side claims (not part of targets): V=4 lam^2 S' on retrograde ring at m=1,q=0.9, a=0 and 0.1; prograde check.
import math
def lam2(m,Q,r): return (m-r)**2*(4*Q-3*m*r)/((Q-m*r)*(r*(3*m+r)-2*Q)**2)
def ring(a,q,s):  # s=-1 retro, +1 pro
    Q=q*q; rp=1+math.sqrt(max(0,1-a*a-Q))
    g=lambda r: r*r-3*r+2*Q+s*2*abs(a)*math.sqrt(r-Q)
    lo,hi=rp+1e-14,4.0
    if g(lo)*g(hi)>0: return None,rp
    for _ in range(200):
        mid=(lo+hi)/2
        if g(lo)*g(mid)<=0: hi=mid
        else: lo=mid
    return (lo+hi)/2,rp
for a in [0,0.1]:
    r,rp=ring(a,0.9,-1); print("retro q=0.9 a=",a,"V=",4*lam2(1,0.81,r)*(rp*rp+a*a))
mx=0
for i in range(300):
  for j in range(300):
    a=i/300; q=j/300
    if a*a+q*q>1: continue
    for s in (-1,1):
      r,rp=ring(a,q,s)
      if r is None or r<=rp: continue
      mx=max(mx,4*lam2(1,q*q,r)*(rp*rp+a*a))
print("max V on both rings grid:",mx," 16/27=",16/27)
