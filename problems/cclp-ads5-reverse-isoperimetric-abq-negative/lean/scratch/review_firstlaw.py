# Independent target-fidelity check (reviewer): derive V = dE/dP |_{S,Ja,Jb,Q} from the CCLP
# charges (hep-th/0506029 eqs (9)-(12), fetched 2026-12-10) by numerical Jacobian inversion with mpmath,
# and compare with the target's three-term V; also T = dE/dS vs CCLP kappa (8) (2rp^2 version) and the
# CGKP (3.37) printed version (rp^2).
import mpmath as mp, random
mp.mp.dps = 50
pi = mp.pi
def m_of(rp,a,b,q,g):
    return ((rp**2+a**2)*(rp**2+b**2)*(1+g**2*rp**2)+q**2+2*a*b*q)/(2*rp**2)
def charges(x):
    rp,a,b,q,g = x
    Xa, Xb = 1-a**2*g**2, 1-b**2*g**2
    m = m_of(rp,a,b,q,g)
    E = (m*pi*(2*Xa+2*Xb-Xa*Xb)+2*pi*q*a*b*g**2*(Xa+Xb))/(4*Xa**2*Xb**2)
    S = pi**2*((rp**2+a**2)*(rp**2+b**2)+a*b*q)/(2*Xa*Xb*rp)
    Ja = pi*(2*a*m+q*b*(1+a**2*g**2))/(4*Xa**2*Xb)
    Jb = pi*(2*b*m+q*a*(1+b**2*g**2))/(4*Xb**2*Xa)
    Q = mp.sqrt(3)*pi*q/(4*Xa*Xb)
    P = 3*g**2/(4*pi)
    return E,[S,Ja,Jb,Q,P]
def Vtarget(rp,a,b,q,g):
    Xa, Xb = 1-a**2*g**2, 1-b**2*g**2
    return (pi**2*(rp**2+a**2)*(rp**2+b**2)*(3*rp**2+(a**2+b**2)*(1-2*g**2*rp**2)+a**2*b**2*g**2*(g**2*rp**2-2))/(6*Xa**2*Xb**2*rp**2)
            - pi**2*a*b*q*(-2*rp**2+(a**2+b**2)*(g**2*rp**2-1)+2*a**2*b**2*g**2)/(3*Xa**2*Xb**2*rp**2)
            + pi**2*q**2*(a**2+b**2-2*a**2*b**2*g**2)/(6*Xa**2*Xb**2*rp**2))
def grads(x):
    J = mp.matrix(5,5); gE = mp.matrix(1,5)
    for j in range(5):
        f = lambda t: charges([x[k] if k!=j else t for k in range(5)])
        gE[0,j] = mp.diff(lambda t: f(t)[0], x[j])
        for i in range(5):
            J[i,j] = mp.diff(lambda t,i=i: f(t)[1][i], x[j])
    return gE*J**-1
random.seed(20261210)
worst=0; worstT=0
for trial in range(40):
    g = mp.mpf(random.uniform(0.1,3)); rp = mp.mpf(random.uniform(0.2,3))
    a = mp.mpf(random.uniform(-0.95,0.95))/g; b = mp.mpf(random.uniform(-0.95,0.95))/g
    q = mp.mpf(random.uniform(-3,3))*rp**2
    x=[rp,a,b,q,g]
    d = grads(x)
    V = d[0,4]; T = d[0,0]
    Vt = Vtarget(*x)
    N = (rp**2+a**2)*(rp**2+b**2)+a*b*q
    T8 = (rp**4*(1+g**2*(2*rp**2+a**2+b**2))-(a*b+q)**2)/(2*pi*rp*N)
    T37 = (rp**4*(1+g**2*(rp**2+a**2+b**2))-(a*b+q)**2)/(2*pi*rp*N)
    worst=max(worst, abs(V-Vt)/abs(Vt)); worstT=max(worstT, abs(T-T8)/abs(T8))
    if trial<5: print('V firstlaw',mp.nstr(V,20),'V target',mp.nstr(Vt,20),'T',mp.nstr(T,15),'T(8)',mp.nstr(T8,15),'T(3.37 printed)',mp.nstr(T37,15))
print('max rel |V_firstlaw - V_target| over 40 random pts:', mp.nstr(worst,5))
print('max rel |T_firstlaw - kappa(8)/2pi|:', mp.nstr(worstT,5))
