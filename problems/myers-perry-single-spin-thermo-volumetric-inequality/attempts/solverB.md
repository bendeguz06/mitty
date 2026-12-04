# Attempt: complete rigorous disproof in prose (solver B)

## Summary (3 lines)
Attempted: a hand proof of the frozen parent target (fingerprint b74b1a51…b5b9), the negation of the paper's single-spin claim, plus a full characterisation of when the claim holds.
Proved: **Theorem A** (exactly the frozen statement, witness D=6, r=1, a=10, reduced to 101^5 < 2626^3). **Theorem B**: for every integer D ≥ 6 and all r_+>0, a∈ℝ, 𝒜>0, the left step of eq. (48) holds iff x=a²/r_+² ≤ x_D. Here x_D is the unique positive root of (1+x)^{2/(D−3)} = 1+x/(D−2), with x_6=26+6√21, x_7=15, x_9=7. The step holds for all x ≥ 0 when D=4,5, and the physicality conditions hold for every a when D ≥ 6.
Verdict: **FULL PROOF CLAIMED** (Theorem A = parent target; Theorem B is stronger). Both are conditional only on eqs. (49)–(50) as printed for the physics meaning, not for the formal statement. No [GAP] in the mathematics.

Context receipt: `mitty research context myers-perry-single-spin-thermo-volumetric-inequality b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9` succeeded (exit 0). The offer was `2d200d06c4fdc40abc7672fdb3d64798c81de77310f682f33fb5505ef876563e`, with imports `Mathlib.Analysis.SpecialFunctions.Pow.Real`, assumptions `[]`, and the goal identical to the frozen `statement`. Premises offered included `Real.monotoneOn_rpow_Ici_of_exponent_nonneg` and `Real.monotone_rpow_of_base_ge_one`.

## Statement as attacked (verbatim)

Frozen Lean statement (lean/parent.target.json, revision 1):

```
∃ D : ℕ, 6 ≤ D ∧ ∃ r a : ℝ, 0 < r ∧ 0 < (((D:ℝ) - 3) * r ^ 2 + ((D:ℝ) - 5) * a ^ 2) / (4 * Real.pi * r * (r ^ 2 + a ^ 2)) ∧ ∀ 𝒜 : ℝ, 0 < 𝒜 → 0 < 𝒜 * ((D:ℝ) - 2) / (16 * Real.pi) * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 5) ∧ ¬ ((16 * Real.pi * (𝒜 * ((D:ℝ) - 2) / (16 * Real.pi) * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 5)) / (((D:ℝ) - 2) * 𝒜)) ^ (1 / ((D:ℝ) - 3)) ≥ (((D:ℝ) - 1) * ((𝒜 * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 4)) * r / ((D:ℝ) - 1) * (1 + a ^ 2 / (((D:ℝ) - 2) * r ^ 2))) / 𝒜) ^ (1 / ((D:ℝ) - 1)))
```

In mathematical notation, write T(D,r,a) = ((D−3)r² + (D−5)a²) / (4π r (r²+a²)) and M(D,r,a,𝒜) = 𝒜(D−2)/(16π) · (r²+a²) · r^{D−5}. The claim is that there exist D ∈ ℕ with D ≥ 6 and r, a ∈ ℝ with r > 0 and T > 0 such that, for every 𝒜 > 0, both of the following hold:
- M > 0;
- NOT [ (16πM/((D−2)𝒜))^{1/(D−3)} ≥ ( (D−1) · [𝒜(r²+a²)r^{D−4} · r/(D−1) · (1 + a²/((D−2)r²))] / 𝒜 )^{1/(D−1)} ].

Real exponents are rpow. All bases below are strictly positive, so rpow is the ordinary positive real power with the usual laws.

Source claim being refuted (statement.md): for singly rotating asymptotically flat Myers–Perry black holes "in any spacetime dimension" (Result 2: D ≥ 5), the left step of eq. (48) holds, using M, V, A from eqs. (49)–(50).

