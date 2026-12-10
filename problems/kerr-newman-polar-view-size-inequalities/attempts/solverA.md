# Attempt: Solver A, round 1. Root location, Y chain and X chain (15 intermediate targets)

## Summary (3 lines)
Attempted: kernel proofs of the 15 assigned frozen intermediate targets (root location, Y chain, X chain), in the restricted step language.
Proved: all 15 were accepted by `research verify`. Each audit shows the axioms [Classical.choice, Quot.sound, propext] and nothing else. No target was found false or mis-stated.
Verdict: all 15 assigned lemmas are VERIFIED. The parent is NOT claimed: it still needs the Z chain, owned by another solver, and the assembly step.

## Statement as attacked (verbatim)
These are the frozen statements of revision 1, copied from `lean/<name>.target.json` (the fingerprints are in `lean/PLAN.md`):
- kn-size-cubic-diff: `∀ m a q r s : ℝ, (s^3 - 3*m*s^2 + (a^2+2*q^2)*s + a^2*m) - (r^3 - ...) = (s - r) * (s^2 + (r - 3*m)*s + (r^2 - 3*m*r + a^2 + 2*q^2))`
- kn-size-quad-root: `∀ b c x : ℝ, x^2 + b*x + c ≤ 0 → ∃ s : ℝ, x ≤ s ∧ s^2 + b*s + c = 0`
- kn-size-cubic-2m-id, kn-size-cubic-at-2m (p(2m) ≤ 0 on the domain), kn-size-ph-ge-2m (largest root ≥ 2m, by maximality), kn-size-le3m-id, kn-size-ph-le-3m (root ≥ 2m ⇒ ≤ 3m)
- kn-size-y-id, kn-size-y-poly, kn-size-y-final, kn-size-y (Y ≥ 1 literal, given 2m ≤ r ≤ 3m and p(r) = 0)
- kn-size-x-id, kn-size-x-poly, kn-size-x-final, kn-size-x (X ≥ 1 literal, same hypotheses)

## Per-target status

The `research verify` output for each target is in `attempts/solverA/<name>.verify.json`. The fingerprints were re-checked with `research show`, which reports status `verified` for each one.

| target | fingerprint (prefix) | status | premises used (verify `used_premises`) |
|---|---|---|---|
| kn-size-cubic-diff | 7585d533390d | VERIFIED | none (reflection) |
| kn-size-quad-root | e671e78f6110 | VERIFIED | none |
| kn-size-cubic-2m-id | fa26a0cd9239 | VERIFIED | none (reflection) |
| kn-size-cubic-at-2m | 3ebbddcd5836 | VERIFIED | cubic-2m-id |
| kn-size-ph-ge-2m | ffc95d22aa68 | VERIFIED | cubic-diff, quad-root, cubic-at-2m |
| kn-size-le3m-id | 2edde96ea7b7 | VERIFIED | none (reflection) |
| kn-size-ph-le-3m | f43d8b29db79 | VERIFIED | le3m-id |
| kn-size-y-id | 22301d72af73 | VERIFIED | none (reflection) |
| kn-size-y-poly | 811c990da631 | VERIFIED | none: its certificate identity is reflected inline, so y-id is not used |
| kn-size-y-final | fb3fcb97c533 | VERIFIED | none |
| kn-size-y | 55636b0d8abd | VERIFIED | y-final, y-poly |
| kn-size-x-id | c0b7fa472346 | VERIFIED | none (split reflection) |
| kn-size-x-poly | 174693f96cbf | VERIFIED | none: identity reflected inline, so x-id is not used |
| kn-size-x-final | 85d961fecc2f | VERIFIED | none |
| kn-size-x | b423d8381416 | VERIFIED | x-final, x-poly, y-poly |

Every audit gives the axioms `[Classical.choice, Quot.sound, propext]`. No target looked false or mis-stated.

## Argument (as kernel-checked)
- **Identities** (cubic-diff, cubic-2m-id, le3m-id, y-id, x-id). Each is proved by `Lean.Grind.CommRing.Expr.eq_of_toPoly_eq ... rfl` reflection. The x-id right side is longer than the 2048-character step limit, so it is split with `Expr.denote_toPoly` / `Poly.denote_combine`, the Hod extA technique.
- **quad-root.**
  - The witness is s = (-b + t)·h, with t = √(b²-4c) and h = 1/2.
  - (2x+b)² - (b²-4c) = 4(x²+bx+c) ≤ 0. This gives b²-4c ≥ 0 and 2x+b ≤ |2x+b| ≤ t (`Real.abs_le_sqrt`).
  - x - s = (2x+b-t)h + x(1-2h) ≤ 0.
  - s²+bs+c = (t²-(b²-4c))h² + (2h-1)(b²h - bth - c(1+2h)) = 0. This uses `Real.sq_sqrt` and `mul_one_div_cancel`.
