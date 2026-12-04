# Verification: myers-perry-single-spin-thermo-volumetric-inequality

Proof under review: `attempts/solverB.md` (Theorem A = frozen parent `b74b1a51…b5b9`; Theorem B = general D ≥ 6 threshold). The verifiers saw only the statement, frozen target, source TeX (V1) and the final proof, never the solving process. The orchestrator transcribed their reports, condensed below. Full transcripts are not committed.

## V1 — §6.1 fidelity + §6.3 (Claude Code verifier subagent, 2026-12-04)
**Verdict: CORRECT, confidence 97%. Fidelity: MATCHES.**
- Claim located at TeX lines 725–729 ("in any spacetime dimension, we did not find any violation"; "single-spin Myers–Perry black holes satisfy all inequalities in Eq. (IsoInequalities)") and Result 2 (lines 738–742, D ≥ 5). There is no restriction on a/r_+ or the ultraspinning regime, so a D = 6 witness refutes all three. The paper says V means thermodynamic V, "not V′" (lines 696–698). Eqs. (49)–(50) match the target symbol for symbol.
- R_PII ≥ R_RII ⇔ the left step, because both share the factor (𝒜/A)^{1/(D−2)} (R_RII at line 131), so eq. (51) is refuted too.
- Physical check: the CGKP form V = r_+A/(D−1) + 8πaJ/((D−1)(D−2)) with J = 2aM/(D−2) equals eq. (50) exactly. M is the standard MP mass. The counterexample is genuine and not caused by a typo in the paper.
- Minor: the T formula is not printed in the paper, so the target text over-attributes it ("the paper's T"). It was re-derived as Δ′(r_+)/(4π(r_+²+a²)) and is correct. The horizon argument uses the standard MP Δ (disclosed). x_D → 2.513 is heuristic (labelled).
- Checks: literal frozen formula at D=6, r=1, a=10 in exact rationals for several 𝒜 (B_L = 101, B_R = 2626); 101⁵ < 2626³, 101² < 26³, P_6(100) = −472000; rpow base positivity; B1 reduction over random rationals D=4..12; P_4, P_5; concavity, critical point (485/27 at D=6), sign pattern; factorisations D=6,7,9 expanded; bisection D=6..20 agrees; physicality for all a; no circularity.

## V3 — §6.3, mathematics focus (Claude Code verifier subagent, 2026-12-04)
**Verdict: CORRECT, confidence 97%. Fidelity of Theorem A to the frozen Lean expression: MATCHES.**
- Elaborated the frozen statement with `pp.numericTypes`: `r ^ 2`, `a ^ 2` are monoid powers; `r ^ ((D:ℝ)-5)`, `r ^ ((D:ℝ)-4)` and the 1/(D−3), 1/(D−1) exponents are `Real.rpow`; `/` and `*` associate as the proof assumes; the implication scopes over the conjunction.
- Wrote an independent full-tactic Lean proof of the exact frozen statement (`verification_compute/V3_T.lean`: witness ⟨6,1,10⟩, `Real.one_rpow`, `field_simp`, 15th power via `pow_le_pow_left₀`/`rpow_mul`, `norm_num`). It compiles in mitty/environment with no errors and no sorry. (`#print axioms` was not run; this is supplementary, not the §6.4 evidence.)
- Integer certificates, factorisations D=6,7,9 (as cubic identities, checked at 11 points), the B1 iff-chain (positivity of every base, strict monotonicity of t^q), exponent arithmetic; float test of the literal formula vs criterion x ≤ x_D for D=6..199 at 0.95/1.05·x_D, three r values: no mismatch. B3: p > c, f′(0) > 0, f″ < 0, explicit negative point, sign scan of 20000 points × D=6..199 agrees. B5 checked.
- Minor (outside the frozen target): the R_PII/R_RII equivalence relies on an R_RII form solver B did not check against the paper (V1 checked it against TeX line 131: holds); "violations lie in the ultraspinning regime" is quoted, not proved (spot-checked numerically D=6..199); the horizon uniqueness uses the MP form of Δ; the D→∞ limit is heuristic.

