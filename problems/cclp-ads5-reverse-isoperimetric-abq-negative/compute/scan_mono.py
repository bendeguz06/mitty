"""Random scan (float, heuristic): min R over the abq<0 domain and sign of d(log R^12)/dq along q<0
(a,b>0).  Also records min R in the stricter 'statement' horizon domain.  Usage: python scan_mono.py SEED N"""
import math, random, sys
from search import logR12
random.seed(int(sys.argv[1])); N=int(sys.argv[2])
minR=(9,None); npos=nneg=0; worst_neg=None; cnt=0
for _ in range(N):
    g=math.exp(random.uniform(-6,4))
    a=random.random()**random.choice([1,0.2,5])/g; b=random.random()**random.choice([1,0.2,5])/g
    h=math.sqrt(1+g*g*(2+a*a+b*b)); lo=-a*b-h; hi=min(0.0,-a*b+h)
    if hi<=lo: continue
    t=random.random()**random.choice([1,0.1,10]); q=lo+(hi-lo)*t
    if q>=0: continue
    v=logR12(a,b,q,g)
    if v is None: continue
    cnt+=1
    R=math.exp(v/12)
    if R<minR[0]: minR=(R,(a,b,q,g))
    e=1e-7*max(1,abs(q)); v2=logR12(a,b,q+e,g); v1=logR12(a,b,q-e,g)
    if v1 is None or v2 is None: continue
    d=(v2-v1)/(2*e)
    if d>0:
        npos+=1
        if worst_neg is None or d>worst_neg[0]: worst_neg=(d,(a,b,q,g))
    else: nneg+=1
print("admissible",cnt,"minR",minR)
print("dlogR12/dq <0 (R grows with |q|):",nneg," >0:",npos," largest positive derivative at",worst_neg)
