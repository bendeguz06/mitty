# Attempt: Solver C — invert the cubic (photon radius r as the parameter), then one squaring and a bound linear in q^2

## Summary (3 lines)
Attempted: all three Feng–Lü inequalities X>=1, Y>=1, Z>=1 for the polar (theta_0 = 0) Kerr–Newman view, exactly as frozen (general m>0, a and q of either sign, extremal case included). Route: use the cubic to eliminate a^2 in favour of r = r_ph. Every size then becomes a rational function of (r, q^2), and r lies in [2m, 3m].
Proved: X>=1 and Y>=1 reduce to r<=3m. Z>=1 reduces, after one justified squaring, to a quadratic in Q = q^2 that is bounded below by 16 m r^2 (3m-r)(r+3m)(r-m) >= 0. Equality holds in each of X, Y, Z iff a = q = 0. All identities were checked in exact sympy and all inequalities on about 1.03M adversarial points.
Verdict: FULL PROOF CLAIMED (prose; not machine-checked in Lean).

## Context receipt
`.venv/bin/python -m mitty research context kerr-newman-polar-view-size-inequalities bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883 --limit 8` succeeded:
- fingerprint `bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883`, offer `c57ffec157bd27872f397aed071f43cfa475a730e7073f3e54a36f6d60afea60`, revision 1;
- imports: `Mathlib.Analysis.SpecialFunctions.Pow.Real`; assumptions: none;
- the goal is identical to the frozen `statement` below;
- 8 bounded premises were returned. The only relevant one is `Mitty_0c7c9125…`: `(m + sqrt(m^2-a^2-q^2))^2 + a^2 <= 4m^2 - 2q^2`. It is **not used**: it is too weak for Z (at extremal Kerr it would require 93.3 >= 122.9). The others (Hod period, Lyapunov, Myers–Perry) are unrelated.

## Statement as attacked (verbatim, frozen target)
```
∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → (∀ s : ℝ, s ^ 3 - 3 * m * s ^ 2 + (a ^ 2 + 2 * q ^ 2) * s + a ^ 2 * m = 0 → s ≤ r) → 3 * Real.sqrt 3 * m / Real.sqrt ((6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m) / (r - m)) ≥ 1 ∧ Real.sqrt ((6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m) / (r - m)) / (Real.sqrt 3 * Real.sqrt (r ^ 2 + a ^ 2)) ≥ 1 ∧ 2 * Real.sqrt (r ^ 2 + a ^ 2) / (3 * Real.sqrt ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)) ≥ 1
```
That is: X = 3√3 m / R_sh ≥ 1, Y = R_sh/(√3 R_ph) ≥ 1, Z = 2R_ph/(3R_+) ≥ 1, where
R_sh = √((6mr² − 4q²r − 2a²m)/(r − m)), R_ph = √(r² + a²), R_+ = √((m + √(m² − a² − q²))² + a²),
and r is the largest real root of p(x) = x³ − 3mx² + (a² + 2q²)x + a²m.

## Argument

**Notation.** A := a² ≥ 0, Q := q² ≥ 0, s := √(m² − A − Q). By hypothesis m² − A − Q ≥ 0, so s ≥ 0 and s² = m² − A − Q. Also Q ≤ A + Q ≤ m² and A ≤ m². Write p(x) = x³ − 3mx² + (A+2Q)x + Am. The hypotheses give p(r) = 0 and (∀x, p(x) = 0 ⇒ x ≤ r). Only even powers of a and q occur, so their signs play no role.

### Step 1: 2m ≤ r ≤ 3m.
(1a) Exact identities: p(2m) = m(3A + 4Q − 4m²) (E11) and p(3m) = m(4A + 6Q) (E12).
Since 3A + 4Q = 3(A+Q) + Q ≤ 3m² + m² = 4m² and m > 0, we get p(2m) ≤ 0. Since A, Q ≥ 0, we get p(3m) ≥ 0. p is a polynomial, hence continuous on [2m, 3m]. By the intermediate value theorem there is x₀ ∈ [2m, 3m] with p(x₀) = 0. By maximality, r ≥ x₀ ≥ 2m.
(1b) For x > 3m: p(x) = x²(x − 3m) + (A+2Q)x + Am (E13). Here x²(x−3m) > 0, (A+2Q)x ≥ 0 and Am ≥ 0, so p(x) > 0. Since p(r) = 0, r ≤ 3m.
Consequences used below: r − m ≥ m > 0, r + m > 0, r > 0, and
2mr − Q ≥ 4m² − m² = 3m² > 0.

### Step 2: eliminate A using the cubic.
(E1) p(r) = (r+m)A − r(3mr − r² − 2Q). Since p(r) = 0 and r + m > 0:
  A = r(3mr − r² − 2Q)/(r + m). (2.1)
