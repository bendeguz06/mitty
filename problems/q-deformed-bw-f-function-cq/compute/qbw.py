import numpy as np, sys, json, time
from scipy.optimize import minimize
def c(q): return ((1+q)+np.sqrt(2*(1+q*q)))/2
def fval(A,B,q):
    X=A@B; Y=B@A
    return (np.vdot(Y,Y)+q*np.vdot(X,X)-(1+q)*np.vdot(Y,X)).real
def ratio(A,B,q):
    return fval(A,B,q)/(c(q)*np.vdot(A,A).real*np.vdot(B,B).real)
def ratio_grad(A,B,q):
    X=A@B; Y=B@A
    f=(np.vdot(Y,Y)+q*np.vdot(X,X)-(1+q)*np.vdot(Y,X)).real
    P=2*Y-(1+q)*X; Q=2*q*X-(1+q)*Y
    gA=B.conj().T@P+Q@B.conj().T
    gB=P@A.conj().T+A.conj().T@Q
    a=np.vdot(A,A).real; b=np.vdot(B,B).real; D=c(q)*a*b
    RA=gA/D - f*c(q)*b*2*A/D**2
    RB=gB/D - f*c(q)*a*2*B/D**2
    return f/D,RA,RB
def pack(A,B,cplx):
    return np.concatenate([A.real.ravel(),B.real.ravel()]+([A.imag.ravel(),B.imag.ravel()] if cplx else []))
def unpack(x,n,cplx):
    m=n*n
    if cplx:
        return (x[:m]+1j*x[2*m:3*m]).reshape(n,n),(x[m:2*m]+1j*x[3*m:4*m]).reshape(n,n)
    return x[:m].reshape(n,n).astype(complex),x[m:2*m].reshape(n,n).astype(complex)
def obj(x,n,q,cplx):
    A,B=unpack(x,n,cplx)
    r,gA,gB=ratio_grad(A,B,q)
    m=n*n
    g=[gA.real.ravel(),gB.real.ravel()]+([gA.imag.ravel(),gB.imag.ravel()] if cplx else [])
    return -r,-np.concatenate(g)
def opt(A0,B0,q,cplx,maxiter=3000):
    n=A0.shape[0]
    res=minimize(obj,pack(A0,B0,cplx),args=(n,q,cplx),jac=True,method='L-BFGS-B',options=dict(maxiter=maxiter,ftol=1e-16,gtol=1e-12,maxcor=30))
    A,B=unpack(res.x,n,cplx)
    return -res.fun,A,B
def randinit(rng,n,cplx,kind):
    def g():
        M=rng.standard_normal((n,n))
        if cplx: M=M+1j*rng.standard_normal((n,n))
        return M.astype(complex)
    A,B=g(),g()
    if kind==1:  # strictly triangular
        A=np.triu(A,1); B=np.tril(B,-1) if rng.random()<.5 else np.triu(B,1)
    elif kind==2: # low rank
        r=rng.integers(1,max(2,n))
        A=g()[:,:r]@g()[:r,:]; B=g()[:,:r]@g()[:r,:]
    elif kind==3: # heavy-tailed scales
        A=A*np.exp(2*rng.standard_normal((n,n))); B=B*np.exp(2*rng.standard_normal((n,n)))
    elif kind==4: # sparse
        A=A*(rng.random((n,n))<.4); B=B*(rng.random((n,n))<.4)
        A=A+1e-3*g(); B=B+1e-3*g()
    return A,B
