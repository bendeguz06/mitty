#!/usr/bin/env python3
"""List k=10 orbits (under units x complement) not hit by any partial certificate line."""
import math, itertools
k=10; n=41; red=lambda t: min(t%n, n-t%n); full=set(range(1,21))
units=[a for a in range(1,n) if math.gcd(a,n)==1]
cert=set(tuple(sorted(map(int,l.split()[0].split(',')))) for l in open('../compute/run2/certs/k10.txt') if l.strip())
seen=set(); rem=[]; hit=0; orb=0
for T in itertools.combinations(range(1,21),k):
    if T in seen: continue
    orb+=1; members=[T]; seen.add(T); i=0
    while i<len(members):
        X=members[i]; i+=1
        for a in units:
            Y=tuple(sorted(red(a*t) for t in X))
            for Z in (Y, tuple(sorted(full-set(Y)))):
                if Z not in seen: seen.add(Z); members.append(Z)
    h=sum(1 for m in members if m in cert)
    if h: hit+=1
    else: rem.append(min(members))
    assert h<=1, "two certs in one orbit"
print("orbits",orb,"covered",hit,"remaining",len(rem))
open('k10_remaining_orbit_reps.txt','w').write(''.join(','.join(map(str,r))+'\n' for r in rem))
