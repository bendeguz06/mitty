"""Solver B: exact checks (stdlib only: fractions, decimal) for attempts/solverB.md."""
from fractions import Fraction as F
from decimal import Decimal, getcontext
getcontext().prec = 60
print("101^5 =", 101**5, " 2626^3 =", 2626**3, " 2626 == 101*26:", 2626 == 101*26)
print("101^2 =", 101**2, " 26^3 =", 26**3)
# polynomial identities checked by evaluation at > degree many integer points
def same(p, q, n=10): return all(p(t) == q(t) for t in range(-n, n))
print("D=6: 64y^2-(y+3)^3 == -(y-1)(y^2-54y-27):", same(lambda y: 64*y*y-(y+3)**3, lambda y: -(y-1)*(y*y-54*y-27)))
print("D=9: 343y-(y+6)^3 == -(y-1)(y^2+19y-216):", same(lambda y: 343*y-(y+6)**3, lambda y: -(y-1)*(y*y+19*y-216)))
print("D=9: y^2+19y-216 == (y-8)(y+27):", same(lambda y: y*y+19*y-216, lambda y: (y-8)*(y+27)))
print("D=7: 25(1+x)-(5+x)^2 == x(15-x):", same(lambda x: 25*(1+x)-(5+x)**2, lambda x: x*(15-x)))
print("P_6(100) =", 4**3*101**2 - 104**3)
# literal reduction check at rational sample points: bases of LHS and RHS (with r^k integer powers)
for D in range(6, 12):
    for (r, a, A) in [(F(1), F(10), F(7,3)), (F(2,3), F(5), F(1,9))]:
        M = A*(D-2)*(r**2+a**2)*r**(D-5)            # times 1/(16 pi); pi cancels below
        Lb = 16*M/(16*(D-2)*A)
        Rb = (D-1)*((A*(r**2+a**2)*r**(D-4))*r/(D-1)*(1+a**2/((D-2)*r**2)))/A
        x = a**2/r**2
        assert Lb == r**(D-3)*(1+x) and Rb == r**(D-1)*(1+x)*(1+x/(D-2))
print("base reductions verified at sample points")
# thresholds by bisection (Decimal), D=6..20
def f(t, D): 
    p = Decimal(2)/(D-3); c = Decimal(1)/(D-2)
    return (1+t)**p - 1 - c*t
for D in range(6, 21):
    p = Decimal(2)/(D-3); c = Decimal(1)/(D-2)
    xs = (p/c)**(1/(1-p)) - 1
    lo, hi = xs, Decimal(10)**6
    assert f(lo, D) > 0 and f(hi, D) < 0
    for _ in range(200):
        mid = (lo+hi)/2
        if f(mid, D) > 0: lo = mid
        else: hi = mid
    print(D, "x* =", str(xs)[:10], " x_D =", str(lo)[:16])
print("26+6*sqrt(21) =", Decimal(26)+6*Decimal(21).sqrt())
