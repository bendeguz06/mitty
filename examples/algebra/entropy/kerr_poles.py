"""Exact checks for kerr_poles.tex. Run locally with Python 3 and SymPy.

Use the squared conserved quantity only off the axis. The note treats the
axis, flat limit, and implications for fixed-charge paths separately.
"""

import sympy as sp


def same(left, right):
    difference = sp.factor(left - right, extension=sp.sqrt(3))
    if difference != 0:
        raise AssertionError(difference)


def require(condition):
    if not condition:
        raise AssertionError(condition)


h, z = sp.symbols("h z", positive=True)
V, X = 1 + z, 1 + h*z
L = 1 - z - (3 + z)*h
c = 2*sp.sqrt(3)/3 - 1
C = 3*z**2 + 6*z - 1
F = z*(z+3)**2*h**2 - (z**3 + 13*z**2 + 23*z + 3)*h + C
H = z*(5*z**2 + 38*z + 21)*h**2 - (5*z**3 + 29*z**2 + 19*z + 3)*h + C


def jac(f, q):
    return sp.diff(f, h)*sp.diff(q, z) - sp.diff(f, z)*sp.diff(q, h)


def trajectories():
    # u = g^2 S/pi, theta = 4 pi T/g. Differentiation at fixed g > 0.
    u, theta = h*V/X, L/(sp.sqrt(h)*V)
    edge = (1-3*h)/(1+h)
    edge_prime = 8*h*(1-6*h-3*h**2)/(1+3*h)**5
    same(sp.Rational(1, 12) - h*(1-3*h), 3*(h-sp.Rational(1, 6))**2)
    same(1-6*h-3*h**2, -3*(h-c)*(h+2+c))
    same((1-6*h-h*z).subs(z, edge), (1-6*h-3*h**2)/(1+h))
    same(edge.subs(h, c), 3*c)
    same(6*h**2-3*h+1, 6*(h-sp.Rational(1, 4))**2 + sp.Rational(5, 8))
    for d, poly in [(2, F), (4, H)]:
        q = h**2*z*V**2*(1-h)**2/X**(2*d)  # (2 g^2 I)^2
        D = V - (2*d-4)*h*z
        same(h*(1-h)*X*sp.diff(q, h)/(2*q), 1-2*h-(d-1)*h*z+(d-2)*h**2*z)
        same(z*V*X*sp.diff(q, z)/q, 1+3*z-(2*d-1)*h*z-(2*d-3)*h*z**2)
        same(jac(u, q), h**2*(1-h)**2*V**2*D/X**(2*d+2))
        scaled = 2*h**sp.Rational(3, 2)*jac(theta, q)/jac(u, q)
        same(scaled, X*poly/(V**2*D))  # 8 pi^2 r^3 U_I
        same(2*h**sp.Rational(3, 2)*theta/(u*scaled), 2*L*D/poly)  # C_I/S
        multiplier = 1 if d == 2 else (6*h**2-3*h+1)/((1-h)*X.subs(z, edge)**4)
        same(sp.diff(q.subs(z, edge), h), edge_prime*multiplier)
    print("Fixed J and K: both Jacobians, capacity ratios and charge ranges pass")


def sign_regions():
    require(sp.Rational(3, 20) < c and c < sp.Rational(1, 6))
    same(C, 3*(z-c)*(z+2+c))
    same(z**2+6*z-3, (z-3*c)*(z+6+3*c))
    same(V*H - (V-4*h*z)*F, 4*h*z**2*(1-h)*(z+3)*L)
    boundary = (1-z)/(3+z)
    common = 2*V*(z**2+6*z-3)/(3+z)
    same(F.subs(h, boundary), common*V)
    same(H.subs(h, boundary), common*(5*z**2+3)/(3+z))
    for poly, dz in [(F, V*(29-5*z)/12), (H, (123-56*z-75*z**2)/36)]:
        # P_h and P_hz are increasing in h and negative even at h=1/3.
        for p in (poly, sp.diff(poly, z)):
            dh = sp.diff(p, h)
            require(all(a > 0 for a in sp.Poly(-dh.subs(h, sp.Rational(1, 3)), z).all_coeffs()))
            require(all(a >= 0 for a in sp.Poly(sp.diff(dh, h), z).all_coeffs()))
        same(sp.diff(poly, z).subs(h, sp.Rational(1, 6)), dz)
        require(dz.subs(z, sp.Rational(1, 2)) > 0)
        same(poly.subs({z: 3*c, h: c}), 0)
    example = {h: sp.Rational(2, 15), z: sp.Rational(5, 13)}
    same((L/V).subs(example), sp.Rational(16, 135))
    same(F.subs(example), -sp.Rational(8, 585))
    same(H.subs(example), sp.Rational(8, 507))
    print("Signs: edge factors, derivative bounds, strict ordering and witness pass")


def maximum_width():
    # Equal slopes of the two roots imply a common zero of F, H and cross.
    # The resultant may add spurious roots. An interior maximum exists, so
    # the single possible root in the entire interval must be that maximum.
    j, k, t = sp.symbols("j k t")
    f, g = F.subs(h, j), H.subs(h, k)
    cross = sp.diff(f, z)*sp.diff(g, k) - sp.diff(g, z)*sp.diff(f, j)
    resultant = sp.resultant(g, sp.resultant(f, cross, j), k)
    W = sp.Poly(sp.cancel(resultant/(128*z**3*V**4*(z+3)**2)), z, domain=sp.ZZ)
    require(W.degree() == 31)
    # Map 3/20 < z < 1/2 to t > 0. Check every coefficient in ascending order.
    transformed = sum(a*(3+10*t)**i*(20+20*t)**(31-i) for (i,), a in W.terms())
    signs = [sp.sign(a) for a in reversed(sp.Poly(transformed, t).all_coeffs())]
    require(signs == [-1]*17 + [1]*15)
    lo, hi = sp.Rational("0.31339484304"), sp.Rational("0.31339484305")
    require(c < lo < hi < 3*c and W.eval(lo) < 0 < W.eval(hi))

    # Both roots increase in z. Enclose them over the whole isolating interval
    # using only polynomial signs at rational corners, without radical rounding.
    j_lo, j_hi = sp.Rational("0.10535259915"), sp.Rational("0.10535259916")
    k_lo, k_hi = sp.Rational("0.10859742672"), sp.Rational("0.10859742674")
    for poly, lower, upper in [(F, j_lo, j_hi), (H, k_lo, k_hi)]:
        require(0 < lower < upper < c)
        require(poly.subs({z: lo, h: lower}) > 0 > poly.subs({z: hi, h: upper}))
    same(k_lo-j_hi, sp.Rational("0.00324482756"))
    same(k_hi-j_lo, sp.Rational("0.00324482759"))
    print("Width: unique maximum for 0.31339484304 < z < 0.31339484305")
    print("        0.00324482756 < max(h_K - h_J) < 0.00324482759")


if __name__ == "__main__":
    trajectories()
    sign_regions()
    maximum_width()
