"""Numerically check Prop 2 identity (eq:id) for n=3..8 with random diag A, random PSD/Hermitian B (d=3)."""
import numpy as np
from hunt import compositions, Aavg
rng=np.random.default_rng(5)
def Delta(n,x,y,z):
    cs=list(compositions(n,3))
    return np.mean([x**a*y**b*z**c for a,b,c in cs])-(x*y*z)**(n/3)
for n in range(3,9):
    worst=0
    for _ in range(200):
        a=rng.uniform(0,2,3); A=np.diag(a)
        M=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); B=M@M.conj().T if rng.random()<.7 else (M+M.conj().T)
        lhs=Aavg(A,B,n,3,list(compositions(n,3)))-np.trace(np.linalg.matrix_power(np.diag(a**(n/3))@B,3)).real
        rhs=sum(3*B[p,p].real*abs(B[p,q])**2*Delta(n,a[p],a[p],a[q]) for p in range(3) for q in range(3) if p!=q)+6*(B[0,1]*B[1,2]*B[2,0]).real*Delta(n,*a)
        worst=max(worst,abs(lhs-rhs)/(abs(lhs)+abs(rhs)+1e-12))
    print(n,'max rel err of identity',worst)
