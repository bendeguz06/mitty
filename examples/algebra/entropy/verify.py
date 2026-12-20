"""Exact checks for draft.tex. Run with Python 3 and SymPy.

Inputs are the horizon data in arXiv:2507.17812v1, not the plotted signs.
The Taylor inequality, domains and physical interpretation are in the draft.
"""
import sympy as sp


def same(left, right):
    difference = sp.factor(left - right)
    if difference != 0:
        raise AssertionError(difference)


def emd():
    mu, q, p = sp.symbols("mu q p", positive=True)
    # N = 4p. Hold q(mu+q) fixed and take logarithmic derivatives.
    def along(expr):
        return sp.diff(expr, mu) - q / (mu + 2*q) * sp.diff(expr, q)

    log_h = sp.log((mu + q) / mu)
    dt = along(-sp.log(mu) - 2*p*log_h)
    ds = along(2*sp.log(mu) + 2*p*log_h)
    D = 2*mu + 4*(1-p)*q
    same(along(q*(mu + q)), 0)
    same(ds, D / (mu*(mu + 2*q)))
    same(dt/ds + sp.Rational(1, 2), 2*p*q/D)  # (S/T)Y1

    # tau = (1-v)^p, B = (S/T)U tau. Keep the common power symbolic.
    v, b, tau = sp.symbols("v b tau", positive=True)
    d = 1-p
    B = sp.cancel(dt/ds) * tau
    Z_scaled = (b+2-4*p)*tau + 2*b + 4*d  # Z3 / (1+b)^p
    same((1-B).subs(mu, b*q), Z_scaled/(2*b + 4*d))
    L = 1 + (1-2*p)*v
    refined = (1-B-3*tau/2).subs(mu, q*(1-v)/v)
    same(L*refined, L - (1+d*v)*tau)
    # The tangent line alone proves the static refinement. The quadratic
    # estimate improves the gap to the exact leading coefficient.
    same(L - (1+d*v)*(1-p*v), p*d*v**2)
    quadratic = 1 - p*v - p*d*v**2/2
    same(L - (1+d*v)*quadratic, p*d*v**2*(3+d*v)/2)
    f = (1-v)**p
    same(sp.diff(f, v, 3)/f, -p*d*(2-p)/(1-v)**3)
    same(sp.series(L - (1+d*v)*f, v, 0, 3).removeO(), 3*p*d*v**2/2)
    same(refined.subs({p: 1, tau: 1-v}), 0)
    same(Z_scaled.subs({p: 1, tau: b/(1+b)}), 3*b**2/(1+b))
    # For d = c b, tau/b -> 1. Factor out b before taking the limit.
    c, ratio = sp.symbols("c ratio", positive=True)
    joint = (Z_scaled/(2*b + 4*d)).subs({p: 1-c*b, tau: b*ratio})
    same(sp.cancel(joint).subs({b: 0, ratio: 1}), 2*c/(1+2*c))

    # Mass check on 0 < v < 1. Scale lengths by 4|Q|/sqrt(N) at Q != 0.
    area = (1-v)**(2-2*p)/v  # entropy divided by pi in these units
    mass = (1+(2*p-1)*v)/(2*sp.sqrt(v))
    temperature = sp.sqrt(v)*(1-v)**(2*p-1)  # 4 pi T

    def d_area(expr):
        return sp.factor(sp.diff(expr, v)/sp.diff(area, v))

    same(sp.simplify(4*d_area(mass)/temperature), 1)
    same(sp.simplify(area*d_area(d_area(mass))/d_area(mass)) + sp.Rational(3, 2),
         (1+d*v)/L)
    print("EMD: fixed charge, both signs, Taylor bound and sharp leading term pass")


