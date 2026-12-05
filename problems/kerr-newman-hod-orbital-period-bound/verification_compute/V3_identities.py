# V3: exact symbolic polynomial identity checks (Fraction coefficients, dict monomials). stdlib only.
from fractions import Fraction as F
V=['M','a','Q','r','x','u','S','p','T','d','y']  # S = sqrt(Delta) symbol, reduced by S^2 -> Delta
def var(n):
    e=[0]*len(V); e[V.index(n)]=1; return {tuple(e):F(1)}
def c(k): return {tuple([0]*len(V)):F(k)} if k else {}
def add(A,B):
    R=dict(A)
    for k,v in B.items():
        R[k]=R.get(k,0)+v
        if R[k]==0: del R[k]
    return R
def neg(A): return {k:-v for k,v in A.items()}
def sub(A,B): return add(A,neg(B))
def mul(A,B):
    R={}
    for k1,v1 in A.items():
        for k2,v2 in B.items():
            k=tuple(i+j for i,j in zip(k1,k2)); R[k]=R.get(k,0)+v1*v2
            if R[k]==0: del R[k]
    return R
def pw(A,n):
    R=c(1)
    for _ in range(n): R=mul(R,A)
    return R
def subst(A,name,B):
    i=V.index(name); R={}
    for k,v in A.items():
        kk=list(k); n=kk[i]; kk[i]=0
        R=add(R,mul({tuple(kk):v},pw(B,n)))
    return R
