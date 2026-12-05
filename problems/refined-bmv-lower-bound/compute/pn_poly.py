"""Exact construction of Haegele's polynomial P_n (arXiv:2611.00129, Sec. 4) in the
variables X, Y with x = X^k, y = Y^k (k = 1 if 3 | n else 3), written independently
of the ancillary bmv_certificate.py.

All polynomials are dicts {(i, j): int} meaning sum c X^i Y^j.  We work with
N*Delta (N = binom(n+2,2)) so everything is an integer polynomial; since P_n is
homogeneous of degree 6 in the Delta values, the integer polynomial returned is
N^6 * P_n(X^k, Y^k).
"""
from math import comb


def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v}


def pmul(p, q):
    r = {}
    for (i, j), v in p.items():
        for (a, b), w in q.items():
            key = (i + a, j + b)
            r[key] = r.get(key, 0) + v * w
    return {k: v for k, v in r.items() if v}


def kfor(n):
    return 1 if n % 3 == 0 else 3


def NDelta(n, args):
    """N*Delta(u1,u2,u3) where each u is a monomial X^a Y^b in the *original* x,y
    variables given as exponent pair in (x,y); returns integer poly in (X,Y)."""
    k = kfor(n)
    N = comb(n + 2, 2)
    out = {}
    for c1 in range(n + 1):
        for c2 in range(n + 1 - c1):
            c3 = n - c1 - c2
            cs = (c1, c2, c3)
            ex = k * sum(c * u[0] for c, u in zip(cs, args))
            ey = k * sum(c * u[1] for c, u in zip(cs, args))
            out[(ex, ey)] = out.get((ex, ey), 0) + 1
    # (u1 u2 u3)^(n/3) in X,Y: exponent k*n*sum/3 (integer by choice of k)
    sx = sum(u[0] for u in args)
    sy = sum(u[1] for u in args)
    assert (k * n * sx) % 3 == 0 and (k * n * sy) % 3 == 0
    key = (k * n * sx // 3, k * n * sy // 3)
    out[key] = out.get(key, 0) - N
    return {kk: v for kk, v in out.items() if v}


def build(n):
    x, y, one = (1, 0), (0, 1), (0, 0)
    dx = NDelta(n, (x, x, one))
    dy = NDelta(n, (y, y, one))
    d0 = NDelta(n, (x, y, one))
    Q = padd(pmul(NDelta(n, (y, y, x)), NDelta(n, (one, one, x))),
             pmul(NDelta(n, (x, x, y)), NDelta(n, (one, one, y))))
    D = padd(pmul(d0, d0), pmul(dx, dy), -1)
    s = padd(dx, dy)
    Tp = padd(pmul(d0, s), pmul({(0, 0): 2}, pmul(dx, dy)))
    P = padd(pmul(Q, pmul(Tp, Tp)), pmul(pmul(D, D), pmul(s, s)), -1)
    return dict(P=P, Q=Q, D=D, Tp=Tp, s=s, dx=dx, dy=dy, d0=d0)


def peval(p, X, Y):
    return sum(c * X ** i * Y ** j for (i, j), c in p.items())


def divide_linear_factor(p, kind):
    """Exact division of p by (Y - X) (kind='YX') or (1 - Y) (kind='1Y').
    Returns (quotient, remainder_is_zero)."""
    from fractions import Fraction
    if kind == '1Y':
        # p = (1-Y) q  <=> for each power of X separately, a univariate division in Y
        q = {}
        byi = {}
        for (i, j), c in p.items():
            byi.setdefault(i, {})[j] = c
        for i, col in byi.items():
            deg = max(col)
            # p_i(Y) = (1-Y) q_i(Y); q_i coefficients: q_j = sum_{l<=j} p_l
            run = 0
            for j in range(deg):
                run += col.get(j, 0)
                if run:
                    q[(i, j)] = run
            run += col.get(deg, 0)
            if run != 0:
                return None, False
        return q, True
    if kind == 'YX':
        # substitute Y = X + W: work homogeneous-by-total-degree: p_d(X,Y), divide by (Y-X)
        # For each total degree t, p_t(X,Y)=sum c_i X^i Y^(t-i); (Y-X) q_t with q_t of deg t-1.
        byt = {}
        for (i, j), c in p.items():
            byt.setdefault(i + j, {})[i] = c
        q = {}
        for t, row in byt.items():
            # write in terms of X powers: p_t = sum_i c_i X^i Y^(t-i). Dehomogenize Y=1:
            # f(X)=sum c_i X^i = (1-X) g(X), g_i = sum_{l<=i} c_l, need sum all = 0
            run = 0
            for i in range(t):
                run += row.get(i, 0)
                if run:
                    q[(i, t - 1 - i)] = run
            run += row.get(t, 0)
            if run != 0:
                return None, False
        return q, True
    raise ValueError
