from cert2 import *
def padd(*cs):
    r={}
    for c in cs:
        for i,v in c.items(): r[i]=r.get(i,0)+v
    return r
def shift(c,s):  # poly in x -> poly in t, x=s+t
    from math import comb
    r={}
    for i,v in c.items():
        for k in range(i+1): r[k]=r.get(k,0)+v*comb(i,k)*Fr(s)**(i-k)
    return r
H2=padd(F0,F1,F3); H1=padd(F0,F1,F2,F3)
for nm,H,s in (("H2=F0+F1+F3",H2,2),("H1=F(x,1)",H1,2),("H1",H1,Fr(13,5))):
    print(nm,"x=%s+t:"%s,[str(shift(H,s).get(k,0)) for k in range(6)])