## Argument

### Preliminaries: the real-power facts used (P1–P5)
For b > 0 and s, t ∈ ℝ, b^s := exp(s ln b). Then:
- (P1) b^s > 0.
- (P2) b^s · b^t = b^{s+t}.
- (P3) (b^s)^t = b^{st}.
- (P4) (bc)^s = b^s c^s for b, c > 0.
- (P5) 1^s = 1, and b^n (natural power) = b^{(n:ℝ)}.

Monotonicity (M1–M2):
- (M1) If q > 0, then t ↦ t^q is strictly increasing on (0,∞), since t^q = exp(q ln t) and both exp and ln are strictly increasing. So for u, v > 0: u ≥ v ⇔ u^q ≥ v^q. Taking q = 1/k gives the same for t ↦ t^{1/k}.
- (M2) For n ∈ ℕ, n ≥ 1, t ↦ t^n is strictly increasing on [0,∞). Indeed u^n − v^n = (u−v)·Σ_{i=0}^{n−1} u^i v^{n−1−i}, and the sum is > 0 when u > v ≥ 0.

### Theorem A (the frozen parent statement)
**Witness:** D = 6, r = 1, a = 10.

**(A0) D ≥ 6.** Trivial.

**(A1) r > 0.** 1 > 0.

**(A2) T > 0.** The cast gives (D:ℝ) = 6. The numerator is (6−3)·1² + (6−5)·10² = 3 + 100 = 103 > 0. The denominator is 4·π·1·(1² + 10²) = 404π > 0, since π > 0. A quotient of positive reals is positive, so T = 103/(404π) > 0.

**(A3) Fix any 𝒜 > 0. Then M > 0.** By (P5), r^{(D:ℝ)−5} = 1^{1} = 1. Hence
M = 𝒜 · 4/(16π) · 101 · 1 = 101𝒜/(4π).
This is > 0 because 𝒜 > 0 and π > 0.

**(A4) Value of the LHS base.**
B_L := 16π · M / ((6−2)·𝒜) = 16π · (101𝒜/(4π)) / (4𝒜) = (16·101·π·𝒜) / (16·π·𝒜) = 101.
The cancellation is legitimate because π ≠ 0 and 𝒜 ≠ 0. The exponent is 1/((D:ℝ)−3) = 1/3, so LHS = 101^{1/3}.

**(A5) Value of the RHS base.** By (P5), r^{(D:ℝ)−4} = 1^{2} = 1. Also r² = 1, a² = 100, and 1 + a²/((6−2)·1) = 1 + 100/4 = 26. Therefore
B_R := 5 · [ (𝒜 · 101 · 1) · 1 / 5 · 26 ] / 𝒜 = 5 · 101 · 26 · 𝒜 / (5𝒜) = 101 · 26 = 2626.
The factors 5 and 𝒜 cancel because they are nonzero. The exponent is 1/((D:ℝ)−1) = 1/5, so RHS = 2626^{1/5}.

**(A6) Failure of the inequality.** We must show ¬(101^{1/3} ≥ 2626^{1/5}). Set u := 101^{1/3} > 0 and v := 2626^{1/5} > 0 (by P1), and suppose for contradiction that u ≥ v.
- Since u ≥ v ≥ 0, (M2) with n = 15 gives u^{15} ≥ v^{15}.
- u^{15} = (u³)^5. By (P5) and (P3), u³ = (101^{1/3})^{(3:ℝ)} = 101^{(1/3)·3} = 101^1 = 101. So u^{15} = 101^5.
- In the same way, v^{15} = (v^5)^3 and v^5 = 2626^{(1/5)·5} = 2626. So v^{15} = 2626^3.
- So 101^5 ≥ 2626^3. Exact integer arithmetic gives:
  - 101^5 = 10 510 100 501;
  - 2626^3 = 2626² · 2626 = 6 895 876 · 2626 = 18 108 570 376.
