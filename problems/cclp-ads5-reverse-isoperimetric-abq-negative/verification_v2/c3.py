from sympy import *
exec(open('c2.py').read().split('P=3')[0])
P=3*g**2/(4*pi)
Vk=r*(4*S)/4*(1+(1+g**2*r**2)/(3*r**2)*(a**2/Xa+b**2/Xb))
print('V vs Vkads at q=0', simplify((V-Vk).subs(q,0)))
# Solve for V from first law in g-direction and check others
Vsol={}
for x in [r,a,b,q,g]:
  expr=diff(E,x)-T*diff(S,x)-Oa*diff(Ja,x)-Ob*diff(Jb,x)-Phi*diff(Q,x)
  print(x, factor(simplify(expr.subs(q,0)))) 
