from reflect import parse, expr
from poly import P, padd
V=['m','x','t']
Rs = ["t*x^4","6*m*t*x*(x-m)^2","6*m^3*t*x","x^2*(2*t-4*m^2)^2","m^2*t*x^2","m*x*(4*m*x-3*t)^2","3*m*x*t^2","4*m^4*t","8*m^2*t^2","4*t^3"]
L="t*((x+m)^2+m*(x+m)+2*t)^2-16*m^2*(x^2*(4*t-m*(x+m)))"
S={}
for i,r in enumerate(Rs):
    S=padd(S,P(r,V)); print(i+1,len(S),len(expr(parse(r),V)))
print(padd(P(L,V),S,-1))
print('Lx',len(expr(parse(L),V)), 'Rx', sum(len(expr(parse(r),V)) for r in Rs))
