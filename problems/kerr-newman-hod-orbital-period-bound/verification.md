
## V3

Verifier V3 (ORCHESTRATOR 6.3). Read only statement.md, lean/parent.target.json, attempts/solverB.md.
Scripts: `verification_compute/V3_identities.py` (exact symbolic expansion, Fraction-coefficient dict polynomials, sqrt(Delta) as a symbol reduced by S^2 -> Delta), `verification_compute/V3_numeric.py` (independent floats: solves eq. (4) directly, not P).

### Statement fidelity
The proof attacks the frozen Lean target verbatim. Eq. (4) re-derived from the equatorial KN metric (g_tt = -(1-g/r^2), 2g_tphi = -2ag/r^2, g_phiphi = r^2+a^2+a^2g/r^2, dphi = 2pi, dt = T): matches exactly (exact check "metric->eq4"). r^2*LHS(4) = -4pi^2 P(T/2pi) (I0) is exact. MATCHES.

### Identities (all exact, symbolic): I0, I0b, I1, I2, I3, I-lc, I-P0, I4, I5 (P(N/D)=0 mod S^2=Delta), I6, P'(x1)=2r^2 sqrt(Delta), extremal-Kerr root, retrograde identity, Pe(2M) = -(M-a)^4 at r=M, Theorem B shift identity, I7, P_r = dP/dr, I8, I9. All pass.

### Step-by-step (main)
H1-H4 correct (H3 uses Q^2 <= M^2 < Mr). Step 2 (P <= P_e) correct. Key Lemma: convex case uses P_e(0)<0, P_e(X)<=0; concave case uses P_e'(X)>=0 (needs a>=0, b>=0, r>b) and strict decrease of P_e'. Both cases exhaustive and valid. Theorem A, Step 5 follow. Numerics: min T/(2pi(r+M)) - 1 = +7.6e-8 over 3e5 samples (incl. ergoregion). No error found.

