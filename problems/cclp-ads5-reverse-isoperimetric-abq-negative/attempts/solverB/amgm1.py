from base import *
W,N,F=Fpoly(1,a,b,q,sp.sqrt(G))
x,y=a**2,b**2
N0=(1+x)*(1+y); X=(1-G*x)*(1-G*y)
S=N0*X+N**2*((1-G*y)/(1+y)+(1-G*x)/(1+x))
R=sp.factor(sp.together(W-S))
print(R)
