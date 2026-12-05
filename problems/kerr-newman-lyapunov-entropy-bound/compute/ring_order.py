import math
for a,q in [(0.3,0.7),(0.6,0.5),(0.9,0.3),(0.5,0.0),(0.0,0.5)]:
    out={}
    for s in (+1,-1):
        f=lambda r: r*r-3*r+2*q*q+s*2*a*math.sqrt(r-q*q)
        lo,hi=1+math.sqrt(1-a*a-q*q)+1e-12,6.0
        if f(lo)*f(hi)>0: out[s]=None; continue
        for _ in range(200):
            m=(lo+hi)/2
            if f(lo)*f(m)<=0: hi=m
            else: lo=m
        out[s]=lo
    print(a,q,"root(+2a sqrt term: prograde)=",out[1],"root(-2a sqrt: retrograde, r^2-3r+2q^2=+2a sqrt)=",out[-1])
