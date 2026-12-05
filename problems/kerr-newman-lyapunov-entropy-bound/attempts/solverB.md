# Attempt: complete self-contained prose proof (solverB)

## Summary (3 lines)
Attempted: an elementary prose proof of GKR (5.6) and of the sharp bound 27 λ²(r₊²+a²) ≤ 4 for Kerr-Newman. The photon-ring equation turns out not to be needed: the bound holds at every radius r0 ≥ m, so it covers both rings at once.
Proved: (1) parent GKR 5.6; (2) the sharp bound, with equality iff a=q=0 (and r0=3m); (3) the sharp bound also holds on the prograde ring wherever it lies outside the horizon; (4) sup 4λ²S/π = 16/27, attained only at Schwarzschild. 4λ²S/π is not monotone in |a| on the retrograde ring (proved), while monotonicity in |q| (both rings) and in |a| (prograde ring) is only supported numerically. The GKR λ² was rederived exactly from the KN geodesic equations and agrees.
Verdict: FULL PROOF CLAIMED for (1), (2), (3) and for the value and uniqueness of the sup in (4). PARTIAL on the monotonicity part of (4).

## Context receipt
`mitty research context` ran successfully for both frozen targets (revision 1):
- parent `kerr-newman-lyapunov-entropy-bound`, fingerprint `f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1`, offer `6bbc4df5212eb6ca24544b481303a94f6178e76fdfdf30a821488a69f5c0516a`.
- sharp `kerr-newman-lyapunov-entropy-bound-sharp`, fingerprint `98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87`, offer `feadd6168f53bf29d644621952c06780dc297726664b69eeb321814658089767`.
Imports: `Mathlib.Analysis.SpecialFunctions.Pow.Real`. Assumptions: none. The bounded premises returned (Myers-Perry results) are irrelevant and are not used.

## Statement as attacked (verbatim Lean goals)
Parent:
`∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → r0 ^ 2 - 3 * m * r0 + 2 * q ^ 2 - 2 * |a| * Real.sqrt (m * r0 - q ^ 2) = 0 → (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) ≤ Real.pi / (4 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)))`

Sharp: the same, with right-hand side `4 * Real.pi / (27 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)))`.

## Argument

Notation. Q := q², w := √(m² − a² − q²) ≥ 0 (the radicand is ≥ 0 by hypothesis), r₊ := m + w, and S' := r₊² + a² = S/π.
GKR: λ² := (m − r0)²(4Q − 3m r0)/((Q − m r0)(r0(3m + r0) − 2Q)²).
Abbreviations: P := m r0 − Q, T := 3m r0 − 4Q, D := r0² + 3m r0 − 2Q, U := (r0 − m)².
Since (4Q − 3mr0)/(Q − mr0) = T/P, we have **λ² = U T/(P D²)** whenever P ≠ 0.

**Step 0 (only hypotheses used).** From a² ≥ 0 we get Q ≤ m², so |q| ≤ m. Also r0 > r₊ = m + w ≥ m > 0. Hence:
- P = m r0 − Q > m² − Q ≥ 0, so P > 0;
- D = r0² + 3mr0 − 2Q > m² + 3m² − 2m² = 2m² > 0;
- x := r0 − m > 0.

So no denominator vanishes, and Lean's x/0 = 0 convention never applies. S' ≥ r₊² ≥ m² > 0.
The photon-ring equation (4th hypothesis) is **never used**. Everything below holds for every r0 > r₊; in fact r0 ≥ m with r0 > Q/m is enough.

**Step 1 (entropy identity).** w² = m² − a² − Q gives r₊² = m² + 2mw + w² = 2m r₊ − a² − Q, so **S' = 2m r₊ − Q = 2m² + 2mw − Q.** (Checked in the script, I-chain.)

