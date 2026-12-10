import sympy as sp, random, math
y,a,b,q,G=sp.symbols('y a b q G')
u,v=a**2,b**2; s=u+v
K0=(y+u)*(y+v)*(3*y+s*(1-2*G*y)+u*v*G*(G*y-2))
W1=-2*y+s*(G*y-1)+2*u*v*G
K2=s-2*u*v*G
for c in [3,2,1,0.5]:
    D=sp.expand((K0-c*y**3)*K2-u*v*W1**2)
    f=sp.lambdify((a,b,G),D.subs(y,1)/(K2*(a**2+b**2+1)**3).subs(y,1))
    k0=sp.lambdify((a,b,G),(K0-c*y**3).subs(y,1))
    worst=1e9;
    random.seed(1)
    for i in range(200000):
        g=10**random.uniform(-4,4); al=random.uniform(-1,1); be=random.uniform(-1,1)
        if random.random()<0.3: al=math.copysign(1-10**random.uniform(-8,0),al)
        if random.random()<0.3: be=math.copysign(1-10**random.uniform(-8,0),be)
        if random.random()<0.2: be=al*10**random.uniform(-6,0)
        A=al/math.sqrt(g);B=be/math.sqrt(g)
        r=min(f(A,B,g), k0(A,B,g))
        if r<worst: worst=r;arg=(al,be,g)
    print(c,worst,arg)