- **cubic-at-2m.** p(2m) = -(m(4(m²-a²-q²) + a²)) by the identity, and this is ≤ 0.
- **ph-ge-2m.**
  - Suppose r < 2m.
  - By cubic-diff, (2m-r)·g_r(2m) = p(2m) - p(r) ≤ 0, so g_r(2m) ≤ 0 (`nonpos_of_mul_nonpos_right`).
  - quad-root then gives s ≥ 2m with g_r(s) = 0. By cubic-diff, p(s) = 0.
  - Maximality gives s ≤ r < 2m ≤ s, a contradiction.
- **ph-le-3m.** If r > 3m, then r²(3m-r) + p(r) < 0. But by le3m-id it equals (a²+2q²)r + a²m ≥ 0, a contradiction.
- **y-poly.**
  - (r+m)(N - 3(r²+a²)(r-m)) = 2r(2m(r-2m) + 3m² + (m²-a²-q²) + a²)(3m-r) + (m-3r)p(r). This is checked by reflection.
  - The right side is ≥ 0. Then `nonneg_of_mul_nonneg_right` with r+m > 0 finishes the proof.
- **x-poly.**
  - (r+m)(27m²(r-m) - N) = m(3m-r)(8(r-2m)² + 29m(r-2m) + 17m²) + 4q²r² + 2m·p(r). This is checked by reflection.
  - The right side is ≥ 0. The proof then finishes as in y-poly.
- **y-final.** Uses `one_le_div`, √3·√B = √(3B), `Real.sqrt_le_sqrt`, 3B = 3Bd/d (`mul_div_assoc`, `div_self`), and `div_le_div_iff_of_pos_right`.
- **x-final.** Uses `one_le_div` and `Real.sqrt_le_left`. Then A/d ≤ 27m² = (3√3 m)², using `Real.sq_sqrt`.
- **y, x.** These instantiate y-final / x-final with A = N, B = r²+a², d = r-m. The side facts are:
  - d > 0 from `lt_two_mul_self`;
  - B > 0;
  - A > 0, from y-poly and 3B·d > 0.

## What was actually proved
All 15 statements above were verified exactly as frozen. The literal targets kn-size-y and kn-size-x are the second and first conjuncts of the parent, under the extra hypotheses 2m ≤ r ≤ 3m. kn-size-ph-ge-2m and kn-size-ph-le-3m discharge those hypotheses from the parent's hypotheses.

## What blocks the rest
The Z chain is not my assignment, and parent assembly comes later. Note that `research show` already lists some Z-chain targets as verified (for example kn-size-z-id and kn-size-z).

## Practical notes (useful for others)
- **Numerals in pinned terms.** Use homogeneous `Add.add` / `Sub.sub` / `Mul.mul` / `Monoid.npow`, not `HMul.hMul 3 m` etc. Otherwise a left numeral defaults to ℕ and you get `failed to synthesize HMul ℕ ℝ ?`.
- **Non-ASCII lemma names.** Names such as `le_div_iff₀` and `mul_inv_cancel₀` cannot be used, because steps must be ASCII. ASCII substitutes that work: `div_le_div_iff_of_pos_right`, `one_le_div`, `div_self`, `mul_one_div_cancel`, `Real.sqrt_le_left`.
- **Context ranking.** Ranking is by token overlap, and ties are broken by name. The first ph-ge-2m context (query built from the dependencies' statements and originals, limit 16) did not offer cubic-at-2m, so no verify was run on it. `query_search.py` simulates the ranking offline. It found the query `2x 3mx 4c c cubic inequalities polar size view x`, which offered all three premises.

## Files
- `problems/kerr-newman-polar-view-size-inequalities/attempts/solverA/` contains:
  - `gen.py`: step generator;
  - `reflect.py`: AST to Grind Expr;
  - `harness.py`: local sorry-stub check, NOT evidence;
  - `run.py`: context, then candidate, then verify;
  - `query_search.py`;
  - `steps/*.json`;
  - for each target, `<name>.context.json`, `<name>.candidate.json` and `<name>.verify.json`.
- `context_diagnostics.txt` in that directory predates this run.
