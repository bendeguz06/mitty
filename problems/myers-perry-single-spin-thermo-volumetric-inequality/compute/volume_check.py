"""Independent exact check of the thermodynamic volume of singly-spinning Myers-Perry.

Starting point (NOT the paper's eq. (50)): singly-rotating Kerr-AdS_D thermodynamics
(Hawking-Hunter-Taylor-Robinson 1999; Gibbons-Perry-Pope 2005; Cvetic-Gibbons-Kubiznak-Pope 2011):
    Delta_r(r_+) = 0  =>  2m = r_+^{D-5} (r_+^2 + a^2)(1 + g r_+^2),   g = 1/l^2,  Xi = 1 - a^2 g
    M = A_{D-2} m (1 + (D-4) Xi/2) / (4 pi Xi^2)
    J = A_{D-2} m a / (4 pi Xi^2)
    S = A_{D-2} r_+^{D-4} (r_+^2 + a^2) / (4 Xi)
    P = (D-1)(D-2) g / (16 pi)
V := (dM/dP)_{S,J} is computed by exact implicit differentiation (forward-mode dual
numbers over Fractions, all quantities are rational in r_+, a, g for integer D).
Rescaled quantities (divide by A_{D-2}, multiply by pi where pi is in a denominator)
make everything rational:  V/A_{D-2} = 16/((D-1)(D-2)) * d(pi M/A_{D-2})/dg |_{S,J}.

Checks:
 (a) at g=0 compare with paper eq. (50): V = (r_+ A/(D-1)) (1 + a^2/((D-2) r_+^2)),
     A = A_{D-2} (r_+^2+a^2) r_+^{D-4};  and M with paper eq. (49).
 (b) at g != 0 compare with CGKP 2011 single-spin formula
     V = (r_+ A/(D-1)) (1 + (1+g r_+^2) a^2 / ((D-2) Xi r_+^2)),  A = A_{D-2} r_+^{D-4}(r_+^2+a^2)/Xi.
 (c) flat first law  dM = T dS + Omega dJ at g=0 with T = ((D-3) r^2 + (D-5) a^2)/(4 pi r (r^2+a^2)),
     Omega = a/(r^2+a^2)  (Myers-Perry 1986 / Emparan-Myers 2003).
Run: .venv/bin/python problems/myers-perry-single-spin-thermo-volumetric-inequality/compute/volume_check.py
"""
from fractions import Fraction as Fr
import itertools, sys


class Dual:
    """value + sum_i d[i] eps_i, eps_i eps_j = 0 (first-order, 3 directions)."""
    def __init__(self, v, d=(0, 0, 0)):
        self.v = Fr(v); self.d = tuple(Fr(x) for x in d)
    def _c(self, o):
        return o if isinstance(o, Dual) else Dual(o)
    def __add__(self, o):
        o = self._c(o); return Dual(self.v + o.v, [x + y for x, y in zip(self.d, o.d)])
    __radd__ = __add__
    def __sub__(self, o):
        o = self._c(o); return Dual(self.v - o.v, [x - y for x, y in zip(self.d, o.d)])
    def __rsub__(self, o):
        return self._c(o) - self
    def __mul__(self, o):
        o = self._c(o); return Dual(self.v * o.v, [self.v * y + o.v * x for x, y in zip(self.d, o.d)])
    __rmul__ = __mul__
    def __truediv__(self, o):
        o = self._c(o); inv = Dual(1 / o.v, [-x / o.v ** 2 for x in o.d]); return self * inv
    def __rtruediv__(self, o):
        return self._c(o) / self
    def __pow__(self, n):
        assert isinstance(n, int) and n >= 0
        out = Dual(1)
        for _ in range(n):
            out = out * self
        return out