### Monotonicity (Theorems B, C)
Smaller positive root = N/D checked in all three ergo-cases (via (ag - r^2 S)(ag + r^2 S) = (g-r^2)N). Attainment: N/D continuous on [r_+,inf) for a>0 (D(r_+)=ag>0), blows up at r_+ for a=0, coercive by Theorem A; a minimiser r* exists (uniqueness not needed and not used). Strict r_+(a',.) < r_+(a,.) makes r* admissible. Case split r*=r_+ / r*>r_+ is exhaustive. Interior case: f C^1, P_x>0, f'=0 => P_r=0 => s y^2 = r^4 (I8); AM-GM bound g/sqrt(s) >= 2sqrt(Mr) >= 2M and (r^2+g)delta <= 3r^2(M-a) correct, bracket >= r^2(M+a) > 0. Endpoint case: x*=(r^2+a^2)/a, 2r^2 > 3a(M-a) correct. IVT with P(0)<0 valid. Numerics: 0 violations on 11x11 grid; Tmin(0,0)=3sqrt3.

### Issues
1. MINOR: solverB's claim "unique minimiser" is not made, and correctly not needed; any minimiser works.
2. MINOR: Theorems B/C give strict decrease along coordinate slices (fixed a or fixed Q), which is what the source asserts; not joint monotonicity along arbitrary paths.
No FATAL or GAP issues found.

### Verdicts
- Main (parent target, plus T >= 2pi(r+M)): CORRECT. Confidence high (every identity checked by exact symbolic expansion; the logic is short and each inequality was re-derived).
- Monotonicity (Theorems B, C): CORRECT. Confidence medium-high (all steps re-derived; the analysis-level steps, i.e. attainment, C^1 and IVT, are standard but were checked only in prose).

## V1

Verifier V1 (ORCHESTRATOR 6.1 + 6.3). Inputs read: statement.md, lean/parent.target.json, attempts/solverB.md, and the arXiv:2503.21218v1 PDF (pp. 1-4). Script: `verification_compute/V1_check.py` (stdlib only: exact Fractions plus a float scan).

### 6.1 Statement fidelity: MATCHES (and proves something stronger)
- Eqs. (4) and (5) in the PDF match statement.md and the frozen target verbatim. (5) equals 2pi(r^2 sqrt(Delta) - a g)/(r^2 - g), which is the '+' root of P. Peng's claim is T(r) >= 4piM for r > r_horizon, with "analytical and numerical methods" and no proof.
- solverB proves T >= 2pi(r+M) > 4piM for every positive root of (4), for every real a (a < 0 included), with a^2+Q^2 <= M^2 (extremal case included), and for every r > M (weaker than r > r_+). This implies the frozen target and the source claim (7), including the smallest-root/(5) reading and the ergosurface, where (5) is 0/0.
- Companion claim: m(a,Q) = inf_{r>r_+} x1(r) agrees with Peng's T_min/(2pi), since x1 = N/D equals (5) wherever (5) is defined. Theorems B and C (strict decrease in |Q| at fixed a, and in a at fixed Q) match "decreasing in Q/M and a/M". Combining them also gives Peng's Fig. 1 trend (T_min/M increasing in M at fixed a, Q), because the intermediate point (lambda a, Q) stays in K.

### 6.3 Step check
Identities I re-derived by hand and checked exactly at about 4000 random rational points each, with 0 failures: I0, I0b, I4, I2, I3, the leading coefficient, I1, Pe(2M) at u=0 equal to -(M-a)^4, the extremal Kerr root, the retrograde shift -4g alpha x, the Q-difference, I7, I8 (with P_r checked against a difference quotient), I5, I6, P'(x1) = 2r^2 sqrt(Delta), and the I9 horizon values.
- Key Lemma: the convex case (c >= 0, chord through Pe(0) < 0 and Pe(X) <= 0) is valid. The concave case (Pe' strictly decreasing, so Pe'(x) > Pe'(X) >= 0) is valid. The sign facts (H1)-(H4) hold. An exact rational scan of 120k admissible points (a >= 0, plus the a < 0 version) found 0 violations.
- Theorem A: the equality analysis is correct. The case split is on u^2 - a^2, not on the ergoregion; this is legitimate because P <= Pe for every x.
- Retrograde case: correct.
- Infimum argument: the compactness limit is correct.
- Theorem B: the minimiser exists. For a > 0, D(r_+) = ag > 0. For a = 0, f = r^2/sqrt(Delta) -> infinity at r_+, and f >= r+M -> infinity at large r. r* is admissible for Q' because r_+ decreases strictly. The intermediate value theorem then applies because P(0) < 0. Correct.
- Theorem C, interior case: f'(r*) = 0 gives P_r = 0. I8 then gives y = r^2/sqrt(s), and AM-GM gives g/sqrt(s) >= 2 sqrt(Mr) >= 2M. The bracket is >= r^2(M+a) > 0. Correct.
- Theorem C, horizon case: 2r^2 >= 2M^2 > 3M^2/4 >= 3a(M-a). Correct.
- Float scan: no monotonicity violations on a 30x30 grid. The light-ring relation holds to 4e-8. m(0,0) = 3 sqrt 3 and m(1,0) = 2.

### Issues
1. MINOR: When r* = r_+, "T_min" is an infimum that is not attained for r > r_+. The source says "minimum". This changes nothing in the conclusions.
2. MINOR: The first float scan's monotonicity count included the degenerate row a = 1, where Q = 0 is forced. That was my script's artifact, now fixed; it is not a flaw in the proof.

### Verdicts
- Main theorem (T >= 2pi(r+M) > 4piM for every positive root): CORRECT, confidence 95%.
- Monotonicity theorem (Theorems B and C): CORRECT, confidence 88%. The novelty and source wording of the companion claim (2504.09061 is withdrawn) were not checked here.
