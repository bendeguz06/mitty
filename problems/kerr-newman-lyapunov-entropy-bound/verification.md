
## V3

Verifier V3 (ORCHESTRATOR 6.3), independent referee reconstruction of `attempts/solverB.md` against frozen targets `lean/parent.target.json`, `lean/sharp.target.json` (revision 1). Scripts: `verification_compute/V3_identities.py`, `verification_compute/V3_geodesic.py`.

### Statement fidelity: MATCHES
The proof covers the Lean goals as written: the hypotheses used are only `0 < m`, `a^2+q^2 <= m^2`, `m + sqrt(m^2-a^2-q^2) < r0`. The ring hypothesis is never used. That is legitimate because the claim is stronger (it holds for every r0 > r_+), so dropping it cannot break fidelity. The literal LHS (m-r0)^2(4Q-3m r0)/((Q-m r0)(r0(3m+r0)-2Q)^2) equals U T/(P D^2): cross-multiplication was checked symbolically. The RHS 4pi/(27 pi S') = 4/(27S') since pi > 0. The only sqrt that matters, sqrt(m^2-a^2-q^2), has a radicand >= 0 by hypothesis. The other sqrt sits only in the unused hypothesis.

### (i) Lyapunov exponent
I derived it independently: equatorial null geodesic, E=1, R=(r^2+a^2-ab)^2-Delta(b-a)^2, r^2 dr/dtau=±sqrt R, r^2 dt/dtau=(r^2+a^2)(r^2+a^2-ab)/Delta+a(b-a). Linearising at R=R'=0 gives lambda_t^2 = R''/(2(r0^2 tdot)^2). Numerically (finite differences, both rings, 2000 random (a,q)), this agrees with GKR (4.81) to a relative error of 6e-7, which is the finite-difference error. Schwarzschild gives 1/27. No discrepancy.

### (ii) Identities (own dict-of-monomials Fraction expander, fully symbolic in m, r0, Q)
I3 (m^3 M = Q^2 M0 + (m^2-Q)^2 M1 + (m^2-Q)Q W + 16 m^3 (m^2-Q) Q^2): residual 0. I1: residual 0. I4 (Z decomposition): residual 0. Discriminants: -19324 and -62268 (both negative).