Two consequences:
- A ≥ 0 and r/(r+m) > 0 give 3mr − r² − 2Q ≥ 0, i.e. **Q ≤ r(3m − r)/2**. (2.2)
- Substituting (2.1):
  - (E2) R_ph² = r² + A = 2r(2mr − Q)/(r + m). (2.3)
  - (E3) 6mr² − 4Qr − 2Am = 4r²(2mr − Q)/(r + m). Hence the R_sh radicand is
    R_sh² := (6mr² − 4Qr − 2Am)/(r − m) = 4r²(2mr − Q)/((r+m)(r−m)) > 0. (2.4)
  - (E4) s² = m² − A − Q = (r − m)(r² − 2mr − m² + Q)/(r + m). (2.5)
  - (E5) Using s² = m² − A − Q: (m + s)² + A = 2m(m + s) − Q. (2.6)

**Positivity of all denominators.**
- By (2.4), R_sh = √(R_sh²) > 0.
- R_ph² = r² + A ≥ 4m² > 0, so √3·R_ph > 0.
- R_+² = (m+s)² + A ≥ m² > 0, so 3R_+ > 0.
So every radicand in the statement is positive, every denominator is strictly positive, and Lean's conventions √(neg) = 0 and x/0 = 0 never apply. For nonnegative u and v, √u ≤ √v ⇔ u ≤ v. Therefore each of X ≥ 1, Y ≥ 1, Z ≥ 1 is equivalent to the corresponding inequality between squares, as follows.

### Step 3: X ≥ 1.
Because R_sh > 0: X ≥ 1 ⇔ 3√3·m ≥ R_sh ⇔ 27m² ≥ R_sh², since both sides are ≥ 0 and (3√3m)² = 27m².
Multiply by (r+m)(r−m) > 0 and use (2.4): this is ⇔ 27m²(r² − m²) − 4r²(2mr − Q) ≥ 0.
By (E10) and (E9), 27m²(r² − m²) − 4r²(2mr − Q) = −[ m(r − 3m)(8r² − 3mr − 9m²) − 4Qr² ].
For r ≥ 2m: 8r² − 3mr − 9m² = r(8r − 3m) − 9m² ≥ 2m·13m − 9m² = 17m² > 0. With r − 3m ≤ 0 (Step 1) and m > 0, this gives m(r−3m)(8r²−3mr−9m²) ≤ 0. Also −4Qr² ≤ 0. So the bracket is ≤ 0 and X ≥ 1. ∎
Equality X = 1 holds iff both nonpositive terms vanish, i.e. r = 3m and Qr² = 0 (so Q = 0).

### Step 4: Y ≥ 1.
Because √3·R_ph > 0: Y ≥ 1 ⇔ R_sh ≥ √3·R_ph ⇔ R_sh² ≥ 3R_ph², since both sides are ≥ 0.
By (2.3), (2.4) and (E14):
  R_sh² − 3R_ph² = 2r(2mr − Q)(3m − r) / ((r+m)(r−m)).
Every factor is ≥ 0: r > 0, 2mr − Q > 0, 3m − r ≥ 0, r ± m > 0. So Y ≥ 1. ∎
Equality Y = 1 holds iff r = 3m.

### Step 5: Z ≥ 1.
Because 3R_+ > 0: Z ≥ 1 ⇔ 2R_ph ≥ 3R_+ ⇔ 4R_ph² ≥ 9R_+², since both sides are ≥ 0.
By (2.6), 9R_+² = 9(2m² − Q) + 18ms. So Z ≥ 1 ⇔ 4R_ph² − 9(2m² − Q) ≥ 18ms.
By (2.3) and (E6), 4R_ph² − 9(2m² − Q) = N/(r + m), where
  N := 16mr² − 18m²r − 18m³ + Q(r + 9m).
Since r + m > 0: Z ≥ 1 ⇔ N ≥ 18m(r + m)s. (5.1)

*N > 0.* Let f(r) = 16mr² − 18m²r − 18m³. Then f′(r) = 32mr − 18m² > 0 for r ≥ 2m, so f(r) ≥ f(2m) = 10m³ > 0. Also Q(r + 9m) ≥ 0. Hence N ≥ 10m³ > 0.

*Squaring.* Both sides of (5.1) are ≥ 0 (N > 0, and m, r+m, s ≥ 0). For u, v ≥ 0, u ≥ v ⇔ u² ≥ v². By (2.5), (r+m)²s² = (r+m)(r−m)(r² − 2mr − m² + Q). Therefore
  Z ≥ 1 ⇔ D := N² − 324m²(r+m)(r−m)(r² − 2mr − m² + Q) ≥ 0.
Exact expansion (E7):
  D = 4m²r²(3m − r)(17r + 33m) + 8mrQ·c(r) + Q²(r + 9m)², with c(r) := 4r² − 9mr − 45m².

*c(r) < 0 on [2m, 3m].* c is a convex quadratic, so on an interval its maximum is attained at an endpoint. c(2m) = −47m² and c(3m) = −36m², so c(r) ≤ −36m² < 0.

*Lower bound.* We have Q²(r+9m)² ≥ 0. Also 8mr > 0, c(r) < 0 and 0 ≤ Q ≤ r(3m − r)/2 by (2.2), so 8mrQ·c(r) ≥ 8mr·(r(3m−r)/2)·c(r) = 4mr²(3m − r)c(r). Hence
  D ≥ 4m²r²(3m − r)(17r + 33m) + 4mr²(3m − r)c(r) = 16 m r² (3m − r)(r + 3m)(r − m) (E8).
