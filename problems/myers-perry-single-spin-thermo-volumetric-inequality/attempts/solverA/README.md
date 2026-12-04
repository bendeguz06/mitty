# Attempt: kernel-verified restricted-language proofs (solver A)

## Summary
Proved all 7 frozen targets (6 intermediates and the parent negation) with the restricted step language. Only `intro`, `apply`, `exact` with named terms, `constructor`, `decide` and `rfl` were used, with no tactics like simp, norm_num or ring.
All 7 passed `mitty research verify` and were exported to `../../lean/verified/`.
Verdict: FULL PROOF CLAIMED (kernel-verified). The parent negation holds at D=6, r_+=1, a=10, for every 𝒜 > 0.

## Statement as attacked
The frozen parent statement `b74b1a51...` (lean/parent.target.json), unchanged: there exist D ≥ 6, r > 0 and a with T > 0 such that for all 𝒜 > 0, M > 0 and NOT(LHS ≥ RHS) for the left step of eq. (48). No targets were edited.

## Results
| target id | fingerprint | verified | axioms | premises used | evidence |
|---|---|---|---|---|---|
| myers-perry-mp6-integer-certificate | 16291f04... | yes | none | none | certificate.verify.json |
| myers-perry-mp6-sum-of-squares | 1861b63f... | yes | propext, Classical.choice, Quot.sound | none | sum-of-squares.verify.json |
| myers-perry-mp6-volume-factor | ac3ca326... | yes | same 3 | sum-of-squares | volume-factor.verify.json |
| myers-perry-mp6-mass-base | c076d166... | yes | same 3 | sum-of-squares | mass-base.verify.json |
| myers-perry-mp6-volume-base | 3c33135d... | yes | same 3 | volume-factor | volume-base.verify.json |
| myers-perry-mp6-root-comparison | 5cad6290... | yes | same 3 | integer-certificate | root-comparison.verify.json |
| myers-perry-single-spin-thermo-volumetric-inequality (parent) | b74b1a51... | yes | same 3 | mass-base, volume-base, root-comparison | parent.verify.json |

For each target, `<name>.context.json` is the context receipt (its `offer` is used in the candidate), `<name>.candidate.json` holds the submitted steps, and `<name>.verify.json` is the evidence. No verification failed, so there are no failure diagnostics.

## Proof outline
- **certificate:** `exact Nat.le_of_ble_eq_true rfl`. The kernel evaluates the GMP `Nat.ble`. `decide` fails here because the goal is a def with no Decidable instance.
- **Real numeral identities:** move casts by hand with `Nat.cast_add`, `Nat.cast_mul`, `Nat.cast_pow` and `Nat.cast_one`. Then close with `rfl`, which reduces `Nat.cast (literal arithmetic)` to the numeral through `instOfNat`.
- **Rewriting under binders:** `apply Eq.trans` creates a metavariable middle term. Then `apply congrArg` rewrites the last argument, and `apply congrFun` followed by `apply congrArg` rewrites the first argument.
- **mass-base / volume-base:** `div_eq_of_eq_mul`, then cancel with `mul_div_assoc`, `mul_comm`, `div_self` and `mul_one`. `Real.one_rpow` handles 1^(D-5) and 1^(D-4).
- **root-comparison:** `Real.lt_rpow_inv_iff_of_pos`, then `Real.rpow_mul` twice to reach (101^5)^(1/3), then `Real.rpow_inv_lt_iff_of_pos`, then `Real.rpow_natCast` and `Nat.cast_lt`, finishing with the certificate.
- **parent:** witnesses 6, 1, 10. Positivity uses `div_pos`, `mul_pos`, `add_pos`, `pow_pos`, `Nat.ofNat_pos`, `Real.pi_pos` and `Real.rpow_pos_of_pos`. The violation goes `not_le_of_gt`, then `lt_of_eq_of_lt` with `congr` (mass-base, and 1/(6-3) = 3⁻¹ via `one_div`, `sub_eq_of_eq_add` and `Nat.cast_add 3 3`). After that come root-comparison and `lt_of_lt_of_eq`, with `congr` again (volume-base, and 1/(6-1) = 5⁻¹ via `Nat.cast_succ 5`).

## What blocks the rest
Nothing remains within scope. The fidelity of the encoding (horizon condition and the universally quantified 𝒜) rests on the frozen review, not on this proof.

Note: lean/PLAN.md, lean/chain.steps.json and lean/scratch/ were not read. Every proof was found independently with a local harness that sorry'd the premises; those scratch files were outside the repo.
