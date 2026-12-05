"""Minimal multivariate integer polynomials over named vars (stdlib only)."""
from collections import defaultdict
from reflect import parse
def padd(a,b,s=1):
    r=defaultdict(int,a)
    for k,v in b.items(): r[k]+=s*v
    return {k:v for k,v in r.items() if v}
def pmul(a,b):
    r=defaultdict(int)
    for k1,v1 in a.items():
        for k2,v2 in b.items():
            r[tuple(i+j for i,j in zip(k1,k2))]+=v1*v2
    return {k:v for k,v in r.items() if v}
def topoly(e, vars, subst=None):
    n=len(vars); k=e[0]
    if k=='num': return {(0,)*n:e[1]} if e[1] else {}
    if k=='var':
        if subst and e[1] in subst: return subst[e[1]]
        z=[0]*n; z[vars.index(e[1])]=1; return {tuple(z):1}
    if k=='neg': return padd({},topoly(e[1],vars,subst),-1)
    if k=='^':
        b=topoly(e[1],vars,subst); r={(0,)*n:1}
        for _ in range(e[2]): r=pmul(r,b)
        return r
    a=topoly(e[1],vars,subst); b=topoly(e[2],vars,subst)
    return padd(a,b) if k=='+' else padd(a,b,-1) if k=='-' else pmul(a,b)
def P(s, vars, subst=None): return topoly(parse(s), vars, subst)
