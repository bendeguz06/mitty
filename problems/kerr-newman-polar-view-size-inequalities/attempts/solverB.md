# Attempt: Z chain (solver B, round 1): kernel-verified restricted-language proofs

## Summary (3 lines)
Attempted: the nine Z-chain targets kn-size-{w-id, w-pos, z-id, z-poly, horizon-id, z-horizon, horizon-pos, z-ratio, z}. Each candidate went through `research context` and then `research verify` against the frozen fingerprint in the default store.
Proved: all nine are VERIFIED by `research verify` ("verified locally"). The axioms are exactly [Classical.choice, Quot.sound, propext]. `research show` reports status `verified` for each one.
Verdict: FULL (for the assigned Z chain only). The X/Y chains, the root-location lemmas and the parent were not attempted, as assigned. The Z chain does not depend on the root-location lemmas, because 2m <= r <= 3m is a hypothesis of w-pos, z-poly and z.

## Statement as attacked
These are the literal frozen statements from `lean/*.target.json` (revision 1). All are listed in PLAN.md. The final Z target (kn-size-z, fp fbced863...) is:
`∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 2 * Real.sqrt (r ^ 2 + a ^ 2) / (3 * Real.sqrt ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)) ≥ 1`

## Per-target status

| target | fingerprint | offer (context receipt) | premises used | steps | status |
|---|---|---|---|---|---|
| kn-size-w-id | 644a820f... | b2aace1f... | none | 14 | VERIFIED |
| kn-size-w-pos | 759c0e9d... | e7f345d8... | w-id | 16 | VERIFIED |
| kn-size-z-id | 3e6d62a3... | 23c206f0... | none | 30 | VERIFIED |
| kn-size-z-poly | 02ab009d... | 5e8a886d... | z-id | 28 | VERIFIED |
| kn-size-horizon-id | a5a1859d... | 356fe76a... | none | 12 | VERIFIED |
| kn-size-z-horizon | df77c243... | dcf965ae... | none (horizon-id not needed; the identity is done inline by reflection) | 9 | VERIFIED |
| kn-size-horizon-pos | 2d60d8ba... | 7cb145e8... | none | 6 | VERIFIED |
| kn-size-z-ratio | 553dc75f... | 00c8c141... | none | 3 | VERIFIED |
| kn-size-z | fbced863... | 6722b940... | z-ratio, z-horizon, w-pos, z-poly (horizon-pos inlined: it did not rank in the top 8 of the context) | 12 | VERIFIED |

Full fingerprints, offers and steps are in `attempts/solverB/<name>.candidate.json`. The contexts are in `<name>.context.json`. The verify outputs, including the full axiom audit, direct constants, dependencies and used_premises, are in `<name>.verify.json`.

## Argument (mathematics behind each proof)
- **Identities (w-id, z-id, horizon-id).** Proved by reflection: `Lean.Grind.CommRing.Expr.eq_of_toPoly_eq ... ; rfl`. The 2048-character step limit is respected with the Exists.intro/Exists.elim piece trick taken from kerr-newman-hod solverA1. The generator is `gen_ids.py` + `tools.py`, and every identity is first checked by exact polynomial expansion in Python.
- **w-pos.**
  - (r+m) W = 2m(8r^2-9mr-9m^2) + q^2(r+9m) + 4p(r), by w-id. Also p(r) = 0 and r + m > 0.
  - 8r^2-9mr-9m^2 = 8(r-2m)^2 + 23m(r-2m) + 5m^2 >= 0, an inline reflection identity using r >= 2m.
  - q^2(r+9m) >= 0.
  - Cancel the factor with `mul_nonneg_iff_of_pos_left`.
- **z-poly.**
  - Rewrite the goal as 0 <= W^2 - 324m^2 e and multiply by 2r(r+m)^2 > 0. Rewrite with z-id.
  - The K p(r) term vanishes because p(r) = 0.
  - 2mr - q^2 = (m^2-a^2-q^2) + a^2 + 2m(r-2m) + 3m^2 >= 0.
  - 51m^2+50mr-r^2 = 51m^2 + 47mr + r(3m-r) >= 0, which uses r <= 3m.
  - The remaining terms r^2(3m-r)(...) and a^2(r+m)(r+9m)^2 are >= 0.
- **z-horizon.** Let d = sqrt(e), with e = m^2-a^2-q^2 >= 0.
  - 9((m+d)^2+a^2) = 18md + 9(d^2-e) + 9(2m^2-q^2), an inline reflection identity in which d is an atom. Also d^2 - e = 0 by `Real.sq_sqrt`.
  - So the goal becomes 18md <= W_B.
  - (18md)^2 = 324m^2 d^2 = 324m^2 e <= W_B^2, and W_B >= 0. `abs_le_of_sq_le_sq` then gives |18md| <= W_B, and `le_abs_self` finishes.
- **horizon-pos.** `add_pos_of_pos_of_nonneg`, `pow_pos`, `Real.sqrt_nonneg`, `sq_nonneg`.
- **z-ratio.**
  - `one_le_div` reduces the goal to 3 sqrt U <= 2 sqrt V.
  - 3 sqrt U = sqrt(9U) and sqrt(4V) = 2 sqrt V, by `Real.sqrt_mul` plus sqrt 9 = 3 and sqrt 4 = 2. These come from `Real.sqrt_sq` and a numeral reflection identity 9 = 3^2.
  - Finish with `Real.sqrt_le_sqrt`.
- **z.** Apply z-ratio. Positivity is horizon-pos, inlined. The inequality is z-horizon with B := r^2+a^2, fed by w-pos and z-poly.

## Technical notes (reusable)
- The step language is ASCII-only, so `le_div_iff₀` cannot be used. I used `one_le_div` instead.
- Numerals inside hand-written terms such as `Eq.refl (HMul.hMul 18 m)` default to ℕ and fail with `HMul ℕ ℝ ?`. Rendering them as `(Nat.cast 18)` works, because it is defeq to the literal `18 : ℝ`. This is in `tools.real`.
- To use a verified lemma as a premise, `research context` must rank it in the top `--limit`. The score is the token overlap with the query. Passing the premise's `original` + `statement` text as the query works (`run.py <name> @id1,id2`).
- The scratch harness (`harness.py`; premises stubbed with sorry) writes Lean only under `attempts/solverB/scratch/`, not under mitty/environment.

## What blocks the rest
Nothing in the assigned scope. The parent still needs the X/Y chains and ph-ge-2m / ph-le-3m from other solvers.

## Computational evidence
None beyond the exact Python polynomial checks of every reflection identity. These are the `assert padd(...) == {}` calls in `tools.py`, `gen_*.py`.
