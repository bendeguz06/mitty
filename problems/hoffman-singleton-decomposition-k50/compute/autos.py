"""One automorphism of the Hoffman-Singleton graph per cycle type, by random backtracking. Output: lines 'order cycletype | permutation'."""
import random,collections,math,sys
random.seed(3); P=lambda j,i:j*5+i%5; Q=lambda j,i:25+j*5+i%5; A=[set() for _ in range(50)]
for j in range(5):
    for i in range(5):
        for a,b in [(P(j,i),P(j,i+1)),(Q(j,i),Q(j,i+2))]+[(P(j,i),Q(k,i+j*k)) for k in range(5)]: A[a].add(b);A[b].add(a)
order=[0]
while len(order)<50: order.append(max((v for v in range(50) if v not in order),key=lambda v:len(A[v]&set(order))))
def rnd():
    im=[-1]*50;used=set()
    def go(t):
        if t==50: return True
        v=order[t]; C=None
        for w in order[:t]:
            if w in A[v]: C=A[im[w]]-used if C is None else C&A[im[w]]
        C=list(range(50)) if C is None else list(C); random.shuffle(C)
        for x in C:
            if all((im[w] in A[x])==(w in A[v]) for w in order[:t]):
                im[v]=x;used.add(x)
                if go(t+1): return True
                used.discard(x);im[v]=-1
        return False
    go(0); return tuple(im)
def cyc(p):
    s=set();r=[]
    for i in range(50):
        if i not in s:
            L=0
            while i not in s: s.add(i);i=p[i];L+=1
            r.append(L)
    return tuple(sorted(r))
def pw(p,k):
    q=tuple(range(50))
    for _ in range(k): q=tuple(p[x] for x in q)
    return q
T={}
for _ in range(1500):
    g=rnd(); n=math.lcm(*cyc(g))
    for d in range(1,n):
        if n%d==0: h=pw(g,d); T.setdefault(cyc(h),h)
for c,h in sorted(T.items(),key=lambda t:math.lcm(*t[0])):
    assert all((h[a] in A[h[b]])==(a in A[b]) for a in range(50) for b in range(50))
    print(math.lcm(*c),dict(collections.Counter(c)),'|',*h)
