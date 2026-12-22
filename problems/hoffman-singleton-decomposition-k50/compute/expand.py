"""Turn base copies found by z7.cpp into explicit 6-packings. Usage: expand.py U LISTFILE OUT.json"""
import sys,json,collections
U=int(sys.argv[1]); raw=open(sys.argv[2],'rb').read()
pairs=[(i,j) for i in range(7) for j in range(i+1,7)]
def slot(s):
    if s<7: return [(49,7*s+a) for a in range(7)]
    if s<28: i,d=divmod(s-7,3); return [(7*i+a,7*i+(a+d+1)%7) for a in range(7)]
    q,d=divmod(s-28,7); i,j=pairs[q]; return [(7*i+a,7*j+(a+d)%7) for a in range(7)]
def sig(v):
    if v==49: return v
    i,a=divmod(v,7); return 7*((i+1)%6 if i<6 else 6)+a*U%7
out=[];left=collections.Counter()
for n in range(0,len(raw),25):
    g=[tuple(sorted(e)) for s in raw[n:n+25] for e in slot(s)]; cs=[]
    for _ in range(6): cs.append(sorted(g)); g=[tuple(sorted((sig(a),sig(b)))) for a,b in g]
    used=set(e for c in cs for e in c); assert len(used)==1050
    rest=[(a,b) for a in range(50) for b in range(a+1,50) if (a,b) not in used]
    N=[set() for _ in range(50)]
    for a,b in rest: N[a].add(b);N[b].add(a)
    tri=sum(len(N[a]&N[b]) for a,b in rest)//3; four=sum((lambda c:c*(c-1)//2)(len(N[a]&N[b])) for a in range(50) for b in range(a+1,50))//2
    left[(tuple(sorted(set(map(len,N)))),tri,four)]+=1
    out.append(cs)
print('packings',len(out),'leftover graph (degrees, triangles, 4-cycles):',dict(left)); json.dump(out[0],open(sys.argv[3],'w'))
