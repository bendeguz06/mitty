"""(c) Settle search_seed3 'ag0.99999' minR=2.69e-4 claim. Exact/mpmath-400-digit evaluation.
Run: .venv/bin/python problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/c_settle.py
Normalisation r+=1 (variables a,b,q,G=g^2 in units of r+) and also g=1 (r+ = 1/g_old) via scaling.
Also evaluates the ORIGINAL statement formulas (A,V) directly in exact Fractions as separate path."""
import json, sys
from fractions import Fraction as Fr
from mpmath import mp, mpf, sqrt
mp.dps=400
sys.path.insert(0,'.')
d=json.load(open('problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/search_seed3.json'))['ag0.99999']
print("float point:",d)
def R12_exact(r,a,b,q,g):
    # direct statement formulas A,V (pi stripped), exact Fractions
    Xa=1-a*a*g*g; Xb=1-b*b*g*g; s=a*a+b*b; p=a*a*b*b
    A=2*((r*r+a*a)*(r*r+b*b)+a*b*q)/(Xa*Xb*r)
    V=((r*r+a*a)*(r*r+b*b)*(3*r*r+s*(1-2*g*g*r*r)+p*g*g*(g*g*r*r-2))/(6*Xa**2*Xb**2*r*r)
       -a*b*q*(-2*r*r+s*(g*g*r*r-1)+2*p*g*g)/(3*Xa**2*Xb**2*r*r)+q*q*(s-2*p*g*g)/(6*Xa**2*Xb**2*r*r))
    num=(r**4*(1+g*g*(2*r*r+s))-(a*b+q)**2)
    den=((r*r+a*a)*(r*r+b*b)+a*b*q)
    return (2*V)**3/(A/2)**4, V, A, num, den
ag=Fr(99999,100000); bg=Fr(99998,100000)
# choose r+=1 ; g=g_old rational; a=ag/g
for gs in [Fr(d['g']), Fr(10)**3, Fr(10)**20, Fr(10)**80, Fr(155,1)*Fr(10)**78]:
    g=gs; a=ag/g; b=bg/g
    h2=1+g*g*(2+a*a+b*b); h=sqrt(mpf(h2.numerator)/mpf(h2.denominator))
    # boundary q0=-(ab)-h  (T=0) ; admissible q in (q0, min(0,-ab+h)); sample fractions t of that interval
    ab=a*b
    q0=-(mpf(ab.numerator)/ab.denominator)-h; q1=min(mpf(0),-(mpf(ab.numerator)/ab.denominator)+h)
    print(f"\n g={float(g):.3e}  a={float(a):.3e} b={float(b):.3e}")
    for t in ['1e-30','1e-10','1e-3','0.1','0.5','0.9','0.999']:
        tt=mpf(t); qm=q0+(q1-q0)*tt
        # exact rational q from mp value (rounded rational inside the domain since tt>0 strictly)
        qf=Fr(int(qm*mpf(2)**1400), 2**1400) if abs(qm)<1e300 else Fr(int(qm))
        R12,V,A,num,den=R12_exact(Fr(1),a,b,qf,g)
        ok=(num>=0 and den>0 and V>0 and A>0 and a*b*qf<0)
        R=mpf(R12.numerator)/mpf(R12.denominator)
        print(f" t={t:>6}  admissible={ok}  R^12-1 = {mp.nstr(R-1,8)}  R={mp.nstr(R**(mpf(1)/12),12)}  T_num={float(num):.3e}")
