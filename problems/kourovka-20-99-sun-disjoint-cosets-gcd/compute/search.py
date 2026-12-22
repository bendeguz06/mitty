"""Kourovka 20.99: look for k pairwise disjoint left cosets whose indices have all pairwise gcds < k (a counterexample). Usage: search.py PART SECONDS"""
import sys,time,math,itertools
def perm(n,*cs):
    p=list(range(n))
    for c in cs:
        for i,x in enumerate(c): p[x]=c[(i+1)%len(c)]
    return tuple(p)
def direct(a,b):
    n=len(a[0]);m=len(b[0]); return [g+tuple(range(n,n+m)) for g in a]+[tuple(range(n))+tuple(n+x for x in h) for h in b]
cyc=lambda n:[perm(n,tuple(range(n)))]
dih=lambda n:[perm(n,tuple(range(n))),tuple(-i%n for i in range(n))]
aff=lambda p,m:[tuple((i+1)%p for i in range(p)),tuple(i*m%p for i in range(p))]
sym=lambda n:[perm(n,tuple(range(n))),perm(n,(0,1))]; alt=lambda n:[perm(n,(0,1,i)) for i in range(2,n)]
G={'S4':sym(4),'S3xS3':direct(sym(3),sym(3)),'A5':alt(5),'S5':sym(5),'PSL27':[perm(7,tuple(range(7))),perm(7,(1,2),(3,6))],'F20':aff(5,2),'F42':aff(7,3),'F21':aff(7,2),'F110':aff(11,2),'D12':dih(12),'D30':dih(30),'D36':dih(36),'D60':dih(60),
'S4xC2':direct(sym(4),cyc(2)),'S4xC3':direct(sym(4),cyc(3)),'S4xS3':direct(sym(4),sym(3)),'A4xA4':direct(alt(4),alt(4)),'S3xD5':direct(sym(3),dih(5)),'S3xF20':direct(sym(3),aff(5,2)),'A4xS3':direct(alt(4),sym(3)),'A5xC2':direct(alt(5),cyc(2)),'C60':cyc(60),'C120':cyc(120),'C6xC30':direct(cyc(6),cyc(30)),'S3xS3xC2':direct(direct(sym(3),sym(3)),cyc(2)),'D6xD10':direct(dih(6),dih(10)),'S3xC30':direct(sym(3),cyc(30))}
mul=lambda a,b:tuple(a[x] for x in b)
def run(name,gens,T):
    E=[tuple(range(len(gens[0])))];ix={E[0]:0}
    for g in E:
        for h in gens:
            x=mul(g,h)
            if x not in ix: ix[x]=len(E);E.append(x)
    n=len(E); M=[[ix[mul(a,b)] for b in E] for a in E]
    def clo(gs):
        s={0};q=[0]
        for x in q:
            for g in gs:
                y=M[x][g]
                if y not in s:s.add(y);q.append(y)
        return frozenset(s)
    C={clo([i]) for i in range(n)};subs=set(C);new=set(C);full=True
    while new:
        nx=set()
        for H in new:
            for K in C:
                if time.time()>T[0]: full=False;break
                if not K<=H:
                    J=clo(list(H)[:0]+[*gen[H],*gen[K]]) if H in gen and K in gen else clo(list(H|K))
                    if J not in subs: subs.add(J);nx.add(J)
            if not full:break
        new=nx if full else set()
    cos=[]
    for H in subs:
        d=n//len(H)
        if d==1: continue
        seen=0
        for a in range(n):
            if not seen>>a&1:
                m=sum(1<<M[a][h] for h in H);seen|=m;cos.append((d,m,a in H))
    done=[];bad=None
    for k in range(5,13):
        c=[x for x in cos]; c.sort()
        # indices: only those that can take part; by translation the member of largest density contains 1
        adj={};ok=True
        def go(ch,cand,need):
            nonlocal ok
            if need==0: return ch
            if len(cand)<need: return None
            for i,x in enumerate(cand):
                if time.time()>T[1]: ok=False;return None
                r=go(ch+[x],[y for y in cand[i+1:] if not y[1]&x[1] and math.gcd(x[0],y[0])<k],need-1)
                if r or not ok:return r
        for i,x in enumerate(c):
            if not x[2]: continue
            r=go([x],[y for y in c if y[0]>=x[0] and y is not x and not y[1]&x[1] and math.gcd(x[0],y[0])<k],k-1)
            if r: bad=(k,[(y[0]) for y in r]);break
            if not ok:break
        if bad or not ok:break
        done.append(k)
    print(name,'order',n,'subgroups',len(subs),'' if full else '(partial)','no counterexample for k in',done,'COUNTEREXAMPLE '+str(bad) if bad else '',flush=True)
gen={}
if __name__=='__main__':
    part,sec=int(sys.argv[1]),float(sys.argv[2]);L=[x for i,x in enumerate(G.items()) if i%3==part];t=time.time()
    for i,(a,b) in enumerate(L):
        rem=(t+sec-time.time())/(len(L)-i);run(a,b,(time.time()+rem*.4,time.time()+rem))
