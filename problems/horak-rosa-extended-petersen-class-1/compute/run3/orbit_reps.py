#!/usr/bin/env python3
"""Usage: orbit_reps.py K > reps.txt. Min representatives of all orbits of k-subsets of {1..2k} under units mod n and complement."""
import math, itertools, sys
k=int(sys.argv[1]); n=4*k+1; red=lambda t: min(t%n, n-t%n); full=set(range(1,2*k+1))
units=[a for a in range(1,n) if math.gcd(a,n)==1]
seen=set(); orb=0
for T in itertools.combinations(range(1,2*k+1),k):
    if T in seen: continue
    orb+=1; members=[T]; seen.add(T); i=0
    while i<len(members):
        X=members[i]; i+=1
        for a in units:
            Y=tuple(sorted(red(a*t) for t in X))
            for Z in (Y, tuple(sorted(full-set(Y)))):
                if Z not in seen: seen.add(Z); members.append(Z)
    print(','.join(map(str,T)))
print("orbits",orb,file=sys.stderr)