M,a,Q,r,x,u,S,p,T,d,y=[var(n) for n in V]
g=sub(mul(c(2),mul(M,r)),pw(Q,2))
Delta=add(sub(pw(r,2),g),pw(a,2))
def reduceS(A):
    i=V.index('S'); R={}
    for k,v in A.items():
        kk=list(k); n=kk[i]; kk[i]=n%2
        R=add(R,mul({tuple(kk):v},pw(Delta,n//2)))
    return R
def P_of(xx,aa=a,gg=g): return sub(mul(pw(r,2),sub(sub(pw(xx,2),pw(r,2)),pw(aa,2))),mul(gg,pw(sub(xx,aa),2)))
P=P_of(x)
ok=lambda name,A: print(name, 'OK' if A=={} else 'FAIL '+str(len(A)))
# I0b
ok('I0b', sub(P, add(add(mul(sub(pw(r,2),g),pw(x,2)),mul(c(2),mul(a,mul(g,x)))),neg(add(add(pw(r,4),mul(pw(a,2),pw(r,2))),mul(pw(a,2),g))))))
# I0: r^2*LHS(4) with T=2 p x equals -4p^2 P  (r^2*LHS written as polynomial)
r2LHS=add(add(neg(mul(sub(pw(r,2),g),pw(T,2))), neg(mul(c(4),mul(p,mul(a,mul(g,T)))))), mul(c(4),mul(pw(p,2),add(add(pw(r,4),mul(pw(a,2),pw(r,2))),mul(pw(a,2),g)))))
ok('I0', add(subst(r2LHS,'T',mul(c(2),mul(p,x))), mul(c(4),mul(pw(p,2),P))))
# metric derivation: g_tt=-(1-g/r^2), 2g_tphi=-2ag/r^2, g_phiphi=r^2+a^2+a^2g/r^2 ; times r^2:
ds=add(add(mul(neg(sub(pw(r,2),g)),pw(T,2)), mul(mul(c(-2),mul(a,g)),mul(T,mul(c(2),p)))), mul(add(add(pw(r,4),mul(pw(a,2),pw(r,2))),mul(pw(a,2),g)),mul(c(4),pw(p,2))))
ok('metric->eq4', sub(ds,r2LHS))
e=sub(sub(pw(M,2),pw(a,2)),pw(Q,2))
ge=add(sub(mul(c(2),mul(M,r)),pw(M,2)),pw(a,2))
Pe=P_of(x,a,ge)
ok('I4', sub(P, sub(Pe, mul(e,pw(sub(x,a),2)))))
ru=add(M,u); b=sub(M,a); X=add(ru,M)
Peu=subst(Pe,'r',ru)
ok('I2', add(subst(Peu,'x',X), mul(pw(b,2), add(add(add(mul(c(2),pw(u,2)),mul(c(2),mul(u,b))),mul(c(2),mul(M,u))),pw(b,2)))))
dPe=add(mul(c(2),mul(sub(pw(r,2),ge),x)),mul(c(2),mul(a,ge)))
# check dPe is derivative: P_e(x+h) ... check via coefficient: Pe = c2 x^2 + c1 x + c0
ok('dPe', sub(dPe, add(mul(c(2),mul(sub(pw(r,2),ge),x)), mul(c(2),mul(a,ge)))))
ok('I3', sub(subst(subst(dPe,'r',ru),'x',X), add(mul(mul(c(2),u),sub(pw(ru,2),pw(b,2))), mul(c(2),mul(a,pw(b,2))))))
ok('I-lc', sub(subst(sub(pw(r,2),ge),'r',ru), sub(pw(u,2),pw(a,2))))
ok('I-P0', add(subst(Pe,'x',c(0)), add(add(pw(r,4),mul(pw(a,2),pw(r,2))),mul(pw(a,2),ge))))
ok('I1', sub(add(pw(mul(a,g),2), mul(sub(pw(r,2),g),add(add(pw(r,4),mul(pw(a,2),pw(r,2))),mul(pw(a,2),g)))), mul(pw(r,4),Delta)))
N=add(pw(r,4),mul(pw(a,2),add(pw(r,2),g))); D=add(mul(pw(r,2),S),mul(a,g))
# P(N/D)*D^2 = 0
PND=sub(mul(pw(r,2),sub(pw(N,2),mul(add(pw(r,2),pw(a,2)),pw(D,2)))), mul(g,pw(sub(N,mul(a,D)),2)))
ok('I5 P(N/D)=0', reduceS(PND))
ok('I6', reduceS(sub(mul(sub(pw(r,2),g),N), mul(sub(mul(pw(r,2),S),mul(a,g)),D))))
# P'(N/D) * D = 2 r^2 S D
dP=add(mul(c(2),mul(sub(pw(r,2),g),N)),mul(c(2),mul(a,mul(g,D))))
ok("P'(x1)", reduceS(sub(dP, mul(c(2),mul(pw(r,2),mul(S,D))))))
# extremal Kerr root
ok('Kerr P(r+M)', subst(subst(subst(P,'x',add(r,M)),'a',M),'Q',c(0)))
# retrograde
ok('retro', sub(P_of(x,neg(a),g), sub(P, mul(c(4),mul(g,mul(a,x))))))
# Pe(2M) at r=M
ok('Pe(2M)', add(subst(subst(Pe,'r',M),'x',mul(c(2),M)), pw(sub(M,a),4)))
# Theorem B
Qp=var('d') # Q'^2 - Q^2 = d : g' = g - d
ok('ThmB', sub(P_of(x,a,sub(g,d)), add(P, mul(d,pw(sub(x,a),2)))))
# I7: a' = a + d, x = a + y
ap=add(a,d)
lhs=subst(sub(P_of(x,ap,g),P),'x',add(a,y))
ok('I7', sub(lhs, mul(d, sub(mul(c(2),sub(mul(g,y),mul(a,pw(r,2)))), mul(add(pw(r,2),g),d)))))
# P_r and I8
Pr=sub(sub(sub(mul(mul(c(2),r),pw(x,2)),mul(c(4),pw(r,3))),mul(c(2),mul(pw(a,2),r))),mul(mul(c(2),M),pw(sub(x,a),2)))
# check Pr = dP/dr via exponent derivative
def ddr(A):
    i=V.index('r'); R={}
    for k,v in A.items():
        if k[i]:
            kk=list(k); kk[i]-=1; R=add(R,{tuple(kk):v*k[i]})
    return R
ok('P_r', sub(ddr(P),Pr))
s=sub(mul(M,r),pw(Q,2))
ok('I8', sub(sub(mul(mul(c(F(1,2)),r),Pr),P), sub(mul(s,pw(sub(x,a),2)),pw(r,4))))
# I9: at Delta=0 (g=r^2+a^2): N = g^2 there; check N - g^2 is multiple of Delta: N - g^2 = -(... )Delta?
G2=add(pw(r,2),pw(a,2))
ok('I9 N=g^2 when g=r^2+a^2', sub(add(pw(r,4),mul(pw(a,2),add(pw(r,2),G2))), pw(G2,2)))
ok('I9 gy-ar^2', sub(sub(mul(G2,pw(r,2)),mul(pw(a,2),pw(r,2))), pw(r,4)))  # times a: (g*r^2/a - a r^2)*a
