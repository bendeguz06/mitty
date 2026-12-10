import sympy as sp
a,b,Q,G,r=sp.symbols('a b Q G r',positive=True)
p=a*b; s=a**2+b**2
# rp=1, q=-Q, a,b>0, Q>0
N=(1+a**2)*(1+b**2)-p*Q
W=(1+a**2)*(1+b**2)*(3+s*(1-2*G)+p**2*G*(G-2))+2*p*Q*(-2+s*(G-1)+2*p**2*G)+Q**2*(s-2*p**2*G)
Xa=1-a**2*G; Xb=1-b**2*G
F=W**3-27*N**4*Xa**2*Xb**2
Hn=1+G*(2+s)-(p-Q)**2   # horizon numerator >=0
