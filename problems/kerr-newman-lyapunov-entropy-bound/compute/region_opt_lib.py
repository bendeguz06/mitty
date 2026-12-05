from decimal import Decimal as D, getcontext
import random
getcontext().prec=40
def lam2(x,p): return (x-1)**2*(3*x-4*p)/((x-p)*(x*x+3*x-2*p)**2)
def avals(x,p):
    c=x*x-3*x+2*p
    a2=c*c/(4*(x-p)); return c,a2
def point(x,p):
    c,a2=avals(x,p)
    if c<0 or a2+p>1 or x<=p: return None
    rp=1+(1-p-a2).sqrt()
    return rp,a2
def vals(x,p):
    pt=point(x,p)
    if pt is None: return None
    rp,a2=pt
    l=lam2(x,p); T=rp*rp+a2
    return 4*l*T, 27*l*T/4, rp, a2, 4*l*(2*x-p)  # last: sufficient (r+<=x)
