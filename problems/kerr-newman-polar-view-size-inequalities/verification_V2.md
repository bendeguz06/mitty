# Verification report (V2, adversarial, heavy tier)

Target: `lean/parent.target.json` (rev 1). Proof: `attempts/solverC.md`.

## Statement fidelity: MATCHES
- I checked the source (arXiv:1911.12368v1, pdftotext of the PDF) for eqs. (4.5), (4.6), (4.7) and (4.8), the "[0,1]" domain sentence and the "formidable" remark. The cubic and the R_sh formula in the frozen `statement` match (4.5) and (4.7) verbatim. R_+ matches (4.3), and X, Y, Z match (2.33).
- Domain: λ,σ ∈ [0,1]² corresponds to a,q ≥ 0 with a²+q² ≤ m². Allowing both signs is harmless because only a² and q² appear. M = m.
- "Largest root" is encoded as a root together with maximality over all real roots. That is faithful. Non-vacuity is a separate companion target, and solverC's Step 1 also settles it: the roots of p form a nonempty set in [2m,3m], so it has a maximum.
- solverC attacks the frozen statement verbatim.

## Independent derivation (done before reading solverC's route in detail)
- p(2m) = −m(4m² − 3A − 4Q) ≤ 0, because 3A + 4Q ≤ 3(A+Q) + Q ≤ 4m².
- p(3m) = 2m(2A + 3Q) ≥ 0.
- By IVT, p has a root in [2m,3m], so maximality gives r ≥ 2m.
- For x > 3m, every term of x²(x−3m) + (A+2Q)x + Am is ≥ 0 and the first is > 0. So r ≤ 3m.
- Eliminating A via (r+m)A = r(3mr − r² − 2Q) turns X, Y, Z into rational functions of (r, Q) with Q ∈ [0, r(3m−r)/2]. The inequalities then follow as in the attempt.

## Line-by-line audit (exact sympy, `.venv/bin/python`, fresh script written by me)
- **(i) Step 1:** p(2m), p(3m), the IVT argument and maximality are all correct. Continuity of a polynomial and `intermediate_value_Icc` apply, and 2m < 3m because m > 0. The bound r ≤ 3m comes from p(r) = 0 alone, which is valid.
- **(ii) Elimination of a².** I re-derived and confirmed each identity exactly:
  - E1: p(r) = (r+m)A − r(3mr − r² − 2Q).
  - R_ph² = 2r(2mr − Q)/(r+m).
  - The R_sh radicand equals 4r²(2mr − Q)/((r+m)(r−m)), and (r+m)(6mr² − 4Qr − 2Am) = 4r²(2mr − Q) − 2m·p(r) as a polynomial identity.
  - s² = (r−m)(r² − 2mr − m² + Q)/(r+m).
  - (m+s)² + A = 2m(m+s) − Q. This uses s² = m² − A − Q, which is valid because the radicand is ≥ 0.
  - X: (27m² − R_sh²)(r²−m²) = 27m²r² − 27m⁴ − 8mr³ + 4Qr², which equals −[m(r−3m)(8r²−3mr−9m²) − 4Qr²]. Confirmed. Also 8r² − 3mr − 9m² ≥ 17m² on r ≥ 2m.
  - Y: R_sh² − 3R_ph² = 2r(2mr−Q)(3m−r)/((r−m)(r+m)). Confirmed.
  - 2mr − Q ≥ 3m² > 0 holds because Q ≤ m².
- **(iii) Squaring for Z.**
  - 4R_ph² − 9(2m² − Q) = N/(r+m), with N = 16mr² − 18m²r − 18m³ + Q(r+9m). Confirmed.
  - N ≥ f(2m) = 10m³ > 0, since f is increasing for r > 9m/16.
  - The right side 18m(r+m)s is ≥ 0, so both sides are nonnegative and the squaring is an equivalence.
  - (r+m)²s² = (r+m)(r−m)(r² − 2mr − m² + Q). Correct.
  - The expansion of D (E7) is confirmed exactly (difference = 0).
- **(iv) Final bound.**
  - c(r) = 4r² − 9mr − 45m² gives c(2m) = −47m² and c(3m) = −36m². c is convex, so c < 0 on [2m,3m].
  - Q ≤ r(3m−r)/2 follows from A ≥ 0 and r/(r+m) > 0.
  - Since 8mr·c < 0, the term is decreasing in Q, so replacing Q by its upper bound gives a valid lower bound.
  - The Q² term is dropped as ≥ 0.
  - The resulting bound 4m²r²(3m−r)(17r+33m) + 4mr²(3m−r)c(r) factors exactly as 16mr²(3m−r)(r−m)(r+3m) ≥ 0. Confirmed.
- **(v) Edge cases and Lean conventions.**
  - a = 0 (RN): A = 0 is allowed throughout, and the elimination formula still holds.
  - q = 0: fine.
  - Extremal (s = 0): fine. Squaring with v = 0 is trivial.
  - Schwarzschild: equality.
  - On the domain, every radicand is ≥ 0 (the R_sh radicand is strictly > 0) and every denominator is > 0, so sqrt(neg) = 0 and x/0 = 0 never trigger.
  - R_+² ≥ m² > 0, and R_ph² ≥ 4m².

## Adversarial numerics (mpmath, 50 digits, independent script)
- Coverage: 12,000 random points with m ∈ {1e−8, 1, 1e8}. λ was taken within 10^−30 of 1 or uniform. σ was 0, 1, within 10^−30 of 0 or 1, or uniform.
- Result: no failures. Every point had r/m ∈ [2,3].
- Extremal Kerr gives (X,Y,Z) = (1.07616, 1.06680, 1.23184), matching the paper.
- Extremal RN gives (1.29904, 1.15470, 1.33333).
- The point λ = σ = 1e−10 gives values 1 + O(1e−21).

## Issues found
1. MINOR (Step 5, "Equality in Z"): the attempt writes "since the bound above is ≤ D" as the reason D = 0 forces r = 3m. The logic is right: 0 ≤ bound ≤ D = 0. The wording is just compressed. This only affects the informational equality claims, not the target.
2. MINOR (Computational evidence): I did not rerun solverC's scripts. I verified every identity and inequality independently instead.

No FATAL issue or GAP found.

## Verdict: CORRECT
Confidence: 95%. Every identity was re-derived exactly in sympy. Every sign or inequality step is elementary, and I checked each one by hand. The statement matches the source text. High-precision numerics near every boundary show no counterexample. The remaining risk is only in a future Lean formalization (nlinarith hints), not in the mathematics.
