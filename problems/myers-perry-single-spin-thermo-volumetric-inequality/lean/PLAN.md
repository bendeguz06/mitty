# Formalization plan: myers-perry-single-spin-thermo-volumetric-inequality

Status: targets PROPOSED (revision 1), not frozen. A separate fidelity reviewer must approve
each fingerprint below before `research freeze`. Nothing here is verification evidence.

## Targets (revision 1) and proposed fingerprints

Computed with `.venv/bin/python -m mitty research fingerprint <file>` on 2026-12-04.

| file | id | fingerprint |
|---|---|---|
| parent.target.json | myers-perry-single-spin-thermo-volumetric-inequality | b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9 |
| certificate.target.json | myers-perry-mp6-integer-certificate | 16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b |
| root-comparison.target.json | myers-perry-mp6-root-comparison | 5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7 |
| sum-of-squares.target.json | myers-perry-mp6-sum-of-squares | 1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea |
| volume-factor.target.json | myers-perry-mp6-volume-factor | ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053 |
| mass-base.target.json | myers-perry-mp6-mass-base | c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec |
| volume-base.target.json | myers-perry-mp6-volume-base | 3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c |

All intermediates have `problem` = the parent id. Freeze the parent first, because `freeze` of an
intermediate requires the parent problem to be frozen already.

## Planned chain (restricted step language only)

Witness: D = 6, r_+ = 1, a = 10. All step lists are in `chain.steps.json`. Premise references there
are written `Mitty_<FP:id>.result`. Substitute the frozen fingerprint of `id`.

1. integer-certificate `(101:Nat) ^ 5 < 2626 ^ 3` (imports Init). Steps:
   `apply Nat.le_of_ble_eq_true`, `rfl`. Uses no axioms.
2. root-comparison `(101:ℝ) ^ ((3:ℕ):ℝ)⁻¹ < (2626:ℝ) ^ ((5:ℕ):ℝ)⁻¹`, 30 steps. It uses
   `Real.rpow_inv_lt_iff_of_pos`, `Real.rpow_natCast`, `Real.rpow_pow_comm`,
   `Real.lt_rpow_inv_iff_of_pos`, `Nat.cast_pow`, `Nat.cast_lt` and premise 1.
3. sum-of-squares `(1:ℝ)^2 + 10^2 = 101`, 16 steps. It pushes the expression into ℕ casts
   (`Nat.cast_pow`, `Nat.cast_one`, `Nat.cast_add`) and closes with `rfl`, which uses literal
   evaluation of Nat.
4. volume-factor `(1^2+10^2) * (1 + 10^2/((↑6-2)*1^2)) = 2626`, 38 steps. It uses premise 3,
   `Nat.cast_sub`, `Nat.cast_div_charZero` and `Nat.cast_mul`.
5. mass-base: for all 𝒜 > 0, 16π·M/((D−2)𝒜) = 101 at the witness, 45 steps. It uses premise 3,
   `Real.one_rpow`, `div_mul_eq_mul_div`, `mul_div_assoc'`, `mul_div_right_comm`, `div_self`,
   `one_mul` and `mul_comm`.
6. volume-base: for all 𝒜 > 0, (D−1)·V/𝒜 = 2626 at the witness, 54 steps. It uses premise 4 and
   the same algebra lemmas.
7. parent, 76 steps. The steps are: `apply Exists.intro 6`, `constructor`, `decide`,
   `apply Exists.intro 1`, `apply Exists.intro 10`. Positivity of r_+, T and M is closed with
   `div_pos`/`mul_pos`/`add_pos`/`pow_pos`/`sub_pos`/`Nat.cast_lt`/`Nat.ofNat_pos`/`Real.pi_pos`/
   `Real.rpow_pos_of_pos`. Then `apply Iff.mpr not_le`. The LHS is rewritten through
   `lt_of_eq_of_lt` + `congr`/`congrArg`, using premise 5 and the exponent
   `1/(↑6−3) = (↑3)⁻¹` (`one_div`, `Nat.cast_sub`). The RHS is rewritten through `lt_of_eq_of_lt'`,
   using premise 6 and the exponent `1/(↑6−1) = (↑5)⁻¹` (`one_div`, `Nat.cast_pred`). The proof
   closes with `exact` premise 2. Direct Mitty premises: 2, 5, 6.

Technique used throughout: "rewriting" with only `apply`. `apply Eq.trans` / `lt_of_eq_of_lt` /
`lt_of_eq_of_lt'` leaves the intermediate term as a metavariable. `apply congr` plus `rfl` or
`apply congrArg` descends into a subterm. Next, `apply <lemma>` rewrites by first-order
unification. Last, `Nat.cast_*` lemmas move numerals into ℕ, where `rfl`/`decide` evaluate.

## Pitfalls found (relevant to the solver and the orchestrator)

