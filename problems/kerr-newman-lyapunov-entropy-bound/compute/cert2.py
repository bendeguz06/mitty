from cert import *
def coef(j): return {i:v for (i,jj),v in F.items() if jj==j}
def up(c,x): return sum(v*x**i for i,v in c.items())
F0,F1,F2,F3=[coef(j) for j in range(4)]
bad=[]
for k in range(0,4001):
    x=Fr(3,2)+Fr(k,500)   # 1.5..9.5
    f0=up(F0,x); K=up(F1,x)+up(F3,x)+min(up(F2,x),0)
    m=f0+min(K,0)
    if m<0: bad.append((float(x),float(f0),float(K)))
print("bad count",len(bad), bad[:3], bad[-3:])
# min over x of F0+K at grid where K<0
