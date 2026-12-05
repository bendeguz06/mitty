# V3: independent float checks: roots of eq.(4) directly (not via P), bound T>=2pi(r+M), monotonicity of T_min.
import math, random
random.seed(3)
def roots4(M,a,Q,r):
    g=2*M*r-Q*Q; A=-(1-g/r**2); B=-4*math.pi*a*g/r**2; C=4*math.pi**2*(r*r+a*a+a*a*g/r**2)
    if abs(A)<1e-14: return [-C/B]
    D=B*B-4*A*C
    if D<0: return []
    s=math.sqrt(D); return [(-B+s)/(2*A),(-B-s)/(2*A)]
worst=1e9
for _ in range(300000):
    M=1; a=random.random(); Q=random.uniform(-1,1)*math.sqrt(1-a*a)
    rp=1+math.sqrt(max(0,1-a*a-Q*Q)); r=rp+random.random()**3*5
    for T in roots4(M,a,Q,r):
        if T>0: worst=min(worst,T/(2*math.pi*(r+M))-1)
print('min T/(2pi(r+M))-1 =',worst)
def Tmin(a,Q):
    rp=1+math.sqrt(max(0,1-a*a-Q*Q)); best=1e9
    for i in range(1,4000):
        r=rp+ (i/4000)**2*6
        ts=[T for T in roots4(1,a,Q,r) if T>0]
        if ts: best=min(best,min(ts))
    return best/(2*math.pi)
viol=0
for i in range(0,11):
  for j in range(0,11):
    a=i/10; Q=j/10
    if a*a+Q*Q>1: continue
    m=Tmin(a,Q)
    if i<10 and (a+.1)**2+Q*Q<=1 and Tmin(a+.1,Q)>=m: viol+=1
    if j<10 and a*a+(Q+.1)**2<=1 and Tmin(a,Q+.1)>=m: viol+=1
print('monotonicity violations', viol, 'Tmin(0,0)', Tmin(0,0), 3*math.sqrt(3), 'Tmin(.99,0)',Tmin(.99,0))
