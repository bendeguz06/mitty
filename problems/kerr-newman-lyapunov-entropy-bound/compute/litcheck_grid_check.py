import math
def roots(a,q):
  rp=1+math.sqrt(1-a*a-q*q); out=[]
  for s in (+1,-1):
    f=lambda r: r*r-3*r+2*q*q + s*2*a*math.sqrt(r-q*q)
    lo,hi=rp+1e-12,5.0
    if f(lo)*f(hi)>0: out.append(None); continue
    for _ in range(200):
      mid=(lo+hi)/2
      if f(lo)*f(mid)<=0: hi=mid
      else: lo=mid
    out.append((lo+hi)/2)
  return rp,out
def gkr(r0,q): return (1-r0)**2*(4*q*q-3*r0)/((q*q-r0)*(r0*(3+r0)-2*q*q)**2)
def direct(r0,a,q):
  D=lambda r: r*r-2*r+a*a+q*q
  # find b=L/E with R(r0)=R'(r0)=0, E=1: R=(r^2+a^2-a b)^2 - D (b-a)^2
  R=lambda r,b:(r*r+a*a-a*b)**2-D(r)*(b-a)**2
  # solve R=0 for b near both candidates, pick one with R'=0
  best=None
  for b in [x/1000 for x in range(-12000,12000)]:
    pass
  # analytic: from R=0: r^2+a^2-ab = ±sqrt(D)(b-a) -> b = (r^2+a^2 ∓ a sqrt(D)... ) solve linear
  sD=math.sqrt(D(r0)); cands=[]
  for s in (1,-1):
    b=(r0*r0+a*a+s*sD*a)/(a+s*sD)
    h=1e-5
    dR=(R(r0+h,b)-R(r0-h,b))/(2*h)
    cands.append((abs(dR),b))
  b=min(cands)[1]
  h=1e-4
  R2=(R(r0+h,b)-2*R(r0,b)+R(r0-h,b))/h**2
  tdot=((r0*r0+a*a)/D(r0)*(r0*r0+a*a-a*b)+a*(b-a*1))/r0**2
  return R2/(2*r0**4*tdot**2)
worst={0:0,1:0}
for a in [0.0,0.3,0.6,0.9,0.99]:
  for q in [0.0,0.2,0.5,0.7]:
    if a*a+q*q>=1: continue
    rp,rs=roots(a,q)
    for i,r0 in enumerate(rs):
      if r0 is None: continue
      g=gkr(r0,q); d=direct(r0,a,q)
      S=math.pi*(rp*rp+a*a)
      print(f"a={a} q={q} ring={'pro' if i==0 else 'retro'} r0={r0:.4f} gkr={g:.6f} direct={d:.6f} 27l2={27*g:.4f} ratio_sharp={g*27*S/(4*math.pi):.4f}")
