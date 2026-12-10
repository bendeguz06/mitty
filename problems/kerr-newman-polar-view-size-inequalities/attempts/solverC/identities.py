# Exact sympy checks of every algebraic identity used in solverC.md (general m, A=a^2, Q=q^2).
import sympy as sp
m, r, A, Q, s = sp.symbols('m r A Q s', real=True)
p = r**3 - 3*m*r**2 + (A + 2*Q)*r + A*m
Asub = r*(3*m*r - r**2 - 2*Q)/(r + m)          # (E1) A from p(r)=0
chk = {}
chk['E1: p = (r+m)*A - r(3mr-r^2-2Q) up to sign'] = sp.expand(p - ((r+m)*A - r*(3*m*r - r**2 - 2*Q)))
chk['E2: R_ph^2'] = sp.simplify(r**2 + Asub - 2*r*(2*m*r - Q)/(r + m))
chk['E3: R_sh^2 numerator'] = sp.simplify(6*m*r**2 - 4*Q*r - 2*Asub*m - 4*r**2*(2*m*r - Q)/(r + m))
chk['E3b: (r+m)(6mr^2-4Qr-2Am) = 4r^2(2mr-Q) - 2m p'] = sp.expand((r+m)*(6*m*r**2-4*Q*r-2*A*m) - (4*r**2*(2*m*r-Q) - 2*m*p))
chk['E4: s^2 = m^2-A-Q'] = sp.simplify(m**2 - Asub - Q - (r - m)*(r**2 - 2*m*r - m**2 + Q)/(r + m))
chk['E5: (m+s)^2+A = 2m(m+s)-Q when s^2=m^2-A-Q'] = sp.expand(((m+s)**2 + A - (2*m*(m+s) - Q)).subs(A, m**2 - Q - s**2))
N = 16*m*r**2 - 18*m**2*r - 18*m**3 + Q*(r + 9*m)
chk['E6: 4R_ph^2-9(2m^2-Q) = N/(r+m)'] = sp.simplify(8*r*(2*m*r - Q)/(r + m) - 9*(2*m**2 - Q) - N/(r + m))
D = N**2 - 324*m**2*(r + m)*(r - m)*(r**2 - 2*m*r - m**2 + Q)
Dclaim = 4*m**2*r**2*(3*m - r)*(17*r + 33*m) + 8*m*r*Q*(4*r**2 - 9*m*r - 45*m**2) + Q**2*(r + 9*m)**2
chk['E7: D expansion'] = sp.expand(D - Dclaim)
chk['E8: endpoint'] = sp.expand(4*m**2*r**2*(3*m-r)*(17*r+33*m) + 8*m*r*(r*(3*m-r)/2)*(4*r**2-9*m*r-45*m**2)
                                - 16*m*r**2*(3*m - r)*(r + 3*m)*(r - m))
chk['E9: X factor'] = sp.expand(8*r**3 - 27*m*r**2 + 27*m**3 - (r - 3*m)*(8*r**2 - 3*m*r - 9*m**2))
chk['E10: X equiv'] = sp.expand(27*m**2*(r**2 - m**2) - 4*r**2*(2*m*r - Q) + (8*m*r**3 - 27*m**2*r**2 + 27*m**4 - 4*Q*r**2))
chk['E11: p(2m)'] = sp.expand(p.subs(r, 2*m) - m*(3*A + 4*Q - 4*m**2))
chk['E12: p(3m)'] = sp.expand(p.subs(r, 3*m) - m*(4*A + 6*Q))
chk['E13: p(x) for x>3m form'] = sp.expand(p - (r**2*(r - 3*m) + (A + 2*Q)*r + A*m))
chk['E14: Y ratio'] = sp.simplify(4*r**2*(2*m*r-Q)/((r+m)*(r-m)) - 3*2*r*(2*m*r-Q)/(r+m) - 2*r*(2*m*r-Q)*(3*m-r)/((r+m)*(r-m)))
for k, v in chk.items():
    print(('OK ' if v == 0 else 'FAIL ') + k, '' if v == 0 else v)
assert all(v == 0 for v in chk.values())
print("all identities exact")