- `decide` cannot close a frozen goal directly. The goal is `Target_<fp>.goal`, a `def`, and
  instance search fails with "failed to synthesize Decidable Target_<fp>.goal". That is why the
  certificate uses `apply Nat.le_of_ble_eq_true` and then `rfl`. `decide` works on subgoals after
  `apply` or `constructor` has unfolded the goal.
- Steps must be ASCII. Names containing `₀` or `₂` (`mul_div_cancel_left₀`, `congrArg₂`,
  `lt_of_pow_lt_pow_left₀`) are rejected by `kernel.proof_body`. ASCII substitutes:
  `congr`/`congrArg`, `mul_div_right_comm` + `div_self` + `one_mul`.
- `(1:ℝ)` is `One.one`, not a cast. Use `Nat.one_lt_cast` and `Nat.cast_pred` instead of
  `Nat.cast_lt` and `Nat.cast_sub` when the numeral is 1. Numerals ≥ 2 unify with `Nat.cast n`
  (instance `instOfNatAtLeastTwo`).
- `verify` accepts a Mitty premise only if it appears in the context offer for that frozen target
  (limit 16). The solver's `context` query must surface the 1–3 premises each step list needs.

## Evidence that the chain elaborates (simulation only, not official evidence)

1. Single-file harness: frozen goals as `def`, proofs rendered by `mitty.kernel.proof_body`. All
   seven declarations compiled. Axioms: certificate none (`propext` when built under Mathlib);
   all others `[propext, Classical.choice, Quot.sound]`.
2. `scratch/replay_chain.py` replays the build path of `research.verify` without a database or
   freeze. It uses `research.build_target` with the real fingerprints, separate `Target_<fp>` and
   `Mitty_<fp>` modules, `kernel.lean` with the pinned package paths, and `kernel.audit`.
   Command, run from the repo root:

   ```
   .venv/bin/python problems/myers-perry-single-spin-thermo-volumetric-inequality/lean/scratch/replay_chain.py . problems/myers-perry-single-spin-thermo-volumetric-inequality/lean
   ```

   Output (2026-12-04, about 43 s):

   ```
   myers-perry-mp6-integer-certificate 16291f04… steps=2 axioms= [] mitty_deps= []
   myers-perry-mp6-root-comparison 5cad6290… steps=30 axioms= ['Classical.choice', 'Quot.sound', 'propext'] mitty_deps= [certificate]
   myers-perry-mp6-sum-of-squares 1861b63f… steps=16 axioms= ['Classical.choice', 'Quot.sound', 'propext'] mitty_deps= []
   myers-perry-mp6-volume-factor ac3ca326… steps=38 axioms= [...same...] mitty_deps= [sum-of-squares]
   myers-perry-mp6-mass-base c076d166… steps=45 axioms= [...same...] mitty_deps= [sum-of-squares]
   myers-perry-mp6-volume-base 3c33135d… steps=54 axioms= [...same...] mitty_deps= [volume-factor]
   myers-perry-single-spin-thermo-volumetric-inequality b74b1a51… steps=76 axioms= [...same...] mitty_deps= [volume-base, root-comparison, mass-base]
   ```

## Scratch sanity proof of the parent (full tactics, not evidence)

`scratch/Parent.lean` states the parent `statement` verbatim and proves it with
refine/norm_num/positivity/field_simp/rw. Command and output:

```
cd mitty/environment && lake env lean ../../problems/myers-perry-single-spin-thermo-volumetric-inequality/lean/scratch/Parent.lean
'parent_scratch' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The toolchain is Lean 4.24.0 (leanprover/lean4:v4.24.0), with Mathlib/PhysLean pinned by
`mitty/environment/lake-manifest.json`. The exit code was 0.

## Fidelity notes for the reviewer

- The parent is the NEGATION of the paper's claim and is instantiated at D ≥ 6. The claim says
  "any spacetime dimension", so one D refutes it.
- 𝒜_{D−2} is universally quantified over all positive reals. This is stronger than using the true
  unit-sphere area and avoids needing Mathlib's sphere volume.
- M > 0 sits inside the ∀ 𝒜 because M depends on 𝒜. T > 0 does not depend on 𝒜.
- "Existence of horizon" is not a separate Lean conjunct. It is carried by the paper's
  r_+-parametrisation: r_+ > 0 and μ ∝ M > 0, so for D ≥ 6 Δ(r) = r²+a²−μ r^{5−D} is strictly
  increasing and r_+ is its unique positive root. If the reviewer wants it explicit, add a
  conjunct in revision 2. That conjunct needs a short extra numeric chain.
- E is replaced by M (paper: E = M). V is the thermodynamic volume V = V'[1 + a²/((D−2)r_+²)],
  not V'.
- Real exponents use `Real.rpow` with D cast from ℕ. Squares are `Monoid.npow`. The bases are
  positive at the witness, so the junk values of rpow for negative bases play no role.
- The witness lies in the ultraspinning regime, where single-spin MP is dynamically unstable
  (lit_check). This refutes the claim as stated under the paper's own filter (horizon, M > 0,
  T > 0). It does not address the paper's instability speculation.