**Step 2 (entropy bound).** We have 2mw ≤ 2m√(m² − Q) because a² ≥ 0 and √ is monotone. Next, √(m² − Q) ≤ m − Q/(2m), because the right side is ≥ m/2 > 0 and (m − Q/(2m))² = m² − Q + Q²/(4m²) ≥ m² − Q. Hence
**S' ≤ 4m² − 2Q.**
Equality in Step 2 holds iff a² = 0 (first inequality, when m² − Q > 0; if m² − Q = 0 it forces a = 0 anyway) and Q = 0 (second inequality). So equality iff a = q = 0.

**Step 3 (key polynomial inequality).** Define
M := 4 P D² − 27 U T (4m² − 2Q).
Exact polynomial identity (I3, verified symbolically in exact arithmetic):

m³·M = Q²·M₀ + (m² − Q)²·M₁ + (m² − Q)·Q·W + 16 m³ (m² − Q) Q²,  where x = r0 − m and
- M₀ = x(16m⁴ + 134m³x − 46m²x² + 40m x³ + 4x⁴),
- M₁ = 4(x + m)(x − 2m)²(x² + 14m x + 4m²),
- W = x(144m⁴ + 302m³x − 198m²x² + 84m x³ + 8x⁴).

In scaled form (m = 1, u = 1 − Q) this reads M = (1−u)²M₀ + u²M₁ + u(1−u)W + 16u(1−u)², which is identity I2.

For x ≥ 0 every factor is nonnegative:
- M₀: 40x² − 46m x + 134m² > 0 (discriminant 46² − 4·40·134 < 0), so M₀ = x[16m⁴ + 4x⁴ + x(40x² − 46mx + 134m²)] ≥ 0. It vanishes only at x = 0.
- W: 84x² − 198m x + 302m² > 0 (discriminant 198² − 4·84·302 < 0), so W ≥ 0. It vanishes only at x = 0.
- M₁ ≥ 0. It vanishes only at x = 2m (r0 = 3m).
- Q ≥ 0 and m² − Q ≥ 0.

Hence **M ≥ 0** for all r0 ≥ m and 0 ≤ Q ≤ m². When is M = 0?
- If 0 < Q < m², the term 16m³(m² − Q)Q² is > 0, so M > 0.
- If Q = 0, then m³M = m⁴M₁ = 0 iff r0 = 3m. (Cross-check, I1: M(r,0) = 4r(r−3)²(r²+12r−9) for m = 1.)
- If Q = m², then m³M = m⁴M₀ = 0 iff r0 = m. That is excluded by r0 > m.

So under Step 0, **M = 0 iff (Q = 0 and r0 = 3m).**

**Step 4 (conclusion of the sharp bound).** Since P, D > 0, the inequality M ≥ 0 is equivalent to 27 λ² (4m² − 2Q) ≤ 4.
- Case T ≤ 0: λ² = UT/(PD²) ≤ 0 and S' > 0, so 27λ²S' ≤ 0 < 4 (strict).
- Case T > 0: λ² ≥ 0, so Step 2 gives 27λ²S' ≤ 27λ²(4m² − 2Q) ≤ 4.

Thus **27 λ² S' ≤ 4, i.e. λ² ≤ 4π/(27S)**: the Lean RHS equals 4/(27S') after cancelling π > 0.

Equality. In case T > 0 with λ² > 0 (note λ² = 0 gives strict inequality), equality needs both Step 2 and Step 3 to be tight, i.e. a = q = 0 and r0 = 3m. For a = q = 0 the retrograde equation reads r0(r0 − 3m) = 0 with r0 > 2m, so r0 = 3m. There λ² = 1/(27m²) and S' = 4m², and equality holds. **So on the ring, equality holds iff a = q = 0.**

