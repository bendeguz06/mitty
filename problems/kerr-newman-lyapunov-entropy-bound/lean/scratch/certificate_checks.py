import random
from fractions import Fraction as Fr
for _ in range(200):
  m,x,t=[Fr(random.randint(-50,50),random.randint(1,9)) for _ in range(3)]
  r=m+x
  lhs=t*(r*r+m*r+2*t)**2-16*m*m*(r-m)**2*(4*t-m*r)
  cert=t*x**4+6*m*t*x*(x-m)**2+6*m**3*t*x+x*x*(2*t-4*m*m)**2+m*m*t*x*x+m*x*(4*m*x-3*t)**2+3*m*x*t*t+4*m**4*t+8*m*m*t*t+4*t**3
  assert lhs==cert
print("identity ok")
def lam2(r,t): return (r-1)**2*(4*t-r)/(t*(r*r+r+2*t)**2)
import math
best=0
for i in range(4000):
  r=1+math.exp(random.uniform(-8,6)); t=math.exp(random.uniform(-10,8))
  best=max(best,16*lam2(r,t))
print("random sup 16 lam2",best)
from fractions import Fraction as Fr
for _ in range(200):
  x,p=[Fr(random.randint(-50,50),random.randint(1,9)) for _ in range(2)]
  t=x-2
  F=4*(x-p)*(x*x+3*x-2*p)**2-27*(x-1)**2*(3*x-4*p)*(4-p)
  F0=4*x*(x-3)**2*(x*x+12*x-9)
  H1=94+137*t+60*t**2+73*t**3+60*t**4+4*t**5
  H2=10+225*t+152*t**2+73*t**3+60*t**4+4*t**5
  assert F==(1-p)*F0+p*H1+p*(1-p)*(92*x*x-280*x+124+16*p)
  assert F==(1-p)*F0+p*H2+(-92*x*x+280*x-108)*p*p+16*p*(1-p)*(1+p)
print("computer identities ok")