- Since 10 510 100 501 < 18 108 570 376, this is a contradiction. Hence u < v, i.e. LHS < RHS, and the negated inequality holds.

(A3) and (A6) hold for every 𝒜 > 0, so Theorem A is proved. ∎

*Remark (a shorter integer certificate).* Because 2626 = 101·26, the same failure also follows from 101² < 26³ (10 201 < 17 576), via the reduction in Theorem B with x = 100, D = 6. The 15th-power route was kept because it mirrors the literal formal statement.

### Theorem B (general characterisation)
**Theorem B.** Let D ∈ ℕ with D ≥ 4, and let r_+ > 0, a ∈ ℝ, 𝒜 > 0. Put x := a²/r_+² ≥ 0. Let LHS and RHS be the two sides of the left step of eq. (48), with M from eq. (49) and V = V'[1 + a²/((D−2)r_+²)], V' = A r_+/(D−1), A = 𝒜(r_+²+a²)r_+^{D−4} from eq. (50). That is, exactly the expressions in the frozen statement, but with general D. Then:

(B1) LHS ≥ RHS ⇔ (1+x)^{2/(D−3)} ≥ 1 + x/(D−2) ⇔ P_D(x) := (D−2)^{D−3}(1+x)² − (D−2+x)^{D−3} ≥ 0.

(B2) For D = 4 and D = 5, the step holds for every x ≥ 0, in particular on the whole admissible range. For D = 4 this is the sub-extremal range x ≤ 1; the inequality holds for all x ≥ 0 regardless. Equality holds only at x = 0.

(B3) For D ≥ 6 there is a unique x_D > 0 with (1+x_D)^{2/(D−3)} = 1 + x_D/(D−2). Moreover:
- the step holds ⇔ x ≤ x_D (strictly for 0 < x < x_D, with equality at x ∈ {0, x_D});
- the step fails ⇔ x > x_D, i.e. ⇔ |a|/r_+ > √x_D.

(B4) Three thresholds have closed forms: x_6 = 26 + 6√21 ≈ 53.4955, x_7 = 15 and x_9 = 7.

(B5) For D ≥ 6, every (r_+ > 0, a ∈ ℝ) satisfies the paper's physicality filter:
- T > 0;
- M > 0 for every 𝒜 > 0;
- r_+ is the unique positive root of Δ(r) = r² + a² − μ r^{5−D} with μ = (r_+²+a²) r_+^{D−5}.

The horizon claim takes the single-spin Myers–Perry form of Δ as given; see the dependencies section.

Consequently the paper's claim fails for **every** D ≥ 6, on the nonempty open set {|a| > √x_D · r_+} of admissible parameters.

#### Proof of (B1)
Set d := D (real), so d − 1 > d − 2 > d − 3 ≥ 1 > 0.

*Step 1: LHS base.* With M = 𝒜(d−2)/(16π) · (r_+²+a²) · r_+^{d−5}:
B_L = 16πM/((d−2)𝒜) = (r_+²+a²) · r_+^{d−5}.
This cancels 16π ≠ 0, d−2 ≠ 0 and 𝒜 ≠ 0. Next, r_+² + a² = r_+²(1+x) because r_+ ≠ 0. By (P5) and (P2), r_+² · r_+^{d−5} = r_+^{2+(d−5)} = r_+^{d−3}. Hence **B_L = r_+^{d−3}(1+x) > 0**.

*Step 2: RHS base.* First, (r_+²+a²) r_+^{d−4} · r_+ = r_+^{d−1}(1+x), by (P2) and (P5): r_+² · r_+^{d−4} · r_+^1 = r_+^{d−1}. Also 1 + a²/((d−2)r_+²) = 1 + x/(d−2). Then
B_R = (d−1) · [𝒜 r_+^{d−1}(1+x) / (d−1) · (1 + x/(d−2))] / 𝒜 = r_+^{d−1}(1+x)(1+x/(d−2)) > 0.
This cancels d−1 ≠ 0 and 𝒜 ≠ 0.

