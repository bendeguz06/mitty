"""(c) part 2: exact rational value of the float point from search_seed3 (r+=1), statement formulas."""
import json
from fractions import Fraction as Fr
from mpmath import mp, mpf
mp.dps=100
d=json.load(open('problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/search_seed3.json'))['ag0.99999']
def R12_exact(r,a,b,q,g):
    Xa=1-a*a*g*g; Xb=1-b*b*g*g; s=a*a+b*b; p=a*a*b*b
    A=2*((r*r+a*a)*(r*r+b*b)+a*b*q)/(Xa*Xb*r)
    V=((r*r+a*a)*(r*r+b*b)*(3*r*r+s*(1-2*g*g*r*r)+p*g*g*(g*g*r*r-2))/(6*Xa**2*Xb**2*r*r)
       -a*b*q*(-2*r*r+s*(g*g*r*r-1)+2*p*g*g)/(3*Xa**2*Xb**2*r*r)+q*q*(s-2*p*g*g)/(6*Xa**2*Xb**2*r*r))
    return (2*V)**3/(A/2)**4, V, A, (r**4*(1+g*g*(2*r*r+s))-(a*b+q)**2)
a,b,q,g=(Fr(d[k]) for k in 'abqg')
R12,V,A,T=R12_exact(Fr(1),a,b,q,g)
print("exact: T_num>=0:",T>=0,"abq<0:",a*b*q<0,"V>0:",V>0,"A>0:",A>0)
print("R =",mp.nstr((mpf(R12.numerator)/R12.denominator)**(mpf(1)/12),15),"(float search claimed",d['R'],")")