Each factor on the right is ≥ 0 by Step 1 (m > 0, r > 0, 3m − r ≥ 0, r + 3m > 0, r − m > 0). So D ≥ 0 and Z ≥ 1. ∎

*Equality in Z.* Z = 1 ⇔ 2R_ph = 3R_+ ⇔ N = 18m(r+m)s (both sides ≥ 0) ⇔ D = 0. D = 0 forces 16mr²(3m−r)(r+3m)(r−m) = 0. Since the bound above is ≤ D, this means r = 3m.

### Step 6: equality cases (informational).
- If r = 3m, then p(3m) = m(4A + 6Q) = 0, so A = Q = 0.
- Conversely, if a = q = 0 then p(x) = x²(x − 3m), whose largest root is r = 3m. Then R_sh² = 6m·9m²/(2m) = 27m², R_ph² = 9m² and R_+² = 4m², so X = Y = Z = 1.
- Combining with Steps 3–5:
  - X = 1 ⇔ (r = 3m and Q = 0) ⇔ a = q = 0;
  - Y = 1 ⇔ r = 3m ⇔ a = q = 0;
  - Z = 1 ⇒ r = 3m ⇒ a = q = 0, and Z = 1 at a = q = 0.

So **each of X, Y, Z equals 1 iff a = q = 0 (Schwarzschild); otherwise all three are strictly greater than 1.**

No [GAP] markers: every step is an exact identity (sympy-verified) or an elementary sign argument written out above.

## What was actually proved (precise)
The frozen statement in full: for all real m, a, q, r with m > 0, a² + q² ≤ m², p(r) = 0 and r ≥ every real root of p, the literal expressions satisfy X ≥ 1, Y ≥ 1, Z ≥ 1. Additionally, each equality holds iff a = q = 0 (not part of the frozen target).
The non-vacuity of the hypotheses (a largest root exists) also follows from Step 1a: p has a root in [2m, 3m], and every root is ≤ 3m by 1b. This is a closed bounded nonempty set, so it has a maximum. It is not needed for the target.

## What blocks the rest
Nothing for the frozen target. Not attempted: the monotonicity variant (M) and the equatorial θ₀ = π/2 case.

## Useful lemmas / candidate Lean steps (independently checkable)
1. `ge_2m`: p(r) = 0 ∧ maximality ⇒ 2m ≤ r. Proof: IVT on [2m, 3m] via p(2m) ≤ 0 ≤ p(3m) (`intermediate_value_Icc`), then maximality.
2. `le_3m`: p(r) = 0 ⇒ r ≤ 3m (by contradiction, using p(x) = x²(x−3m) + (A+2Q)x + Am > 0; `nlinarith`).
3. `A_eq`: (r+m)·a² = r(3mr − r² − 2q²); and `Q_le`: 2q² ≤ r(3m − r) (from a² ≥ 0 and r > 0).
4. `rsh_sq`: (r+m)(6mr² − 4q²r − 2a²m) = 4r²(2mr − q²) − 2m·p(r) (E3b), so the radicand equals 4r²(2mr−q²)/((r+m)(r−m)) > 0.
5. X: m(r−3m)(8r²−3mr−9m²) − 4q²r² ≤ 0. Y: (3m − r) ≥ 0 after clearing denominators.
6. Z: N > 0, (r+m)s² = (r−m)(r² − 2mr − m² + q²), and D ≥ 16mr²(3m−r)(r+3m)(r−m) ≥ 0. The last is a polynomial inequality given Q ∈ [0, r(3m−r)/2] and r ∈ [2m, 3m]. In Lean, nlinarith with hints (3m−r)·(r−m)·r²·m ≥ 0 and Q·(r(3m−r) − 2Q) ≥ 0 should close it. Then use `Real.sqrt_le_sqrt`, `Real.le_sqrt`, `div` lemmas to remove roots (`abs_le_of_sq_le` style for 18m(r+m)s ≤ N).

## Computational evidence
- `problems/kerr-newman-polar-view-size-inequalities/attempts/solverC/identities.py`: exact sympy verification of identities E1–E14 with general m (all print OK).
- `problems/kerr-newman-polar-view-size-inequalities/attempts/solverC/grid.py`: 1,030,041 points with m ∈ {1, 0.37, 5}. They cover a 401×401 (λ, σ) grid with both signs of (a, q), 2001 points on the extremal circle, 2001 points each on the edges a = 0 and q = 0, 20000 random points, near-Schwarzschild points, and Schwarzschild itself. The script computes the largest root (numpy plus Newton polishing) and checks r ∈ [2m, 3m], (2.2), c(r) < 0, N > 0, (5.1), and literal X, Y, Z ≥ 1. There are 0 failures and min X = Y = Z = 1, attained at Schwarzschild. The extremal Kerr value (X, Y, Z) = (1.07616, 1.06680, 1.23184) matches Feng–Lü Sec. 3.1; extremal RN gives (1.29904, 1.15470, 1.33333).
