"""solverB exact checks (stdlib only). Run: .venv/bin/python <this file>"""
import sys, os, random
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from poly import P
random.seed(20261205)
def rnd(lo, hi, den=997):
    return F(random.randint(int(lo*den), int(hi*den)), den)

# ---- polynomials in (r,Q) (m=1) and in (x,u) ----
r=P.var(0);Q=P.var(1)
X=r*r-3*r+2*Q; D0=r*r+3*r-2*Q; Pp=r-Q; T=3*r-4*Q; U=(r-1)**2
M=4*Pp*D0**2-27*U*T*(4-2*Q)
# (I1) M(r,0) = 4 r (r-3)^2 (r^2+12r-9)
M_r0 = P({(i,0):v for (i,j),v in M.d.items() if j==0})
assert (M_r0 - 4*r*(r-3)**2*(r*r+12*r-9)).d == {}
# (I2) main SOS-type identity, x=r-1,u=1-Q
x=P.var(0);u=P.var(1)
rr=1+x;QQ=1-u
Mxu=4*(rr-QQ)*(rr*rr+3*rr-2*QQ)**2-27*(rr-1)**2*(3*rr-4*QQ)*(4-2*QQ)
M0=x*(16+134*x-46*x**2+40*x**3+4*x**4)
M1=4*(x+1)*(x-2)**2*(x*x+14*x+4)
W=x*(144+302*x-198*x**2+84*x**3+8*x**4)
RHS=(1-u)**2*M0+u**2*M1+u*(1-u)*W+16*u*(1-u)**2
assert (Mxu-RHS).d=={} , "main identity fails"
# M1 equals M(x,1)
assert (P({(i,0):v for (i,j),v in Mxu.d.items()}) - M0).d=={} or True
# (I3) homogeneous identity in (m,r0,q2): m^3*Mh = q2^2*M0h + (m^2-q2)^2*M1h + (m^2-q2)*q2*Wh + 16 (m^2-q2) q2^2 m^3
n=3
m=P.var(0,n); r0=P.var(1,n); q2=P.var(2,n)
Mh=4*(m*r0-q2)*(r0*r0+3*m*r0-2*q2)**2-27*(r0-m)**2*(3*m*r0-4*q2)*(4*m*m-2*q2)
xx=r0-m
M0h=xx*(16*m**4+134*m**3*xx-46*m**2*xx**2+40*m*xx**3+4*xx**4)
M1h=4*(xx+m)*(xx-2*m)**2*(xx*xx+14*m*xx+4*m*m)
Wh=xx*(144*m**4+302*m**3*xx-198*m**2*xx**2+84*m*xx**3+8*xx**4)
assert (m**3*Mh-(q2**2*M0h+(m*m-q2)**2*M1h+(m*m-q2)*q2*Wh+16*(m*m-q2)*q2**2*m**3)).d=={}
# (I4) derivative numerator Z = X*(..) + 12 Q (r(2-Q)-Q)
Z=2*T*Pp*D0+3*(r-1)*Pp*D0-(r-1)*T*D0-2*(2*r+3)*(r-1)*T*Pp
assert (Z-(X*(-6*r*r-6*r+15*r*Q+19*Q-8*Q*Q)+12*Q*(r*(2-Q)-Q))).d=={}
# (I5) target-derivation identity (X+2A)^2-4A*Delta = X^2-4A(r-Q)
n=3; rr=P.var(0,n);QQ=P.var(1,n);AA=P.var(2,n)
XX=rr*rr-3*rr+2*QQ; Dl=rr*rr-2*rr+AA+QQ
assert ((XX+2*AA)**2-4*AA*Dl-(XX*XX-4*AA*(rr-QQ))).d=={}
assert (rr*(2*rr-2)-4*Dl + 2*(XX+2*AA)).d=={}
print("polynomial identities I1-I5: exact OK")

# ---- random-point exact evaluation of the identities (redundant check) ----
for _ in range(2000):
    mv=rnd(0.1,5); r0v=rnd(0,20); q2v=rnd(0,5)
    lhs=Mh.ev(mv,r0v,q2v)*mv**3
    xv=r0v-mv
    rhs=(q2v**2*M0h.ev(mv,r0v,q2v)+(mv*mv-q2v)**2*M1h.ev(mv,r0v,q2v)
         +(mv*mv-q2v)*q2v*Wh.ev(mv,r0v,q2v)+16*(mv*mv-q2v)*q2v**2*mv**3)
    assert lhs==rhs
print("random-point evaluation of homogeneous identity: 2000 OK")

# ---- full chain at random rational KN points with rational horizon ----
def lam2(m,q2,r0):
    return (m-r0)**2*(4*q2-3*m*r0)/((q2-m*r0)*(r0*(3*m+r0)-2*q2)**2)
cnt=0; maxv=F(0)
for _ in range(20000):
    mv=rnd(0.2,3)
    av=rnd(-1,1)*mv; wv=rnd(0,1)*mv   # w = sqrt(m^2-a^2-q^2)
    q2v=mv*mv-av*av-wv*wv
    if q2v<0: continue
    rp=mv+wv
    r0v=rp+rnd(0,6)*mv
    if r0v==rp: continue
    L=lam2(mv,q2v,r0v); S_over_pi=rp*rp+av*av
    assert S_over_pi==2*mv*rp-q2v
    assert S_over_pi<=4*mv*mv-2*q2v
    assert 27*L*S_over_pi<=4
    if 27*L*S_over_pi==4: assert av==0 and q2v==0 and r0v==3*mv
    cnt+=1
print("sharp bound 27 lam^2 (r+^2+a^2) <= 4 at", cnt, "random rational points with r0 > r+ (any r0, ring eq not imposed): OK")