*Step 3: take roots.* Using (P4), then (P3):
LHS = B_L^{1/(d−3)} = (r_+^{d−3})^{1/(d−3)} (1+x)^{1/(d−3)} = r_+ (1+x)^{1/(d−3)}.
In the same way, RHS = r_+ (1+x)^{1/(d−1)} (1+x/(d−2))^{1/(d−1)}.

*Step 4: compare.* Divide by r_+ > 0, which preserves the order:
LHS ≥ RHS ⇔ (1+x)^{1/(d−3)} ≥ (1+x)^{1/(d−1)} (1+x/(d−2))^{1/(d−1)}.
Both sides are positive. Apply (M1) with q = d−1 > 0, and use (P3), (P4), (P2):
⇔ (1+x)^{(d−1)/(d−3)} ≥ (1+x)(1+x/(d−2)).
Divide by 1+x > 0, using (1+x)^{(d−1)/(d−3) − 1} = (1+x)^{2/(d−3)} (P2):
⇔ (1+x)^{2/(d−3)} ≥ 1 + x/(d−2).
This is the first equivalence.

*Step 5: polynomial form.* Apply (M1) with q = d−3 > 0, which gives ((1+x)^{2/(d−3)})^{d−3} = (1+x)²:
⇔ (1+x)² ≥ (1+x/(d−2))^{d−3}.
Multiply by (d−2)^{d−3} > 0 and note (d−2)^{d−3}(1+x/(d−2))^{d−3} = (d−2+x)^{d−3}. This gives P_D(x) ≥ 0. ∎

#### Proof of (B2)
- **D = 4:** the criterion is (1+x)² ≥ 1 + x/2. This reads x² + (3/2)x ≥ 0, which is true for x ≥ 0, with equality only at x = 0. Equivalently P_4(x) = 2x² + 3x.
- **D = 5:** the criterion is (1+x)^1 ≥ 1 + x/3. This reads (2/3)x ≥ 0, which is true. Equivalently P_5(x) = 9(1+x)² − (3+x)² = 8x² + 12x ≥ 0. ∎

#### Proof of (B3) (existence and uniqueness of x_D; sign pattern)
Let D ≥ 6, p := 2/(D−3) and c := 1/(D−2). Since D − 3 ≥ 3, we have 0 < p ≤ 2/3 < 1, and c > 0. Define f(x) := (1+x)^p − 1 − cx on [0,∞). f is C^∞, with:
- f(0) = 0;
- f'(x) = p(1+x)^{p−1} − c;
- f''(x) = p(p−1)(1+x)^{p−2} < 0, since p > 0 and p − 1 < 0.

So f' is strictly decreasing on [0,∞), and f is strictly concave.

**f'(0) > 0.** We have f'(0) = p − c = 2/(D−3) − 1/(D−2) = (2(D−2) − (D−3)) / ((D−3)(D−2)) = (D−1)/((D−3)(D−2)) > 0.

**f' eventually negative.** Since p − 1 < 0, (1+x)^{p−1} → 0 as x → ∞, so f'(x) → −c < 0.

**Exactly one critical point.** f' is continuous and strictly decreasing, positive at 0 and negative for large x. By the intermediate value theorem it has exactly one zero x* > 0. Explicitly, (1+x*)^{p−1} = c/p, i.e. x* = (p/c)^{1/(1−p)} − 1. For D = 6: p/c = 8/3 and 1/(1−p) = 3, so x* = 512/27 − 1 = 485/27 ≈ 17.96. Also f' > 0 on [0, x*) and f' < 0 on (x*, ∞). Hence f is strictly increasing on [0, x*] and strictly decreasing on [x*, ∞).

