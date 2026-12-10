# Attempt: Solver E, round 1. Non-vacuity companion and its three helpers (restricted-language kernel proofs)

## Summary (3 lines)
Attempted: kernel proofs of kn-size-cubic-at-3m, kn-size-cubic-mono, kn-size-root-ivt and the existence companion kerr-newman-polar-photon-root-exists. Each went through `research context`, then a candidate, then `research verify`.
Proved: all 4 were accepted by `research verify` ("verified locally"). The axioms are exactly [Classical.choice, Quot.sound, propext]. `research show` now reports `verified` for all four fingerprints.
Verdict: FULL (for the 4 assigned targets only). The parent was not touched, and these targets neither promote it nor depend on it.

## Statement as attacked (verbatim, from lean/*.target.json, revision 1)
- kerr-newman-polar-photon-root-exists (13d116c87fdb...): `∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → ∃ r : ℝ, r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 ∧ ∀ s : ℝ, s ^ 3 - 3 * m * s ^ 2 + (a ^ 2 + 2 * q ^ 2) * s + a ^ 2 * m = 0 → s ≤ r`
- kn-size-cubic-at-3m (474ddf09...): `∀ m a q : ℝ, 0 ≤ m → 0 ≤ (3 * m) ^ 3 - 3 * m * (3 * m) ^ 2 + (a ^ 2 + 2 * q ^ 2) * (3 * m) + a ^ 2 * m`
- kn-size-cubic-mono (512d9769...): `∀ m a q r s : ℝ, 0 < m → 2 * m ≤ r → r < s → p(r) < p(s)`, with p written out literally
- kn-size-root-ivt (5a0f482d...): `∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → ∃ r : ℝ, 2 * m ≤ r ∧ r ≤ 3 * m ∧ p(r) = 0`

## Per-target status

| target | fingerprint | offer (receipt prefix) | premises used (verify `used_premises`) | steps | status |
|---|---|---|---|---|---|
| kn-size-cubic-at-3m | 474ddf09353c... | f2599ef94ef0 | none (reflection) | 8 | VERIFIED |
| kn-size-cubic-mono | 512d9769dbba... | ee78b64ed2c1 | none (the identity is reflected inline; cubic-diff is not used) | 9 | VERIFIED |
| kn-size-root-ivt | 5a0f482db3d3... | 6a1ef6908a24 | cubic-at-2m (3ebbddcd...), cubic-at-3m (474ddf09...) | 4 | VERIFIED |
| kerr-newman-polar-photon-root-exists | 13d116c87fdb... | afd86b2f11f4 | root-ivt (5a0f482d...), cubic-mono (512d9769...) | 10 | VERIFIED |

The context queries were:
- cubic-at-3m: "cubic 3m nonneg"
- cubic-mono: "cubic increasing"
- root-ivt: "4a cubic inequalities polar", found by query_search.py
- existence: "2m used", found by query_search.py

## Argument (as kernel-checked)
- **cubic-at-3m.**
  - 0 ≤ m(4a² + 2(3q²)). This follows from `mul_nonneg`, `add_nonneg`, `zero_le_four/two/three` and `sq_nonneg`.
  - This expression equals p(3m), by Grind CommRing reflection. Then `le_of_le_of_eq` finishes.
- **cubic-mono.** Use `sub_pos` to reduce the goal to 0 < p(s) - p(r).
  - Reflection gives p(s) - p(r) = (s-r)·g, where g = s(s-2m) + r(r-2m) + (s-2m)(r-m) + m(r-2m) + a² + 2q².
  - s - r > 0.
  - g > 0, because:
    - s(s-2m) > 0, since s > r ≥ 2m > 0;
    - r(r-2m) ≥ 0;
    - (s-2m)(r-m) ≥ 0, using r - m ≥ 0 from `lt_two_mul_self`;
    - m(r-2m) ≥ 0;
    - a² ≥ 0 and 2q² ≥ 0.
- **root-ivt.**
  - Apply `intermediate_value_Icc` on [2m, 3m]. The condition 2m ≤ 3m comes from `mul_le_mul_of_nonneg_right (Iff.mpr Nat.ofNat_le (Nat.le_succ 2))`.
  - Continuity of p is built without lambdas (the step language allows only names and parentheses). Here CA = a²+2q² and CC = a²m:
    `Continuous.comp (continuous_add_right CC) (Continuous.add (Continuous.sub (continuous_pow 3) (Continuous.comp (continuous_mul_left (3m)) (continuous_pow 2))) (continuous_mul_left CA))`
    Then `Continuous.continuousOn` gives continuity on the interval.
  - 0 ∈ Icc (p(2m)) (p(3m)) is `And.intro` of cubic-at-2m and cubic-at-3m. This holds by defeq through the composition.
  - The image membership is consumed directly by `Exists.elim`, also by defeq. This yields r with r ∈ Icc ∧ p(r) = 0, which is repackaged.
- **existence.**
  - `Exists.elim` on root-ivt gives r with 2m ≤ r and p(r) = 0. Take r as the witness.
  - For maximality, let s be a root and suppose s > r. Then cubic-mono gives p(r) < p(s). But p(r) = 0 = p(s), a contradiction (`ne_of_lt`). Hence s ≤ r by `le_of_not_gt`.

## What was actually proved
All four frozen statements were proved exactly as stated, with the fingerprints listed above. So the parent's hypotheses p(r) = 0 and maximality are satisfiable at every point of the domain 0 < m, a² + q² ≤ m², which means the parent is non-vacuous. This says nothing about the parent's own status.

## What blocks the rest
Nothing in the assigned scope.

## Useful lemmas / notes
- ASCII proof of (2:ℝ) ≤ 3: `Iff.mpr Nat.ofNat_le (Nat.le_succ 2)`. `two_lt_three` does not exist in the pin.
- Continuity of a polynomial can be built without `fun`. Use `continuous_mul_left c`, `continuous_add_right c`, `continuous_pow n`, `Continuous.comp/add/sub`, then `Continuous.continuousOn`. The `f` of `intermediate_value_Icc` is then fixed by the continuity term, and the endpoint values unify with the literal statements by defeq.
- `Exists.elim` accepts `0 ∈ f '' S` directly, so `Set.mem_image` is not needed.

## Computational evidence
The local sorry-stub harness (`attempts/solverE/harness.py`, not evidence) passed before verify. Files in `problems/kerr-newman-polar-view-size-inequalities/attempts/solverE/`:
- `gen.py`: the step generator, which reuses solverA's gen/reflect read-only;
- `run.py`, `query_search.py`: copies of solverA's;
- `steps/*.json`;
- for each target, `<name>.context.json`, `<name>.candidate.json` and `<name>.verify.json`.
