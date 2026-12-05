# V2: check identity I4 (m=1) at random rationals, and derivative formula d ln lam^2/dr = Z/((r-1)TPD)
from fractions import Fraction as F
import random
random.seed(5); ok=True
for _ in range(500):
    r=F(random.randint(1,10**6),10**5); Q=F(random.randint(0,10**6),10**6)
    P=r-Q; T=3*r-4*Q; D=r*r+3*r-2*Q; X=r*r-3*r+2*Q
    Z=2*T*P*D+3*(r-1)*P*D-(r-1)*T*D-2*(2*r+3)*(r-1)*T*P
    if Z!=X*(-6*r*r-6*r+15*r*Q+19*Q-8*Q*Q)+12*Q*(r*(2-Q)-Q): ok=False
    # log-derivative: lam2=(r-1)^2 T/(P D^2): 2/(r-1)+3/T-1/P-2(2r+3)/D
    if 2/(r-1)+F(3)/T-F(1)/P-2*(2*r+3)/D != Z/((r-1)*T*P*D): ok=False
print("I4 + log-derivative:",ok)