**Sign on (0, x*].** f(x) > f(0) = 0 for 0 < x ≤ x*.

**f(x) → −∞.** For x ≥ 1 we have 1 + x ≤ 2x, so (1+x)^p ≤ (2x)^p = 2^p x^p ≤ 2x^p (since 2^p < 2), and
f(x) ≤ 2x^p − cx = x^p(2 − c x^{1−p}).
Since 1 − p > 0, c x^{1−p} → ∞, so f(x) → −∞. Concretely, f(X) < 0 for X := max(1, (3/c)^{1/(1−p)}): there c X^{1−p} ≥ 3, so f(X) ≤ −X^p < 0.

**Existence of x_D.** f is continuous on [x*, X], with f(x*) > 0 > f(X). By the intermediate value theorem there is x_D ∈ (x*, X) with f(x_D) = 0.

**Uniqueness.** f is strictly decreasing on [x*, ∞), so x_D is the only zero there. There is no zero in (0, x*], since f > 0 there. So x_D is the unique positive root. Strict monotonicity on [x*, ∞) also gives:
- f > 0 on (0, x_D);
- f(0) = f(x_D) = 0;
- f < 0 on (x_D, ∞).

**Conclusion.** Combined with (B1) (step ⇔ f(x) ≥ 0), the step holds ⇔ x ∈ [0, x_D], and it fails ⇔ x > x_D. ∎

*Non-obvious point flagged:* the "unique positive root" of (1+x)^{2/(D−3)} = 1 + x/(D−2) is unique only among x > 0. x = 0 is always a root, and the equation may have further roots with x < −1 in polynomial form. The argument above is confined to x ≥ 0, which is all that is needed.

#### Proof of (B4) (closed forms)
On x ≥ 0, both sides of f(x) = 0 rearranged are positive, so raising to the power D−3 (by M1) gives an equivalence:
f(x) = 0 ⇔ (1+x)² = (1+x/(D−2))^{D−3}.

**D = 6.** The equation is (1+x)² = (1+x/4)³. Put y = 1 + x ≥ 1, so 1 + x/4 = (y+3)/4. Then
64y² = (y+3)³ = y³ + 9y² + 27y + 27 ⇔ y³ − 55y² + 27y + 27 = 0 ⇔ (y−1)(y² − 54y − 27) = 0.
To check the factorisation, expand: y³ − 54y² − 27y − y² + 54y + 27 = y³ − 55y² + 27y + 27. The quadratic has roots y = 27 ± √(729+27) = 27 ± √756 = 27 ± 6√21 (√756 = √(36·21)). Since 6√21 > 6·4.5 = 27, the root 27 − 6√21 is < 0. So the only root with y > 1 is y = 27 + 6√21, i.e. **x_6 = 26 + 6√21 ≈ 53.495454**. The witness x = 100 > x_6 is consistent with Theorem A.

**D = 7.** The equation is (1+x)^{1/2} = 1 + x/5. Squaring (both sides ≥ 0) gives 25(1+x) = (5+x)², i.e. 25 + 25x = 25 + 10x + x², i.e. x(15 − x) = 0. The positive root is **x_7 = 15**. Check: √16 = 4 = 1 + 15/5.

**D = 9.** The equation is (1+x)^{1/3} = 1 + x/7. Cubing gives 343y = (y+6)³ with y = 1 + x, i.e. y³ + 18y² + 108y + 216 − 343y = y³ + 18y² − 235y + 216 = 0. This factors as (y−1)(y² + 19y − 216) = (y−1)(y−8)(y+27). Check: (y−8)(y+27) = y² + 19y − 216, and (y−1)(y² + 19y − 216) = y³ + 18y² − 235y + 216. The only root with y > 1 is y = 8, so **x_9 = 7**. Check: 8^{1/3} = 2 = 1 + 7/7. ∎