def thermo(D, r, a, g):
    """Return (piM, S, piJ) all divided by A_{D-2}; r,a,g are Duals."""
    Xi = 1 - a * a * g
    m = r ** (D - 5) * (r * r + a * a) * (1 + g * r * r) / 2 if D >= 5 else \
        (r * r + a * a) * (1 + g * r * r) / (2 * r)  # D=4: r^{-1}
    piM = m * (1 + Fr(D - 4) * Xi / 2) / (4 * Xi * Xi)
    S = (r ** (D - 4) * (r * r + a * a)) / (4 * Xi)
    piJ = m * a / (4 * Xi * Xi)
    return piM, S, piJ


def V_from_first_principles(D, r0, a0, g0):
    r = Dual(r0, (1, 0, 0)); a = Dual(a0, (0, 1, 0)); g = Dual(g0, (0, 0, 1))
    piM, S, piJ = thermo(D, r, a, g)
    # Solve dS = dJ = 0 with dg = 1:  [S_r S_a; J_r J_a][dr;da] = -[S_g; J_g]
    Sr, Sa, Sg = S.d; Jr, Ja, Jg = piJ.d
    det = Sr * Ja - Sa * Jr
    dr = (-Sg * Ja + Sa * Jg) / det
    da = (-Sr * Jg + Jr * Sg) / det
    dpiM_dg = piM.d[0] * dr + piM.d[1] * da + piM.d[2]
    return Fr(16, (D - 1) * (D - 2)) * dpiM_dg, (piM, S, piJ)


def V_paper_eq50(D, r, a):
    A = (r * r + a * a) * r ** (D - 4)
    Vp = A * r / (D - 1)
    return Vp * (1 + a * a / ((D - 2) * r * r))


def V_cgkp(D, r, a, g):
    Xi = 1 - a * a * g
    A = r ** (D - 4) * (r * r + a * a) / Xi
    return r * A / (D - 1) * (1 + (1 + g * r * r) * a * a / ((D - 2) * Xi * r * r))


def main():
    ok = True; n = 0
    rs = [Fr(1), Fr(3, 2), Fr(2, 7)]
    as_ = [Fr(0), Fr(1, 3), Fr(10), Fr(7, 5)]
    for D in range(4, 16):
        for r0, a0 in itertools.product(rs, as_):
            if D == 4 and a0 > r0:
                continue  # D=4: r_+ is the outer root only if a <= r_+ (formula identity holds anyway)
            V, (piM, S, piJ) = V_from_first_principles(D, r0, a0, Fr(0))
            Vp = V_paper_eq50(D, r0, a0)
            # eq. (49): 16 pi M/((D-2) A) = (r^2+a^2) r^{D-5}
            m49 = (r0 * r0 + a0 * a0) * Fr(r0) ** (D - 5) if D >= 5 else (r0 * r0 + a0 * a0) / r0
            ok &= (V == Vp) and (16 * piM.v / (D - 2) == m49)
            # first law at g=0:  pi dM = (pi T) dS + Omega d(pi J), in each of directions r, a
            piT = ((D - 3) * r0 * r0 + (D - 5) * a0 * a0) / (4 * r0 * (r0 * r0 + a0 * a0))
            Om = a0 / (r0 * r0 + a0 * a0)
            for k in (0, 1):
                ok &= piM.d[k] == piT * S.d[k] + Om * piJ.d[k]
            n += 1
            for g0 in (Fr(1, 5), Fr(1, 1000)):
                if 1 - a0 * a0 * g0 <= 0:
                    continue
                Vg, _ = V_from_first_principles(D, r0, a0, g0)
                ok &= Vg == V_cgkp(D, r0, a0, g0)
                n += 1
    print(f"checks performed: {n}; all exact equalities hold: {ok}")
    # print one example
    D, r0, a0 = 6, Fr(1), Fr(10)
    V, _ = V_from_first_principles(D, r0, a0, Fr(0))
    print(f"D=6, r+=1, a=10: V/A_4 (first principles) = {V} ; eq.(50) gives {V_paper_eq50(D, r0, a0)}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
