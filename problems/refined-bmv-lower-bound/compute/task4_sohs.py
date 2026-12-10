"""Task 4: tracial SOHS feasibility for f = (1/20)Tr S_{6,3}(X^2,Y^2) - Tr (X^2 Y^2)^3 in free symmetric letters X,Y.
Words of length 6 (homogeneous => degree-6 words suffice), Gram G PSD, parity-block (even/odd #X).
Constraint: for each cyclic class w of length-12 words,  sum_{u,v: u^R v ~ w} G_uv = coef_f(w).
Minimise residual t (inf-norm). Exploratory floating-point (Clarabel / SCS)."""
import itertools, sys, time
import numpy as np, cvxpy as cp
from math import comb
def canon(w): 
    return min(w[i:]+w[:i] for i in range(len(w)))
# f coefficients
f={}
for pos in itertools.combinations(range(6),3):   # positions of B among 6 letters
    w=''.join('YY' if i in pos else 'XX' for i in range(6))
    c=canon(w); f[c]=f.get(c,0)+1/20
c=canon('XXYY'*3); f[c]=f.get(c,0)-1
words=[''.join(w) for w in itertools.product('XY',repeat=6)]
classes={}
def cid(w):
    c=canon(w)
    if c not in classes: classes[c]=len(classes)
    return classes[c]
blocks={0:[w for w in words if w.count('X')%2==0],1:[w for w in words if w.count('X')%2==1]}
cons={}  # class -> list of (block, i, j)
for b,ws in blocks.items():
    for i,u in enumerate(ws):
        for j,v in enumerate(ws):
            k=canon(u[::-1]+v)
            cons.setdefault(k,[]).append((b,i,j))
print('num cyclic classes in Gram products',len(cons),' f classes',len(f),' f classes not in cons',[k for k in f if k not in cons])
Gs={b:cp.Variable((len(ws),len(ws)),PSD=True) for b,ws in blocks.items()}
t=cp.Variable(nonneg=True)
constr=[]
for k,lst in cons.items():
    expr=sum(Gs[b][i,j] for b,i,j in lst)
    constr+= [expr-f.get(k,0)<=t, f.get(k,0)-expr<=t]
for b in Gs: constr.append(cp.trace(Gs[b])<=1000)
solver=sys.argv[1] if len(sys.argv)>1 else 'CLARABEL'
prob=cp.Problem(cp.Minimize(t),constr)
t0=time.time()
prob.solve(solver=getattr(cp,solver),verbose=False)
print(solver,prob.status,'residual t =',t.value,'time',round(time.time()-t0,1))
ev=[np.linalg.eigvalsh(Gs[b].value) for b in Gs]
print('Gram min eig',[e.min() for e in ev],'rank(>1e-6)',[int((e>1e-6).sum()) for e in ev],'trace',[np.trace(Gs[b].value) for b in Gs])
