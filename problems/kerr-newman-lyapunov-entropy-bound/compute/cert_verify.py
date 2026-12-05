# Exact (Fraction) verification of the certificate.  Run: .venv/bin/python cert_verify.py
from cert3 import *
import random
random.seed(1)
F0p=lambda x: 4*x*(x-3)**2*(x*x+12*x-9)
H1p=lambda x: 94+137*(x-2)+60*(x-2)**2+73*(x-2)**3+60*(x-2)**4+4*(x-2)**5
H2p=lambda x: 10+225*(x-2)+152*(x-2)**2+73*(x-2)**3+60*(x-2)**4+4*(x-2)**5
F2p=lambda x: -92*x*x+280*x-108
Bp=lambda x: 92*x*x-280*x+124
for _ in range(2000):
    x=Fr(random.randint(-5000,20000),1000); p=Fr(random.randint(-500,1500),1000)
    f=ev(F,x,p)
    assert F0p(x)==ev(F,x,Fr(0)) and H1p(x)==ev(F,x,Fr(1)) and H2p(x)==ev(F,x,Fr(1))-F2p(x)
    # identity 1:
    assert f==(1-p)*F0p(x)+p*H1p(x)+p*(1-p)*(Bp(x)+16*p)
    # identity 2:
    assert f==(1-p)*F0p(x)+p*H2p(x)+F2p(x)*p*p+16*p*(1-p)*(1+p)
print("identities OK (2000 random rational points, exact)")
# positivity of the pieces on the claimed intervals (exact, grid) 
for k in range(0,2001):
    x=2+Fr(k,100)
    assert F0p(x)>=0 and H1p(x)>0 and H2p(x)>0
    if x>=Fr(51,20): assert Bp(x)>0
    if x<=Fr(51,20): assert F2p(x)>0
assert Bp(Fr(51,20))>0 and F2p(Fr(51,20))>0
print("piece positivity OK; B=92(t)^2+(184*51/20-280)t+B(51/20), F2 on [2,51/20] concave>0 at ends")
# random exact check of F>=0 on x>=2, 0<=p<=1
for _ in range(200000):
    x=2+Fr(random.randint(0,40000),1000); p=Fr(random.randint(0,1000),1000)
    assert ev(F,x,p)>=0
print("F>=0 on random 200000 exact points x in[2,42], p in[0,1]")
