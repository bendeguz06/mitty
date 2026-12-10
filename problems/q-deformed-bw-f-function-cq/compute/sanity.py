import numpy as np
from qbw import *
rng=np.random.default_rng(0)
# gradient check
n=4;q=0.7
A=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));B=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
x=pack(A,B,True);_,g=obj(x,n,q,True)
e=1e-6;gn=np.array([(obj(x+e*np.eye(len(x))[i],n,q,True)[0]-obj(x-e*np.eye(len(x))[i],n,q,True)[0])/(2*e) for i in range(len(x))])
print("grad err",abs(g-gn).max())
# trace formula check
f2=np.trace(A.conj().T@B.conj().T@B@A+q*B.conj().T@A.conj().T@A@B-(1+q)/2*(A.conj().T@B.conj().T@A@B+B.conj().T@A.conj().T@B@A)).real
cm=lambda X,Y,q:X@Y-q*Y@X
f3=np.trace(cm(B,A,1).conj().T@cm(B,A,q)).real
print("f forms",fval(A,B,q),f2,f3)
# n=2 sharpness, normal-A, q grid
for q in [-5,-1,-.5,0,.5,1,3,10]:
    best=0
    for s in range(20):
        r,_,_=opt(*randinit(rng,2,True,0),q,True); best=max(best,r)
    print("n=2 cplx q",q,"best ratio",best)
# normal A: A diagonal unitary-conjugated
for q in [-3,0,2]:
    best=0
    for s in range(20):
        n=4
        A=np.diag(rng.standard_normal(n)+1j*rng.standard_normal(n)); B=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
        # optimise B only with A fixed: reuse full opt but report sup over random normal A's (no constraint maintained) -> just evaluate
        best=max(best,ratio(A,B,q))
    print("normal A random eval q",q,best)
