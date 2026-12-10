# Formalization plan: q-deformed-commutator-traceless-bound (negation of Conjecture 2)

**Not pursued: KNOWN_RESULT 2026-12-10.** The novelty pass found the refutation of Conjecture 2 is an easy
corollary (for example A = diag(n-1,-1,...,-1), B = E_11 for n >= 3), so no target will be frozen. These are
DRAFTS (revision 1). They have not been reviewed or frozen and nothing here is verification evidence.

## Draft targets (fingerprints from `.venv/bin/python -m mitty research fingerprint`, 2026-12-10)

| file | id | role | fingerprint |
|---|---|---|---|
| parent.target.json | q-deformed-commutator-traceless-bound | parent: ∃ q ≤ 0, ∃ A B : M_3(ℂ), (tr A = 0 ∨ tr B = 0) ∧ ¬(26) | eb83072dab54e37ac1eb5140d7c64043add144d378a96d4d217c0e42d099da98 |
| int-certificate.target.json | qdef-n3-int-certificate | ℤ facts: tr A_Z = 0, sums of squares 6, 3, 37 | 2ed6b35ba9047130be907b16094fe6cfd39d9b067876a7d2f5c9be28fc8db61f |
| int-normsq-sum.target.json | qdef-int-normsq-sum | X.map castℂ = M → Σ normSq M_ij = ↑(Σ X_ij²) | 2b57fea3e17fe5fef1fe982c198a2f006eb185df2abb38afa8d28b26b6181453 |
| anticommutator-cast.target.json | qdef-anticommutator-cast | cast commutator at q = -1 = cast of XY + YX | 4e57dee3d65013dd48db82b7e3d098198acb829d823fe6ff5bc17076938e0f62 |
| rhs-numeric.target.json | qdef-n3-rhs-numeric | max[g(3)·4, 2]·6·3 < 37 in ℝ | db9d166c10f8a7ffbc77e3e8329ee4b3fee84f5e5422fe84ea616d8ddbf1eb79 |
| witness.target.json | qdef-n3-witness | parent body at q = -1 with the cast witness | a184644014f86b12b4bbb7255b4f2fb77f334b602b65c2133fc33285d6df7605 |
| every-negative-q.target.json | qdef-n3-every-negative-q | OPTIONAL: violation for every q < 0 at n = 3 | b22bda57d5ca83fa87e63b4108e7d96fbf2af6c0012a4e864b6170b77193c3ff |

The fidelity decisions are recorded in the parent's `original` field. In short, the negation is existential.
It uses n = 3 (the source says explicitly that n = 2, 3 is in scope), keeps q existential with q ≤ 0, and
uses complex matrices. Frobenius² is written as Σ Complex.normSq, and g(3) and max are written literally.
"Sharp" means sup = bound, and refuting the inequality refutes it. `;` is forbidden in statements, so the
matrices are written `Matrix.of ![![..],..]`.

## Exact arithmetic (formalizer recomputation)

- q = -2, A = [[0,5,0],[0,-1,0],[0,0,1]], B = [[2,0,0],[-1,1,0],[0,0,0]]: AB+2BA = [[-5,25,0],[1,-13,0],[0,0,0]],
  ||·||² = 820; ||A||² = 27, ||B||² = 6, max[(1/2)·9, 5] = 5, RHS = 810. 820 > 810 confirmed.
- The witness used in the plan has q = -1, A = [[0,2,0],[0,-1,0],[0,0,1]], B = [[1,0,0],[-1,1,0],[0,0,0]]:
  AB+BA = [[-2,4,0],[1,-4,0],[0,0,0]], which gives 37 > 36 = 2·6·3.
- Family identity (A_s, B_b as in Patil): ||C||² - (1+q²)||A||²||B||² = 2q(1-q)bs - (1+2q²)b² - (2q⁴+3q²+2q+1).
  The displayed formula in lit_check.md is off: it gives 0 at the q=2 Patil example, while the true excess is 2.
- Every q < 0 at n = 3: A = [[0,2q⁴+5q²+2q+3,0],[0,2q(1-q),0],[0,0,-2q(1-q)]], B = [[-q,0,0],[-1,1,0],[0,0,0]].
  The excess is exactly 4q²(1-q)², and g(3)(1-q)² - (1+q²) = -(1+q)²/2 ≤ 0.

## Restricted-step replay (scratch, not evidence)

Steps are in `scratch/chain.steps.json`. The harness is `scratch/replay.py`, which follows the build path of
research.verify without a DB or freeze. Results:
- int-certificate (7 steps), int-normsq-sum (14), anticommutator-cast (22), rhs-numeric (25, using
  Lean.Grind.CommRing.Expr.denote_toPoly reflection for the numeral identities), witness (34): all compiled.
  Axioms: [propext, Classical.choice, Quot.sound].
- The parent (7 steps: Exists.intro (Neg.neg 1), neg_nonpos, Exists.intro ×2, exact witness) was stopped
  mid-compile on the coordinator's wrap-up. It is unconfirmed.
- A full-tactic scratch proof of the parent and of the optional target elaborated earlier, with the same axioms.
