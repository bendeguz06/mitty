import random, math
random.seed(3); bad=0; n=0
for _ in range(2000000):
    G=random.uniform(0,25); am=1/math.sqrt(G) if G>0 else 10
    a=random.uniform(-am,am); b=random.uniform(-am,am)
    h2=1+G*(2+a*a+b*b); h=math.sqrt(h2)
    q=random.uniform(-a*b-h,-a*b+h)  # (ab+q)^2<=h2
    if a*b*q>=0: continue
    n+=1
    N=(1+a*a)*(1+b*b)+a*b*q
    if N<=0: bad+=1
print(n,bad)
