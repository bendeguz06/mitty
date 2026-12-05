# Computation report: kerr-newman-hod-orbital-period-bound
Commands: `.venv/bin/python compute/scan.py` (~2 min, float grid), `compute/cert.py`, `compute/cert2.py` (exact Fractions). Stdlib only.
M=1 throughout; m := 2r-Q^2.

## 1. Reduction (exact)
f(4pi)/(4pi^2) = r^2+a^2+a^2 m/r^2 - 4a m/r^2 - 4 + 4m/r^2 = P/r^2, with P = r^4+(a^2-4)r^2+(2-a)^2 m. CONFIRMED by hand and by exact Fractions at 2000 random rational points (pi replaced by a rational; identity is polynomial in pi).

## 2. Root structure (hand proof, g-identity exact-checked)
f(T) = -A T^2 - B T + C, B>=0, C>0.
- A>0: f(0)>0, concave: exactly one positive root; T>=4pi iff f(4pi)>=0.
- A=0: T=C/B (a>0, m>0), unique; T>=4pi iff f(4pi)=C-4piB>=0. (a=0: no root.)
- A<0 (ergoregion): f = |A|T^2 - BT + C, product C/|A|>0, sum B/|A|>=0, so roots are both positive or non-real: 0 or 2 positive roots (a=0: none). Here f(4pi)>=0 alone does NOT give "all roots >= 4pi"; one also needs vertex B/(2|A|) >= 4pi. Vertex condition is equivalent to g := 2r^2-(2-a)(2r-Q^2) >= 0 (from B+8 pi A... i.e. a m >= 2(m-r^2)). Exact identity (checked at 20000 rational points): g = 2*Delta + a(2r-2a-Q^2), with Delta=r^2-2r+a^2+Q^2 >= 0 for r>=r_+ and 2r-2a-Q^2 >= 2-2a-(1-a^2) = (1-a)^2 >= 0 for r>=1. So g>=0, vertex >= 4pi, and f(4pi)>=0 gives BOTH roots >= 4pi. So the statement holds for every positive root, not only the smallest. Numerics: 1.6e7 ergoregion points (a,Q^2,r grid), no negative discriminant, smaller root/(4pi) min = 1.00125, no root below 4pi.

## 3. Numerics on P
Grid 401x401 in (a,Q^2) times 401 radii (r_+ to r_+ +8, quadratic spacing): min P = 0 at (a,Q,r)=(1,0,1) only (extremal Kerr corner); no negative values anywhere. Same over r>=1 with no horizon constraint.

## 4. CERTIFICATE (exact identity, verified symbolically by dict-polynomial expansion cert.py and at 20000 random rational points incl. out-of-domain ones)
With u=1-a, s=r-1:
P = (1-a)^4 + 4(1-a)^2 (r-1) + (a^2+2)(r-1)^2 + 4(r-1)^3 + (r-1)^4 + (2-a)^2 (1 - a^2 - Q^2).
(P is linear decreasing in Q^2; the first five terms are P at Q^2=1-a^2, equal to (1-a)^4 at r=1.)
Hence P>=0 whenever r>=1 and a^2+Q^2<=1 (no need for a>=0 or r>r_+; r_+>=1 suffices). P=0 iff a=1, r=1, Q=0. Strictly positive on the whole domain r>r_+ (since r>=r_+>1 unless extremal... at r>r_+ >=1 we have s>0 so P>0). So f(4pi)>0 strictly for r>r_+, giving T>4pi strictly (the bound 4pi is only an infimum, approached at a=1,Q=0,r->1).

## 5. Conclusion
Together with section 2 this is a complete proof for Kerr-Newman (all positive roots of Peng eq. (4), r>r_+, M=1, a>=0 (a in [0,1]), a^2+Q^2<=1): T>4pi M. Exact-checked: step 1 identity, P certificate, g identity. Numerical only: scans. Note quadratic-root-count argument (hand) assumes A,B,C as given; B>=0 uses a>=0, m=2r-Q^2>0 (true: r>=1, Q^2<=1 gives m>=1). Not Lean-checked.
