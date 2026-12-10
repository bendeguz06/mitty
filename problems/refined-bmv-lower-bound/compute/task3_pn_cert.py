"""Task 3: exact Bernstein certificate for R_n >= 0 on triangle 0<=X<=Y<=1, n=3..7.
Own construction via pn_poly.build (N^6 P_n), 3 charts as in source, adaptive bisection.
Usage: python task3_pn_cert.py n [maxdepth]"""
import sys, time
from math import comb
from gmpy2 import mpq
from pn_poly import build, divide_linear_factor, pmul
n=int(sys.argv[1]); maxd=int(sys.argv[2]) if len(sys.argv)>2 else 12
t0=time.time()
P=build(n)['P']
# check divisibility by (Y-X)^2 (1-Y)^2 using pn_poly's integer division
R=P
for kind in ('YX','YX','1Y','1Y'):
    R,ok=divide_linear_factor(R,kind); assert ok,(kind,'not divisible')
R={k:mpq(v) for k,v in R.items()}
# independent re-multiplication check
chk=pmul(pmul({(0,1):1,(1,0):-1},{(0,1):1,(1,0):-1}),pmul({(0,0):1,(0,1):-1},{(0,0):1,(0,1):-1}))
back=pmul(chk,{k:int(v) for k,v in R.items()})
assert back==P; print('n',n,'P divisible, deg R',max(i+j for i,j in R),'nnz',len(R))

def grid(p):
    a=max(i for i,j in p); b=max(j for i,j in p)
    g=[[mpq(0)]*(b+1) for _ in range(a+1)]
    for (i,j),w in p.items(): g[i][j]=mpq(w)
    return g
def shift(a,t0,h):
    b=list(a); m=len(b)-1
    for k in range(m):
        for i in range(m-1,k-1,-1): b[i]+=t0*b[i+1]
    return [b[i]*h**i for i in range(m+1)]
def bern(a):
    m=len(a)-1
    return [sum(mpq(comb(k,i),comb(m,i))*a[i] for i in range(k+1)) for k in range(m+1)]
def bmin(g,u0,u1,v0,v1):
    cols=[bern(shift([g[i][j] for i in range(len(g))],u0,u1-u0)) for j in range(len(g[0]))]
    g2=[[cols[j][i] for j in range(len(cols))] for i in range(len(g))]
    g3=[bern(shift(r,v0,v1-v0)) for r in g2]
    return min(min(r) for r in g3)
L=min(i+j for i,j in R)
C1={}
for (i,j),w in R.items(): C1[(i,i+j-L)]=C1.get((i,i+j-L),0)+w
g=grid(R)
g=[shift(r,mpq(1),mpq(1)) for r in g]
cols=[shift([g[i][j] for i in range(len(g))],mpq(1),mpq(1)) for j in range(len(g[0]))]
g=[[cols[j][i] for j in range(len(cols))] for i in range(len(g))]
AB={}
for i,row in enumerate(g):
    for j,w in enumerate(row):
        if w==0: continue
        for k in range(i+1):
            key=(k,i-k+j); AB[key]=AB.get(key,0)+(-1)**(i+j)*comb(i,k)*w
AB={k:w for k,w in AB.items() if w!=0}
md=min(i+j for i,j in AB)
ST={}
for (p_,q_),w in AB.items():
    for l in range(q_+1):
        key=(p_+q_-md,p_+l); ST[key]=ST.get(key,0)+w*comb(q_,l)*(-1)**l
ST={k:w for k,w in ST.items() if w!=0}
print('omega0',L,'omega1',md)
h=mpq(1,2)
charts=[('II',grid(C1),(mpq(0),mpq(1),mpq(0),h)),('III',grid(R),(mpq(0),h,h,mpq(1))),('I',grid(ST),(mpq(0),h,mpq(0),mpq(1)))]
ok_all=True
for name,g,box in charts:
    stack=[(box,0)]; nbox=0; gmin=None; fail=0
    while stack:
        (u0,u1,v0,v1),d=stack.pop()
        m=bmin(g,u0,u1,v0,v1)
        if m>0:
            nbox+=1
            if gmin is None or m<gmin: gmin=m
            continue
        if d>=maxd: fail+=1; continue
        if (u1-u0)>=(v1-v0):
            um=(u0+u1)/2; stack+= [((u0,um,v0,v1),d+1),((um,u1,v0,v1),d+1)]
        else:
            vm=(v0+v1)/2; stack+= [((u0,u1,v0,vm),d+1),((u0,u1,vm,v1),d+1)]
    print('chart',name,'positive boxes',nbox,'unresolved',fail,'min coeff',float(gmin) if gmin is not None else None, 'time',round(time.time()-t0,1),flush=True)
    ok_all&=(fail==0)
print('CERTIFIED' if ok_all else 'NOT CERTIFIED', 'n=',n)