(D = 8 gives the quintic (1+x)² = (1+x/6)^5, and no closed form is claimed. Numerically x_8 ≈ 9.178146.)

#### Proof of (B5) (physicality for D ≥ 6, all a)
- **T > 0.** The numerator is (D−3)r_+² + (D−5)a² ≥ 3r_+² + a² ≥ 3r_+² > 0, using D − 3 ≥ 3 and D − 5 ≥ 1. The denominator is 4π r_+ (r_+² + a²) > 0. The quotient is positive.
- **M > 0.** M = 𝒜(D−2)/(16π) · (r_+²+a²) · r_+^{D−5}, which is a product of positive factors (P1, 𝒜 > 0, D − 2 > 0, π > 0).
- **Horizon.** Take Δ(r) = r² + a² − μ r^{5−D}, with μ := (r_+²+a²) r_+^{D−5} > 0.
  - By (P2), Δ(r_+) = r_+² + a² − (r_+²+a²) r_+^{(D−5)+(5−D)} = 0.
  - For D ≥ 6 the exponent 5 − D ≤ −1 < 0, so r ↦ r^{5−D} is strictly decreasing on (0,∞), and r ↦ −μ r^{5−D} is strictly increasing. Since r ↦ r² is also strictly increasing, Δ is strictly increasing on (0,∞).
  - So r_+ is its only positive zero. It is therefore the unique, and hence the outer, event horizon for every a ∈ ℝ, including all |a| > √x_D r_+.
- **Consistency check of the paper's T.** Δ'(r) = 2r − (5−D)μ r^{4−D}. At r_+, (D−5)μ r_+^{4−D} = (D−5)(r_+²+a²)/r_+, so
  Δ'(r_+) = ((D−3)r_+² + (D−5)a²)/r_+.
  The standard surface-gravity formula T = Δ'(r_+)/(4π(r_+²+a²)) then reproduces the paper's T exactly. ∎

### Dependencies on the paper's formulas (eqs. (49)–(50)), and honest scope
1. **Theorem A is a pure real-analysis statement** about the frozen formula, so it depends on nothing physical. Its relevance as a refutation depends on the frozen formula faithfully transcribing eqs. (49)–(50). I compared it against the verbatim quotes in lit_check.md and statement.md: E→M from (49), V = V'[1 + a²/((D−2)r_+²)], V' = A r_+/(D−1), A = 𝒜(r_+²+a²)r_+^{D−4}. They match symbol by symbol.
2. **Theorem B (B1)–(B4)** likewise use only these formulas. Whether the formulas are the *correct* Myers–Perry mass and thermodynamic volume is a separate physics question. I did not re-derive them. compute/report.md says volume_check.py re-derived V = ∂M/∂P|_{P→0} from singly-spinning Kerr–AdS_D thermodynamics, and lit_check.md notes agreement with the CGKP (2011) volume r_+A/(D−1)[1 + (1+r_+²/l²)a²/((D−2)r_+²)] at l → ∞. As a remark only: at l → ∞ that expression is literally eq. (50), so I see no reason to doubt the formulas. Even if the formulas were wrong, the refutation would stand as "the paper's claim is false for the paper's own formulas".
3. **(B5) horizon** relies on the standard single-spin MP metric function Δ = r² + a² − μ r^{5−D} (Myers–Perry 1986). This is physics input, not proved here, and is not part of the frozen Lean statement (encoding note (iv)). T and M positivity are proved outright from the paper's formulas.
4. **Not addressed:**
   - the right step of eq. (48) (RII), which the computer notes is Bernoulli and holds;
   - Result 2's ordering R_PII ≥ R_RII. Assume the standard CGKP form R_RII = ((D−1)V/𝒜)^{1/(D−1)} (𝒜/A)^{1/(D−2)}; I did not check this form against the paper's text. Combined with the paper's R_PII (label `35`), R_PII/R_RII = LHS/RHS, so R_PII ≥ R_RII ⇔ left step. Under that assumption, eq. (51) also fails for x > x_D.
   - dynamical (ultraspinning) stability of the witnesses. compute/report.md says all violations lie in the ultraspinning regime x > (D−3)/(D−5); I did not prove this. The paper's filter (horizon, M>0, T>0) does not exclude them.
