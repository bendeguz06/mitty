#!/usr/bin/env python3
"""Own orbit count of k-subsets of {1..2k} under G = <x->ax (a unit mod n=4k+1), complement>.
Burnside over the full (non-faithful) group Z_n^* x Z_2, plus direct union-find enumeration."""
import sys, math, itertools
def cycles(perm):
    seen=set(); out=[]
    for s in perm:
        if s in seen: continue
        c=0; t=s
        while t not in seen: seen.add(t); t=perm[t]; c+=1
        out.append(c)
    return out
for k in map(int, sys.argv[1:]):
    n=4*k+1; red=lambda t: min(t%n, n-t%n)
    units=[a for a in range(1,n) if math.gcd(a,n)==1]
    tot=0
    for a in units:
        perm={d:red(a*d) for d in range(1,2*k+1)}
        cyc=cycles(perm)
        # fixed by perm: unions of cycles of total size k
        dp=[0]*(2*k+1); dp[0]=1
        for c in cyc:
            for s in range(2*k,c-1,-1): dp[s]+=dp[s-c]
        tot+=dp[k]
        # fixed by perm∘complement: all cycles even, 2 choices each
        tot+= 0 if any(c%2 for c in cyc) else 2**len(cyc)
    G=2*len(units)
    assert tot%G==0
    eff=len(units)  # |units/{+-1}| * 2
    line="k=%d n=%d |G_eff|=%d subsets=%d orbits_burnside=%d"%(k,n,eff,math.comb(2*k,k),tot//G)
    if k<=10:
        full=set(range(1,2*k+1)); seen=set(); orb=0
        for T in itertools.combinations(range(1,2*k+1),k):
            if T in seen: continue
            orb+=1; stack=[T]; seen.add(T)
            while stack:
                X=stack.pop()
                for a in units:
                    for Y in (tuple(sorted(red(a*t) for t in X)),):
                        for Z in (Y, tuple(sorted(full-set(Y)))):
                            if Z not in seen: seen.add(Z); stack.append(Z)
        line+=" orbits_enum=%d"%orb
    print(line, flush=True)