## V2 — §6.3, physics-input focus (Claude Code verifier subagent, 2026-12-04)
**Verdict: CORRECT, confidence 95%. Fidelity: MATCHES** (the source PDF was fetched separately and pdftotext'd. Eqs. (48)–(50), the claim on pp. 12–13 and the filter "(existence of horizon, T > 0, M > 0)" are quoted verbatim).
- Derived (80-digit Decimal, Jacobians/finite differences; `verification_compute/V2_phys2.py`): V = ∂M/∂P at fixed (S,J) from singly-spinning Kerr–AdS_D. For D=5,6,7,9 at (r_+,a) = (1,10), (0.7,1.3), V/eq.(50) − 1 ≈ 2·10⁻¹⁰ (l=10⁶) and 2·10⁻¹⁶ (l=10⁹). The flat limit of M equals eq.(49). The flat T from the first law equals ((D−3)r_+²+(D−5)a²)/(4πr_+(r_+²+a²)) to 20+ digits. Recalled, not derived: the AdS forms of M, J, S (GPP/CGKP conventions); the MP Δ and the absence of an extremality bound for D ≥ 6.
- Witness admissible: x = 100, T = 103/(404π), M = 101𝒜/(4π). Integer certificates, literal Lean expression at four 𝒜 values, B1–B4 re-derived; P_6(53) = 1431 > 0, P_6(54) = −1512 < 0 bracket x_6.
- Minor: the finite-l CGKP volume formula quoted in solverB is not confirmed at O(a²/l²) (only the l → ∞ limit is used, and that was confirmed). **Framing:** the witness is deep in the ultraspinning regime (x = 100 ≫ 3), where singly-spinning MP is believed dynamically unstable. The paper itself speculates that violators "have some type of instability", so the result refutes the explicit claim as written, and the write-up must say so plainly. The paper's own text identifies R_PII ≥ R_RII with the left step (eq. (46) and the surrounding text).

## §6.2 Novelty re-check (Claude Code lit-checker subagent, 2026-12-04)
**Verdict: NEW (med-high), close to an easy corollary.** Searched for P_D, the reduced inequality, the thresholds x_6 = 26+6√21, x_7 = 15, x_9 = 7, and any reported failure of the thermo-volumetric inequality or of R_PII ≥ R_RII for single-spin MP. Nothing was found. The inequality was introduced in arXiv:2609.14108 (still v1. Its only citer is 2612.00142, which does not address the claim). **Must be credited:** Altamirano–Kubizňák–Mann–Sherkatghanad arXiv:1401.2586, eqs. (3.11)–(3.12). For flat single-spin MP in d ≥ 6 they show V is unbounded at fixed M as a → ∞, which immediately implies a violation, although that paper states no mass–volume inequality. Full log in `novelty_check.md`.

## §6.4 Formal verification (frozen-target kernel check)
- The proof was submitted through `python -m mitty research verify` by solver A, whose proofs were written independently of the formalizer's planning chain. Restricted step language only. Candidates and evidence are in `attempts/solverA/`. All 7 frozen targets are **verified locally**, and these are the first accepted proofs in the default store `.mitty/research.sqlite3`:

| target | fingerprint | axioms | Mitty premises used |
|---|---|---|---|
| parent `myers-perry-single-spin-thermo-volumetric-inequality` | b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9 | propext, Classical.choice, Quot.sound | mass-base, volume-base, root-comparison |
| `myers-perry-mp6-integer-certificate` | 16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b | none | — |
| `myers-perry-mp6-root-comparison` | 5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7 | 3 standard | integer-certificate |
| `myers-perry-mp6-sum-of-squares` | 1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea | 3 standard | — |
| `myers-perry-mp6-volume-factor` | ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053 | 3 standard | sum-of-squares |
| `myers-perry-mp6-mass-base` | c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec | 3 standard | sum-of-squares |
| `myers-perry-mp6-volume-base` | 3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c | 3 standard | volume-factor |

- Orchestrator re-check: no candidate contains `sorry`/`admit`. The exported modules (`lean/verified/`, 7 `Mitty_*` + 7 `Target_*`) were replayed from source in a fresh directory with only the pinned Mathlib package paths. All 14 compile. `#check (Mitty_b74b…result : Target_b74b…goal)` succeeds and `#print axioms` gives `[propext, Classical.choice, Quot.sound]`. The printed goal is identical to the frozen statement.
- Environment: Lean 4.24.0, Mathlib pinned via `mitty/environment` (PhysLean not imported by these targets, so the math baseline applies).
- Scope: the kernel proves the frozen negation statement. The physical reading (horizon by parametrisation, 𝒜 over all positive reals, T formula) rests on the separate fidelity review (`lean/*.review.json`) and V1–V3.

## Summary
All §6 checks passed. The paper's claim (arXiv:2609.14108v1: single-spin Myers–Perry satisfies the thermo-volumetric inequality "in any spacetime dimension"; Result 2 for D ≥ 5) is **false**. The kernel-verified counterexample is D = 6, r_+ = 1, a = 10. A prose theorem (3/3 verifiers) gives the exact failure region x > x_D for every D ≥ 6. Every violation is in the ultraspinning regime, so this refutes the claim as written, not the paper's instability speculation. Credit Altamirano–Kubizňák–Mann–Sherkatghanad arXiv:1401.2586 (V unbounded at fixed M).
