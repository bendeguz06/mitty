import sympy as sp
rp,a,b,q,g,p,G=sp.symbols('rp a b q g p G',real=True)
def Fpoly(rp,a,b,q,g):
    W=((rp**2+a**2)*(rp**2+b**2)*(3*rp**2+(a**2+b**2)*(1-2*g**2*rp**2)+a**2*b**2*g**2*(g**2*rp**2-2))
       -2*a*b*q*(-2*rp**2+(a**2+b**2)*(g**2*rp**2-1)+2*a**2*b**2*g**2)+q**2*(a**2+b**2-2*a**2*b**2*g**2))
    N=(rp**2+a**2)*(rp**2+b**2)+a*b*q
    return W, N, W**3-27*rp**2*N**4*(1-a**2*g**2)**2*(1-b**2*g**2)**2
def Tnum(rp,a,b,q,g): return rp**4*(1+g**2*(2*rp**2+a**2+b**2))-(a*b+q)**2
