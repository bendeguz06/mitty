"""Leader-Long: seek an antipodal 2-colouring of Q_n (opposite edges differ) with NO monochromatic antipodal geodesic, invariant under a coordinate permutation.
SAT = counterexample. Usage: cegar.py SECONDS"""
import sys,time,random
from pysat.solvers import Cadical153
def run(n,name,pi,T):
    full=(1<<n)-1
    def act(x): return sum(1<<pi[i] for i in range(n) if x>>i&1)
    par={}
    def key(x,i): x&=~(1<<i); return x*n+i
    var={};nv=0
    for x in range(1<<n):
        for i in range(n):
            if x>>i&1 or key(x,i) in var: continue
            nv+=1;y,j=x,i
            while key(y,j) not in var or abs(var[key(y,j)])!=nv:
                var[key(y,j)]=nv;z=full&~y
                k2=key(z,j)
                if k2 in var and var[k2]==nv: print(n,name,'symmetry incompatible with antipodality');return
                var[k2]=-nv;y,j=act(y),pi[j]
    s=Cadical153();s.add_clause([1]);it=0
    while time.time()<T:
        if not s.solve(): print(f'n={n} {name}: UNSAT, no counterexample of this symmetry ({it} rounds)',flush=True);return
        m=s.get_model();m+=[-(q+1) for q in range(len(m),nv)];col=lambda x,i:(lambda v:m[abs(v)-1]*v>0)(var[key(x,i)]);it+=1;bad=0
        L=list(range(1<<(n-1)));random.shuffle(L)
        for st in L:
            # reach by red edges along subsets of directions
            pre={0:None};fr=[0]
            for d in range(n):
                nf=[]
                for sub in fr:
                    o=list(range(n));random.shuffle(o)
                    for i in o:
                        if not sub>>i&1 and sub|1<<i not in pre and col(st^sub,i): pre[sub|1<<i]=i;nf.append(sub|1<<i)
                fr=nf
            if full in pre:
                sub=full;c=[]
                while sub: i=pre[sub];sub^=1<<i;c.append(-var[key(st^sub,i)])
                s.add_clause(list(set(c)));bad+=1
                if bad>=40:break
        if not bad: print(f'n={n} {name}: COUNTEREXAMPLE FOUND',flush=True);return
    print(f'n={n} {name}: undecided after {it} rounds',flush=True)
t=time.time();sec=float(sys.argv[1])
for n,ns,pi in ((5,'none',list(range(5))),(6,'none',list(range(6))),(7,'7-cycle',[(i+1)%7 for i in range(7)]),(8,'7-cycle',[(i+1)%7 for i in range(7)]+[7]),(9,'9-cycle',[(i+1)%9 for i in range(9)]),(9,'7-cycle',[(i+1)%7 for i in range(7)]+[7,8])): run(n,ns,pi,min(t+sec,time.time()+sec/3))
