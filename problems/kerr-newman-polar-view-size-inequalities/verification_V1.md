# Verification report V1 (ORCHESTRATOR §6.1 + §6.3), kerr-newman-polar-view-size-inequalities

Verifier: V1 (heavy tier), 2026-12-10. Inputs read: statement.md, lean/parent.target.json, attempts/solverC.md (+ attempts/solverC/), lean/verified/ (all 42 Target_/Mitty_ modules). Source: arXiv:1911.12368 e-print (shadow.tex), downloaded fresh from export.arxiv.org.

## 6.1 Statement fidelity: MATCHES

I compared the frozen Lean `statement` with shadow.tex.
- (2.33) XYZ: X = 3√3 M/R_sh, Y = R_sh/(√3 R_ph), Z = 2R_ph/(3R_+), each claimed ≥ 1. Lean: `3*√3*m / R_sh ≥ 1`, `R_sh/(√3*R_ph) ≥ 1`, `2*R_ph/(3*R_+) ≥ 1`. The directions and constants match.
- M = m: the KN metric in Sec. 4 is the class-one form with F = 1 − 2mr/ρ² + q²/ρ², so the ADM mass is m. This matches.
- (4.3): R_+ = √(r_+² + a²) with r_+ = m + √(m² − a² − q²). This appears verbatim in Lean.
- (4.5): the cubic r³ − 3mr² + (a² + 2q²)r + a²m appears verbatim. "Largest root" is encoded as p(r) = 0 together with ∀s, p(s) = 0 → s ≤ r. This is the literal meaning. Non-vacuity is the companion target `kerr-newman-polar-photon-root-exists`, which the ledger shows as `verified`. The prose proof (Step 1) also proves existence.
- (4.7): R_sh = √((6m r² − 4q² r − 2a² m)/(r − m)) appears verbatim. I checked independently that it agrees with (2.26), R_sh² = a² + η(r_ph), using the source's η in (4.4): the numerator of the difference factors as −p(r)·(r³ − 3mr² + 2q²r − a²r + a²m), and the remainder mod p is 0. I also checked that the numerator of ξ in (4.4) is −p(r), so the condition ξ = 0 (polar orbits) is exactly (4.5).
- R_ph = √(r_ph² + a²) is the source's Sec. 4.1 text verbatim.
- Domain: the source has (λ, σ) ∈ [0,1]². This is the set {a, q ≥ 0, a² + q² ≤ m²}, which includes the extremal case. Lean has 0 < m and a² + q² ≤ m² with a and q of either sign. Every quantity depends only on a² and q², so the two claims are equivalent.
- The Lean target omits the equality case, the monotonicity remark and θ₀ = π/2. The source does not claim any of these as part of the θ₀ = 0 inequality, so the omission is correct.

No drift found.

## 6.3 Adversarial review of attempts/solverC.md

**Identities.** I re-derived these independently in sympy, without reusing the solver's script: E11, E12, (2.1), (2.3), (2.4)/E3, (2.5)/E4, (2.6)/E5, the X bracket (E9/E10), the Y difference (E14), N (E6), the expansion of D (E7), and the lower-bound factorisation (E8), which gives 16 m r²(3m − r)(r − m)(r + 3m). All are exact.

**Sign and inequality steps.** I checked each one by hand.
- Step 1a uses the IVT and maximality to get r ≥ 2m. It uses p(2m) = m(3A + 4Q − 4m²) ≤ 0, which holds because 3A + 4Q = 3(A + Q) + Q ≤ 4m².
- Step 1b: for x > 3m, every term of p(x) is ≥ 0 and x²(x − 3m) > 0. Correct.
- Step 3: 8r² − 3mr − 9m² ≥ 17m² for r ≥ 2m. Correct.
- Step 5:
  - N ≥ 10m³ holds by monotonicity of f on [2m, ∞).
  - Squaring is legitimate because both sides are ≥ 0.
  - c(r) is a convex quadratic, so its maximum over [2m, 3m] is at an endpoint: max(−47m², −36m²) < 0.
  - Since c < 0 and 0 ≤ Q ≤ r(3m − r)/2, replacing Q by its upper bound in the linear term lowers D. Correct.
- Positivity:
  - The R_sh radicand is > 0 because 2mr − Q ≥ 3m² and r ± m > 0.
  - R_ph² ≥ 4m² and R_+² ≥ m².
  - So the Lean conventions sqrt(neg) = 0 and x/0 = 0 never apply.

**Numerical test.** I ran 20,000+ adversarial points at 40 digits with mpmath polyroots. They covered m ∈ [1e-3, 1e3], λ ∈ {1, 1 − 1e-12, 1e-6, uniform}, the σ edges, σ = √3/2, and near-Schwarzschild points. The minima of X − 1, Y − 1 and Z − 1 were all ≥ 0 (about 1e-18 near Schwarzschild). No counterexample was found.

**Kernel claim.**
- `mitty research show` reports status `verified`, fingerprint bd4ee9cf…, and axioms [Classical.choice, Quot.sound, propext].
- I replayed all 42 exported modules in a fresh process: plain `lean -o` in topological order, with the mitty/environment Mathlib on LEAN_PATH. All compiled with exit code 0.
- A separate check file stated the frozen statement myself, verbatim from parent.target.json, as an `example` proved by `Mitty_bd4ee9cf….result`. It type-checked. `#print axioms` gives [propext, Classical.choice, Quot.sound].
- A grep for sorry, `axiom`, native_decide, implemented_by and extern across the exports found nothing.

**Objections (all MINOR, none affects correctness):**
1. solverC.md, Summary/Verdict says "not machine-checked in Lean". This is stale relative to the ledger. The kernel proof in lean/verified is a separate lemma decomposition, not a transcription of solverC. The decomposition is sound, but solverC's prose is not itself what was kernel-checked. Severity: MINOR (documentation).
2. solverC.md, Step 6 (equality cases) is outside the frozen target and the source. It is correct (X = 1 ⇔ r = 3m and Q = 0; r = 3m ⇒ A = Q = 0), but it should not be reported as part of the verified result. Severity: MINOR.
3. Step 2, (E5): the sympy check needs the substitution s² = m² − A − Q. The identity is trivially correct by hand. Severity: none.
4. "Closed bounded nonempty set" in the non-vacuity remark: the root set is finite, so the argument is fine (and overkill). Severity: none.

## Verdict: CORRECT (confidence 97%)

The frozen Lean statement faithfully encodes the Feng–Lü KN θ₀ = 0 claim. The prose proof has no gaps: every identity re-derives exactly and every sign step is justified. The kernel proof replays in a fresh process against the exact frozen statement using only the standard axioms. The remaining 3% covers the physical modelling choices that the source itself makes (for example, that (4.7) is the physically correct polar shadow radius). Those choices are inherited faithfully and are not a proof issue.