### (iii) Steps
- Step 0 (P > m^2-Q >= 0, D > 2m^2): correct.
- Step 1 (S' = 2m r_+ - Q): correct.
- Step 2 (w <= sqrt(m^2-Q) <= m - Q/(2m), so S' <= 4m^2-2Q): correct.
- Step 3: M0, W, M1 >= 0 for x >= 0. Minor slip: the regrouping in M0 and W drops powers of m (it should read m x (40x^2-46mx+134m^2) and m x (84x^2-198mx+302m^2)). With m > 0 the argument is unaffected.
- Step 4: dividing by P D^2 > 0 and splitting on the sign of T is valid. Equality analysis is correct (λ²=0 needs r0=m, which is excluded).
- Random float sanity check, 200k points with r0 > r_+ (not on the ring): max of 27 λ² S'/4 is 0.99946 < 1.

### (iv) Parent
4/27 < 1/4 and S' > 0, so the sharp bound implies the parent, strictly.

### Issues
1. Step 3 regrouping omits factors of m in M0 and W. MINOR (cosmetic, homogeneous).
No other issues found.

### Verdicts
- Parent: CORRECT (confidence high, ~95%).
- Sharp: CORRECT (confidence high, ~95%).
Not checked: the monotonicity and non-monotonicity claims (4), which are not part of either target.

## V1

Verifier V1 (ORCHESTRATOR 6.1 + 6.3). Read: statement.md, lean/parent.target.json, lean/sharp.target.json, attempts/solverB.md. Scripts: verification_compute/V1_identities.py, verification_compute/V1_side_claims.py (stdlib only, exact Fraction arithmetic).

### 6.1 Statement fidelity: MATCHES (proved theorem is stronger)
- Fetched arXiv:2403.10605 (PDF, extracted text). Eq. (4.77) Delta, (4.78) r_h+-, (4.81) lambda^2 = (m-r0)^2(4q^2-3mr0)/((q^2-mr0)(r0(3m+r0)-2q^2)^2), and (5.6) lambda^2 <= pi/(4S) with S = Area/4 (stated near 4.51) = pi(r_+^2+a^2) for KN. All match statement.md and both frozen targets verbatim (pi not cancelled in Lean).
- The proof uses only 0<m, a^2+q^2<=m^2, r0>r_+. It never uses the ring equation, so it proves the bound for every r0>r_+. That covers the outer ring however you identify it (so the choice "retrograde = outer" made in the target cannot cause trouble) and it is at least as strong as the source claim on the source's domain. The Schwarzschild check of (4.81) gives lambda^2 = 1/(27m^2) = 4pi/(27S), as in (4.50)-(4.51).
- Edge cases. Extremal: w=0 is allowed, and r0>r_+=m gives P>0 and D>0. Denominators: P=mr0-q^2 > m^2-q^2 >= 0 and D > 2m^2, so they never vanish and Lean's x/0 convention plays no role. Sign of lambda^2: when T=3mr0-4q^2<=0, lambda^2<=0 (this happens for r0 < 4q^2/(3m)) and the bound is trivial. This is handled correctly in the proof. Near extremal RN with r0 -> m+ the value of 27 lambda^2 S' is negative (checked numerically).

### 6.3 Steps re-derived
- Step 1: r_+^2 = 2m r_+ - a^2 - q^2, so S' = 2m r_+ - q^2. Correct.
- Step 2: w^2 <= m^2-q^2 <= (m - q^2/(2m))^2, and the right side is >= m/2 > 0. So S' <= 4m^2-2q^2, with equality iff a=q=0. Correct. Exact checks at 20000 random points pass.
- Step 3: identity I3 confirmed as an exact polynomial identity in (m, x, Q) using my own dict-based Fraction polynomial expansion (output: True). Quadratic discriminants: -19324 for M0 and -62268 for W, so M0 >= 0 and W >= 0 for x >= 0. M1 = 4(x+m)(x-2m)^2(x^2+14mx+4m^2) >= 0. So M >= 0. Correct.
- Step 4: with P,D>0 we have lambda^2 = UT/(PD^2), and M >= 0 is equivalent to 27 lambda^2 (4m^2-2Q) <= 4. The sign split on T is correct: if T>0 then lambda^2>=0 and Step 2 applies; if T<=0 then lambda^2<=0. No gaps. 0 violations at 20000 exact random points with arbitrary r0>r_+.
- Equality: this needs T>0, lambda^2>0, a=q=0 (Step 2) and M=0, i.e. Q=0 and r0=3m. On the ring with a=q=0, r0=3m. The claim is correct.
- Prograde ring: the conditional claim (bound holds wherever r0>r_+) follows trivially, because the ring equation is never used. Correct.
- Side claims, not part of the targets: numerically V(a=0)=0.305949 and V(a=0.1)=0.311688 at q=0.9 on the retrograde ring, so V is not monotone in |a|, as claimed. The 300x300 grid maximum over both rings is 16/27, at Schwarzschild. I did not audit I4 or the geodesic cross-check; neither is needed for the targets.

### Issues
None FATAL and no GAP. MINOR: the "Candidate Lean steps" are untested, which the attempt says itself. It is a prose proof only.

### Verdicts
- Parent (GKR 5.6): CORRECT. Confidence high (~97%): an elementary chain whose key identity I confirmed symbolically and independently.
- Sharp (lambda^2 <= 4pi/(27S)): CORRECT. Confidence high (~97%).

## V2
# Verification report (V2, adversarial numerics + logic audit of attempts/solverB.md)
## Statement fidelity: MATCHES
The proof targets the frozen Lean statements verbatim. It proves something stronger: it holds for every r0 > r_+, and the ring hypothesis is never used. Dropping a hypothesis only makes the result stronger. The RHS pi/(4 pi S') = 1/(4S') and 4pi/(27 pi S') = 4/(27 S') once pi > 0 is cancelled.
## Checks
- Identity I3 (m^3 M = Q^2 M0 + (m^2-Q)^2 M1 + (m^2-Q) Q W + 16 m^3 (m^2-Q) Q^2): verified as an EXACT polynomial identity in (m, x, Q) using a fresh dict-polynomial implementation (verification_compute/V2_identity.py).
- Discriminants: -19324 (M0) and -62268 (W), both negative.
- Denominators. r0 > r_+ = m + w >= m >= |q|, so P = m r0 - Q > m^2 - Q >= 0 (so r0 > Q/m holds), D > 2m^2 > 0 and x = r0 - m > 0. 4m^2 - 2Q >= 2m^2 > 0.
- Step 2: S' = 2m r_+ - Q, and w <= sqrt(m^2-Q) <= m - Q/(2m). Both inequality directions are correct.
- Step 4: M >= 0 is equivalent to 27 lambda^2 (4m^2-2Q) <= 4 for either sign of T, because P D^2 > 0. Combining with Step 2 needs lambda^2 >= 0, which is exactly the case T > 0. The case T <= 0 is trivial. The case split is exhaustive.
- Equality: lambda^2 > 0 when T > 0 (since r0 != m). Tightness then forces a = q = 0 (Step 2) and r0 = 3m (M1). The characterisation is correct.
- Numerics: 60-digit Decimal, m = 1, coordinate-ascent local maximisation. Starts covered 300 free points with r0 - r_+ in {1e-12, ..., 100}, near-extremal points (1 - a^2 - q^2 down to 1e-20, all angles) with r0 - r_+ down to 1e-30, and 80 starts on each of the retrograde and prograde rings (verification_compute/V2_adversarial.py). Every run converged to Schwarzschild (|a|, |q| ~ 1e-26, r0 = 3) with value 3.99999...9 < 4. No violation was found.
- Monotonicity side claim: identity I4 and the log-derivative are verified exactly (V2_I4.py). The numerics confirm that V increases in a near a = 0 on the retrograde ring for q = 0.3, 0.6, 0.9 and 0.99. At q = 0.9, V(0) = 0.305948 and V(0.1) = 0.311688, as claimed.
## Issues found
1. M0 and W factorisation text: the bracket should read x[16m^4 + 4x^4 + m x (40x^2 - 46mx + 134m^2)]. The proof writes x(...) and omits the factor m. Since m > 0, this is harmless. MINOR.
2. The prose's Lean sketch is uncompiled. This does not affect the prose proof. MINOR.
## Verdict: parent CORRECT; sharp CORRECT
## Confidence: high (about 95%). The key identity is exact, every sign was checked, and the adversarial search found nothing.