5. **Heuristic only (not proved):** as D → ∞, x_D → the positive root of 2 ln(1+x) = x (≈ 2.513). This follows from (1+x)^{2/(D−3)} ≈ 1 + 2 ln(1+x)/D.

## What was actually proved (precise)
- **Theorem A.** The frozen parent statement, with witness D = 6, r = 1, a = 10, for all 𝒜 > 0. The certificate is 101^5 = 10 510 100 501 < 18 108 570 376 = 2626^3.
- **Theorem B.** For integer D ≥ 4, r_+ > 0, a ∈ ℝ and 𝒜 > 0, with the paper's eqs. (49)–(50):
  - left step of (48) ⇔ (1+x)^{2/(D−3)} ≥ 1 + x/(D−2) ⇔ P_D(x) ≥ 0;
  - for D ∈ {4, 5} the step always holds;
  - for D ≥ 6 the step holds iff x ≤ x_D, where x_D is the unique positive root, with x_D > x* = (p/c)^{1/(1−p)} − 1;
  - x_6 = 26 + 6√21, x_7 = 15, x_9 = 7;
  - for D ≥ 6, T > 0 and M > 0 for all a, and r_+ is the unique root of the standard Δ.

## What blocks the rest
Nothing in scope. The only non-mathematical inputs are the physical correctness of eqs. (49)–(50) and the MP form of Δ (dependencies 2–3 above). Both are cross-checked by others in the record and are not required for the formal target.

## Useful lemmas (independently checkable, with proofs)
- **L1 (root extraction).** For r > 0, k > 0 and B > 0: (r^k B)^{1/k} = r B^{1/k}. Proof: (P4) then (P3).
- **L2 (power comparison).** For u, v > 0 and integers m, n ≥ 1: u^{1/m} < v^{1/n} ⇔ u^n < v^m. Proof: raise to the power mn using (M1), and use (P3).
- **L3 (reduction).** Left step ⇔ (1+x)^{2/(D−3)} ≥ 1 + x/(D−2), for D ≥ 4. See (B1).
- **L4 (concave threshold).** For 0 < p < 1 and 0 < c < p, f(x) = (1+x)^p − 1 − cx has exactly one positive zero, and f changes sign from + to − there. See (B3); this only uses f'(0) = p − c > 0.
- **L5 (polynomial criterion).** For rational x, the verdict is decided exactly by the sign of P_D(x) = (D−2)^{D−3}(1+x)² − (D−2+x)^{D−3}. For example, P_6(100) = 64·10201 − 104³ = 652 864 − 1 124 864 = −472 000 < 0.

## Computational evidence
- `problems/myers-perry-single-spin-thermo-volumetric-inequality/compute/solverB_check.py` (stdlib only: fractions, decimal), with output in `compute/solverB_check_output.txt`. It checks:
  - 101^5 and 2626^3, 101² and 26³, and P_6(100) = −472000;
  - the factorisations for D = 6, 7, 9 (polynomial identities, checked at 20 integer points, which exceeds the degree);
  - the literal base reductions B_L = r^{D−3}(1+x) and B_R = r^{D−1}(1+x)(1+x/(D−2)), with exact rationals at sample points for D = 6..11;
  - x* and x_D for D = 6..20 by 60-digit bisection.
- The bisection reproduces x_6 = 53.4954541697350… = 26 + 6√21, x_7 = 15, x_8 ≈ 9.17815, x_9 = 7, x_10 ≈ 5.88087, x_11 ≈ 5.20398, x_12 ≈ 4.75182 and x_20 ≈ 3.46400. In every case x_D > x*.