**Step 5 (parent GKR 5.6).** S' > 0, so 4π/(27πS') < π/(4πS') since 4/27 < 1/4. The parent follows from Step 4, and in fact holds strictly everywhere.

**Edge cases.** All are covered because Steps 0–4 use only 0 < m, a² + q² ≤ m², and r0 > r₊:
- extremal (w = 0, r₊ = m);
- a = 0 (RN);
- q = 0 (Kerr);
- extremal RN (r0 = 2m, Q = m², x = m, M = m⁻³·m⁴M₀(m) > 0);
- both signs of a and q.

**(3) Prograde ring.** The prograde ring is r0² − 3mr0 + 2Q + 2|a|√(mr0 − Q) = 0. Whenever it lies outside the horizon (r0 > r₊), Steps 0–4 apply verbatim, since they never used the ring equation. So **27λ²S' ≤ 4 holds on the prograde ring too.** Equality needs a = q = 0, and then the ring is r0 = 3m. No counterexample exists. Exact rational checks at 1763 prograde ring points and 590 retrograde ring points pass.

**(4) Supremum and monotonicity.** Let V := 4λ²S/π = 4λ²S'.
- By Step 4, V ≤ 16/27 on both rings, with equality only at Schwarzschild. **So sup V = max V = 16/27**, attained uniquely at a = q = 0.
- By continuity, V is close to 16/27 only near Schwarzschild. An explicit sup-gap function is not derived; numerical tables are below.
- *No monotonicity in |a| on the retrograde ring (proved).* Fix 0 < Q < m² and set m = 1. At a = 0 the ring is r₁ = (3 + √(9 − 8Q))/2 ≥ 2, where X := r² − 3r + 2Q = 0. Write the retrograde equation as g(r,a) = X − 2a√(r − Q) = 0 with a ≥ 0. Then ∂g/∂r = 2r₁ − 3 > 0, so by the implicit function theorem dr0/da(0⁺) = 2√(r₁ − Q)/(2r₁ − 3) > 0.
  - r₊ = 1 + √(1 − a² − Q) has derivative 0 at a = 0.
  - Logarithmic differentiation gives ∂_r λ² = λ²·Z/((r−1)TPD), with Z = 2TPD + 3(r−1)PD − (r−1)TD − 2(2r+3)(r−1)TP.
  - Identity I4: Z = X·(−6r² − 6r + 15rQ + 19Q − 8Q²) + 12Q(r(2 − Q) − Q). On X = 0 this gives Z = 12Q(r₁(2 − Q) − Q) ≥ 12Q(4 − 3Q) > 0.
  - Hence dV/da(0⁺) = 4(2r₊ − Q)·∂_rλ²·dr0/da > 0.

  So on the retrograde ring V strictly increases in |a| near a = 0 for every 0 < q < m. At fixed q the maximum over a is not the RN value: e.g. q = 0.9 gives V(0) = 0.30595 and V(0.1) = 0.31169. On the prograde ring dr0/da < 0, so V decreases near a = 0.
- *Numerical only, a conjecture and not proved:* V is nonincreasing in |q| at fixed a on both rings, and nonincreasing in |a| on the prograde ring. On a 400×400 grid there were 0 violations; the retrograde ring had 6092 violations in a, all at a < 0.1.

**(Geodesic cross-check of λ².)** Use equatorial KN null geodesics with E = 1, b = L/E and Carter constant 0:
- r² dr/dτ = ±√R, where R(r) = (r² + a² − ab)² − Δ(b − a)²;
- r² dt/dτ = (r² + a²)(r² + a² − ab)/Δ + a(b − a).

Circular orbit: R = R' = 0. Linearising (dr/dτ)² = R/r⁴ gives δr̈ = (R''/(2r0⁴))δr. Hence the coordinate-time exponent is **λ² = R''(r0)/(2(r0² ṫ)²)**.

To work in exact rationals, choose rational m, r0, s and set Q = m r0 − s² and a = X/(2s). Then √Δ = −(X + 2a²)/(2a) is rational (identity I5), and ξ = b − a = 4r0√Δ/Δ'. With these choices the script checks exactly that R(r0) = R'(r0) = 0 and that R''/(2(r0²ṫ)²) equals GKR (4.81). This holds at 2353 points (both rings, a of both signs) plus RN points. **No discrepancy:** GKR (4.81) is the Boyer-Lindquist coordinate-time Lyapunov exponent squared of the equatorial circular null orbit.

## What was actually proved (precise)
**Theorem.** Let m > 0, a² + q² ≤ m², and let r0 > m + √(m² − a² − q²) be arbitrary (no ring equation needed). Then 27λ²(r₊² + a²) ≤ 4, with λ² the GKR expression. Equality holds iff a = q = 0 and r0 = 3m.

Consequences:
- Both frozen targets (sharp and parent) hold, under even weaker hypotheses: the parent holds strictly.
- The same bound holds on the prograde ring wherever it lies outside the horizon.
- sup 4λ²S/π = 16/27, attained only at Schwarzschild.
- Non-monotonicity in |a| on the retrograde ring, for each fixed 0 < |q| < m.

## What blocks the rest
- Monotonicity of 4λ²S/π in |q| (both rings) and in |a| (prograde ring): only numerical evidence. A proof would have to track r0(a,q) through the ring equation, which the main proof avoids. **[GAP: conjecture, not proved.]**
- No explicit closed form for the max over a at fixed q on the retrograde ring.

## Useful lemmas (independently checkable)
- L1: S' = 2m r₊ − q², and S' ≤ 4m² − 2q², with equality iff a = q = 0 (Steps 1–2).
- L2 (identity I3): m³·M = Q²M₀ + (m² − Q)²M₁ + (m² − Q)QW + 16m³(m² − Q)Q², with M₀, M₁, W as above. Hence M ≥ 0 for r0 ≥ m, 0 ≤ Q ≤ m².
- L3: for P, D > 0, M ≥ 0 ⇔ 27λ²(4m² − 2Q) ≤ 4.
- L4 (identity I4): the decomposition of Z, giving the one-sided derivative at a = 0.

Candidate Lean steps (untested, not compiled):
1. `intro m a q r0 hm hbh hr hring`, then `set w := Real.sqrt (m^2-a^2-q^2)` and get `hww : w^2 = m^2-a^2-q^2` from `Real.sq_sqrt`. Derive `0 ≤ w`, `q^2 ≤ m^2`, `m < r0`.
2. Show `2*m*w ≤ 2*m^2 - q^2`. Both sides are ≥ 0 and (2mw)² ≤ (2m² − q²)². Use `pow_le_pow_left` / `abs_le_abs`, or `nlinarith [hww, sq_nonneg a, sq_nonneg q]`.
3. Get `hS : (m+w)^2 + a^2 = 2*m*(m+w) - q^2` by `nlinarith [hww]` (or `linear_combination hww`).
4. Get `hP : 0 < m*r0 - q^2` and `hD : 0 < r0*(3*m+r0) - 2*q^2` by `nlinarith`.
5. Key step: `0 ≤ 4*(m*r0-q^2)*(r0*(3*m+r0)-2*q^2)^2 - 27*(r0-m)^2*(3*m*r0-4*q^2)*(4*m^2-2*q^2)`. First prove `m^3 * M = …` by `ring`. Then prove each summand nonneg (`positivity` / `nlinarith` on the quartic factors). Finally divide by `m^3 > 0`.
6. Rewrite the goal: `div_le_div_iff`, cancel π (`Real.pi_pos`), and split cases on the sign of `3*m*r0 - 4*q^2`.

## Computational evidence
All scripts are stdlib only, exact `Fraction` arithmetic, in `/home/bendeguz/mitty/problems/kerr-newman-lyapunov-entropy-bound/attempts/solverB/`:
- `poly.py`: a small exact multivariate polynomial class.
- `verify_identities.py`: identities I1–I5 checked as exact polynomial identities; I3 also at 2000 random rational points. The full chain (S' identity, S' ≤ 4m² − 2q², 27λ²S' ≤ 4, equality case) is checked at 15717 random rational KN points with rational horizon and arbitrary r0 > r₊.
- `verify_geodesic_and_rings.py`: geodesic λ² = GKR exactly (2353 points plus RN). The sharp bound is checked exactly at retrograde (590) and prograde (1763) ring points, with irrational r₊ handled by exact squaring. Finite-difference one-sided derivatives at a = 0 are printed: retrograde > 0, prograde < 0, matching the closed form.
