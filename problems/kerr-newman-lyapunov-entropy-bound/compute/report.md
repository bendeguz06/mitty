
# Computation report (kerr-newman-lyapunov-entropy-bound, 2026-12 round 2)
## What was computed
x=r0, p=q^2, lam^2=(x-1)^2(3x-4p)/((x-p)(x^2+3x-2p)^2) (GKR form simplified). Retrograde ring: x^2-3x+2p = +2a sqrt(x-p) (verified: Kerr r0>=3; ring_order.py shows it is the larger root; 0 of 450007 grid points had r_+>=r0). a^2=(x^2-3x+2p)^2/(4(x-p)). Region: p in [0,1], x>=2 (c=x^2-3x+2p>=0 with p<=1 forces x>=2 or x<=1).
## Files
region_opt.py (Decimal 40 digits, 1500x3000 grid, ~14 s), bound_test.py, poly.py, cert.py, cert2.py, cert3.py, cert_verify.py (exact Fractions), ring_order.py. Run with .venv/bin/python.
## Results
Numerical (Decimal grid): max 4 lam^2 (r_+^2+a^2)=0.5925 (->16/27 at Schwarzschild); max 27 lam^2 T/4 = 0.99987 (->1 at x=3,p=0). Crude r_+<=r0 FAILS: 4 lam^2(2r0-q^2) reaches 1.1018 at r0~4.0, q^2~0, a~1 (near-extremal Kerr). Use instead T=2r_+-q^2<=4-q^2 (r_+<=2): numerically max 27 lam^2(4-p)/4 = 0.99995.
## Certificate (exact)
F(x,p)=4(x-p)(x^2+3x-2p)^2-27(x-1)^2(3x-4p)(4-p) = F0+F1 p+F2 p^2+F3 p^3, F0=4x(x-3)^2(x^2+12x-9), F2=-92x^2+280x-108, F3=-16. F>=0 on x>=2, 0<=p<=1:
(I1) F=(1-p)F0+p H1+p(1-p)(92x^2-280x+124+16p), H1=F(x,1)=94+137t+60t^2+73t^3+60t^4+4t^5, t=x-2; valid for x>=51/20 (quadratic factor >0).
(I2) F=(1-p)F0+p H2+F2 p^2+16p(1-p)(1+p), H2=10+225t+152t^2+73t^3+60t^4+4t^5; for 2<=x<=51/20 (F2>0 there, concave, positive at ends).
Identities checked exactly at 2000 random rational points (polynomial degree small, so also identically true by hand-expansion consistency); positivity of pieces exact on grid and by sign of coefficients. Hence 27 lam^2 (4-q^2) <= 4, so 27 lam^2 (r_+^2+a^2) <= 4 and 4 lam^2 T <= 16/27 < 1. Equality only x=3,p=0.
## Limitations
Region x>=2 derived by hand; prograde ring not covered; sign of lam^2 formula relies on GKR.