def kerr():
    r, a, k = sp.symbols("r a k", real=True)  # k = g^2
    R, Xi = r**2+a**2, 1+k*a**2
    m = R*(1-k*r**2)/(2*r)
    J = m*a/Xi**2
    S = R/Xi  # S_physical / pi
    T = (r**2-a**2-(3*r**2+a**2)*k*r**2)/(r*R)  # 4 pi T_physical

    def jac(f, j):
        return sp.factor(sp.diff(f, r)*sp.diff(j, a) - sp.diff(f, a)*sp.diff(j, r))

    def scaled_u(j):
        return 2*jac(T, j)/jac(S, j)  # 8 pi^2 U

    same(jac(S, J), R**2*(1-k*r**2)/(r**2*Xi**4))
    z, h = sp.symbols("z h", nonnegative=True)
    V, X = 1+z, 1+z*h
    F = (z**3*h*(h-1) + z**2*(6*h**2-13*h+3)
         + z*(9*h**2-23*h+6) - 3*h-1)
    # Independent comparison with flat Kerr (Lu and Lü, Eqs. 43–46, 58–59).
    # All four terms inside the parentheses are nonnegative for 0 <= h <= 1/3.
    flat = F.subs(h, 0)
    same(flat - F, h*(3 + (23-9*h)*z + (13-6*h)*z**2 + (1-h)*z**3))
    # t = sqrt((1+z)/2) <= 1. The bound's denominator only grows with h.
    t = sp.symbols("t", nonnegative=True)
    same(8*t**3 - flat.subs(z, 2*t**2-1), 4*(1-t)*(3*t**3+t**2+t+1))
    # Mariani and Toldo, arXiv:2505.02674, (2.19), (3.6)–(3.7).
    # On the cold branch U = M_gap / 2 and u = 2h/(1+3h).
    cold = (1-6*h-3*h**2)/((1+h)*sp.sqrt(1+3*h))
    same(cold.subs(h, 0), 1)
    same(sp.diff(cold, h).subs(h, 0) / sp.diff(2*h/(1+3*h), h).subs(h, 0),
         -sp.Rational(17, 4))
    physical = {z: a**2/r**2, h: k*r**2}
    canonical = scaled_u(J)
    alternate = scaled_u(J/Xi**2)
    same(canonical, (X*F/(r**3*V**3)).subs(physical))
    point = {r: 1, a: sp.Rational(1, 2), k: sp.Rational(1, 9)}
    same(canonical.subs(point), -sp.Rational(16502, 91125))
    same(alternate.subs(point), -sp.Rational(13838, 83025))
    # Signs can differ on a positive-temperature event horizon (set r = 1).
    flip = {r: 1, a: sp.sqrt(sp.Rational(5, 13)), k: sp.Rational(2, 15)}
    same(T.subs(flip), sp.Rational(16, 135))
    same(canonical.subs(flip), -sp.Rational(533, 98415))
    same(alternate.subs(flip), sp.Rational(41, 5589))

    # First and second derivatives of M at fixed J,g using M^2=f(S/pi,J^2).
    area, j2 = sp.symbols("area j2")
    mass = m/Xi**2
    f = area*(1-k*area)**2/4 + j2*(1-k*area)/area
    state = {area: S, j2: J**2}
    same(f.subs(state), mass**2)
    f1 = sp.diff(f, area).subs(state)
    f2 = sp.diff(f, area, 2).subs(state)
    same(2*f1/mass, T)
    same(4*f2/mass-2*f1**2/mass**3, canonical)
    print("Kerr: Eq. (59), mass derivatives and standard angular momentum pass")

    # Eq. (93) after extracting r^5 and (3+t)^(-7/2), s=x^2, t=y^2.
    s, t = sp.symbols("s t")
    change = {z: 3*s*(1-t)/(3+t), h: t/3}
    A, C = 3*s*(1-t)+t+3, 2*(s*t*(1-t)+t+3)
    P = (3*s**3*t*(t-3)*(t-1)**3 - 3*s**2*(t-1)**2*(2*t**3-7*t**2-30*t+27)
         + s*(t+3)**2*(3*t**3-26*t**2+41*t-18) + (t+1)*(t+3)**3)
    same((3+t)*V.subs(change), A)
    same((3+t)*2*X.subs(change), C)
    same(-(3+t)**3*F.subs(change), P)
    same((1-z-(3+z)*h).subs(change), (1-t)*(1-s))
    print("Appendix C: both radicands, polynomial, sign and temperature domain pass")

    # Intrinsic variables. Compare both independent fixed-J derivatives.
    u, w = sp.symbols("u w", nonnegative=True)
    inverse = {h: u/(1+w), z: w/(1-u)}
    same((h*V/X).subs(inverse), u)
    same((2*J/S)**2, ((1-u)*w).subs({w: z*(1-u)}).subs(u, h*V/X).subs(physical))
    same((V/X).subs(inverse), 1+w)
    same(((1-z-(3+z)*h)/X).subs(inverse), 1-3*u-w)
    v = sp.sqrt((1+w)/2)
    tau = (1-3*u-w)/(2*v)
    deriv = u*sp.diff(tau, u) + w*(-2+u/(1-u))*sp.diff(tau, w)
    B = deriv - tau/2
    same(8*v**3*B, (F/X**2).subs(inverse))
    same(8*v**3*(B+3*tau/2), 2+6*w-u*(12+21*w+w**2/(1-u)))

    # Substitute w = 2v^2-1 to work with rational functions only.
    x = sp.Symbol("x", positive=True)
    residual = 1-B-3*tau/2-3*tau**2/8-17*u/4
    P3 = -8*x**3+69*x**2-7*x-16
    cert = ((1-x)**3*(3*x**2+9*x+4) + u*(1-x)*P3/2
            + 9*u*x*(1-w-3*u)/4 + u**2*w**2/(1-u))
    same((8*x**3*residual-cert).subs(w, 2*x**2-1), 0)
    same(P3 - (61*x**2-23), (1-x)*(8*x**2+7))

    # The literal continuation of the line after (56) holds K=ma/Xi^4 fixed.
    K = J/Xi**2
    L = 1-z-(3+z)*h
    rho = 4*h*z**2*(1-h)/(X*(V-4*h*z))
    same(jac(S, K), (r**2*V*(1-h)*(V-4*h*z)/X**6).subs(physical))
    same(4*jac(mass, K)/jac(S, K), (1-rho.subs(physical))*T)
    delta = rho*(z+3)*L*X**2/V**3  # 8 pi^2 r^3 (U_K - U)
    same(r**3*(alternate-canonical), delta.subs(physical))
    factor = 4*z**2*(1-h)*(z+3)/(V*(V-4*h*z))
    # 8 x^3 (B_K - B) = (V^3/X^3) delta.
    same(V**3*delta/X**3, (h*V/X)*(L/X)*factor)
    same(V*(V-4*h*z)-z*(1-h)*(z+3), L+3*h*(1-z**2))
    same(V-2*z*X, L+h*V*(3-2*z))
    same(P3+18*x-32*x**2, 29*x**2+18*x-23+(1-x)*(8*x**2+7))
    print("Kerr: alternative derivative, first-law discrepancy and gap comparison pass")
    # Positive-temperature paths in the open de Sitter domain.
    e = sp.Symbol("e", positive=True)
    for curve, divisor in [({w: 1-e, u: e**3}, tau**2),
                           ({w: 1-4*e, u: e}, u)]:
        same(sp.limit((residual/divisor).subs(curve), e, 0, dir="+"), 0)
    same(sp.limit(((1-B)/u).subs(w, 1-3*u), u, 0, dir="+"), sp.Rational(17, 4))
    # Along s = 1, (pi^2 r / g^2) Y2 = F X/(8 V^3 h) - (X/V)^(3/2)/(2 sqrt(2) h).
    scaled_gap = X*F/(8*V**3*h) - (X/V)**sp.Rational(3, 2)/(2*sp.sqrt(2)*h)
    edge = scaled_gap.subs(z, (1-3*h)/(1+h))
    same(sp.limit(edge, h, 0, dir="+"), -sp.Rational(17, 16))
    print("Kerr: intrinsic derivative, positive decomposition and sharp paths pass")


if __name__ == "__main__":
    emd()
    kerr()
