import random
def R12(a,b,q,G):
    Xa=1-G*a*a; Xb=1-G*b*b; al=1+a*a; be=1+b*b; s=a*a+b*b; P=a*a*b*b
    N=al*be+a*b*q
    W=al*be*(3+s*(1-2*G)+P*G*(G-2))-2*a*b*q*(-2+s*(G-1)+2*P*G)+q*q*(s-2*P*G)
    return W,N,Xa,Xb
mn=None; cnt=0
for _ in range(300000):
    G=random.uniform(0.01,5)
    a=random.choice([-1,1])*random.uniform(1/G**0.5*1.0001,1/G**0.5*5)
    b=random.choice([-1,1])*random.uniform(1/G**0.5*1.0001,1/G**0.5*5)
    q=random.uniform(-50,50)
    W,N,Xa,Xb=R12(a,b,q,G)
    if N<=0 or W<=0: continue
    cnt+=1
    v=W**3/(27*N**4*Xa**2*Xb**2)
    if mn is None or v<mn[0]: mn=(v,a,b,q,G)
print(cnt,mn)
