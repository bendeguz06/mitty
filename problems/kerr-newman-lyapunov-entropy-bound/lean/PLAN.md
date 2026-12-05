# Formalization plan: kerr-newman-lyapunov-entropy-bound

Status: targets are PROPOSED at revision 1 and are not frozen. A separate fidelity reviewer must approve
each fingerprint below before `research freeze`. Freeze the parent first. Nothing in this file is
verification evidence.

## Targets (revision 1) and proposed fingerprints

These were computed on 2026-12-05 with `.venv/bin/python -m mitty research fingerprint <file>`. Every
file uses the import `Mathlib.Analysis.SpecialFunctions.Pow.Real` and has `assumptions: []`.

| file | id | role | fingerprint |
|---|---|---|---|
| parent.target.json | kerr-newman-lyapunov-entropy-bound | GKR (5.6) for KN | f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1 |
| sharp.target.json | kerr-newman-lyapunov-entropy-bound-sharp | optional, NOT GKR: 4pi/(27S) | 98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87 |
| existence.target.json | kerr-newman-retrograde-ring-exists | non-vacuity companion | 9a702d1109547de7812922e58318560bfb052f941b5360078850e52bb97a64de |
| core-identity.target.json | kn-lyap-core-identity | intermediate | 87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64 |
| core-nonneg.target.json | kn-lyap-core-nonneg | intermediate | 36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da |
| core-ineq.target.json | kn-lyap-core-ineq | intermediate | 44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4 |
| lambda-rewrite.target.json | kn-lyap-lambda-rewrite | intermediate | 578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7 |
| mass-bound.target.json | kn-lyap-mass-bound | intermediate | b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc |
| horizon-ge-mass.target.json | kn-lyap-horizon-ge-mass | intermediate | 797f95659597ada2338860f8e34b5b84c16c3001d533c73658da3617bfb84212 |
| entropy-mass.target.json | kn-lyap-entropy-mass | intermediate | 6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133 |

All files except the parent have `problem` = `kerr-newman-lyapunov-entropy-bound`. The sharp target also has
`problem` = the parent id. It is a separate claim and must never be used to promote the parent, or the
reverse.

## Fidelity decisions (also written into each `original`)

- **Photon-ring equation.** Let Delta = r^2-2mr+a^2+q^2 and X = r^2-3mr+2q^2. For r > r_+ >= m we have
  Delta' != 0. Then the source equation is equivalent to (r Delta' - 4 Delta)^2 = 16 a^2 Delta. Since
  r Delta' - 4 Delta = -2(X+2a^2), this becomes X^2 = 4a^2(mr-q^2). The retrograde (outer) branch is
  X = +2|a| sqrt(mr-q^2). This is the `retro` branch of `compute/litcheck_grid_check.py` (s = -1 there),
  and for Kerr it gives r0 in [3m,4m]. Writing |a| covers both signs of a. This expansion was checked by
  hand. The exact-rational certificate checks are in `scratch/certificate_checks.py`.
- **Root specification.** The targets quantify over every r0 > r_+ that solves the retrograde equation.
  This is equivalent to talking about "the outer ring", for two reasons. First, g(r) = X - 2|a| sqrt(mr-q^2)
  is strictly convex for r > q^2/m. Second, g(r_+) = -(m r_+ - q^2) - a^2 - 2|a| sqrt(m r_+ - q^2) <= 0,
  with equality only at extremal RN, and g(4m) > 0. So there is exactly one root in (r_+, inf), and it lies
  in (r_+, 4m]. Existence is not part of the parent. It is the separate companion target `existence`, which
  is drafted but not proved; it needs an IVT chain.
- **Degenerate denominators.** On the domain, q^2 - m r0 < 0 and r0(3m+r0) - 2q^2 > 0, because
  r0 > r_+ >= m >= |q|. So the convention x/0 = 0 is never used, and S > 0. Theorem `denoms` in
  `scratch/Parent.lean` proves this with full tactics.
- **Formulas.** lambda^2 is GKR eq. (4.81) verbatim, S = pi(r_+^2+a^2) is verbatim, and pi is not
  cancelled in the statement.

## Mathematical route for the parent (no solver certificate needed)

Let t = m r0 - q^2, which is > 0. Then lambda^2 = (r0-m)^2 (4t - m r0) / (t (r0^2 + m r0 + 2t)^2). The key
fact is that for every r >= m and t > 0, 16 m^2 lambda^2 <= 1. Numerically the supremum is about 0.629.
Also r_+^2 + a^2 = 2m^2 - q^2 + 2m sqrt(...) <= 4m^2. Together these give
lambda^2 <= 1/(16 m^2) <= pi/(4S). The **ring equation is not used** in this argument; only r0 > r_+ >= m
and q^2 <= m^2 are. So GKR (5.6) is a weak bound for KN. The interesting claim is the sharp target.

The exact certificate, checked as an exact rational identity on random points in `scratch/certificate_checks.py`, uses x = r - m:

    t (r^2+mr+2t)^2 - 16 m^2 (r-m)^2 (4t-mr)
      = t x^4 + 6mtx(x-m)^2 + 6m^3 t x + x^2 (2t-4m^2)^2 + m^2 t x^2
        + m x (4mx-3t)^2 + 3 m x t^2 + 4 m^4 t + 8 m^2 t^2 + 4 t^3.

Every summand is >= 0 when m > 0, x >= 0 and t > 0.

## Chain (restricted step language)

1. `core-identity`: the identity above, with x written as (r - m). **This is the bottleneck.** It is a
   degree-6 polynomial identity, and the restricted language has no `ring`. The proof must normalise it by
   apply-chains through `mul_add`, `add_mul`, `sub_eq_add_neg`, `pow_two`, `mul_comm`, `mul_assoc`,
   `add_assoc`, ... using the `Eq.trans`/`congr`/`congrArg` rewriting technique from the myers-perry
   precedent. It almost certainly exceeds 100 steps. The plan is to split it into reviewed sub-identities
   over fresh variables, for example t(A+2t)^2 = tA^2 + 4At^2 + 4t^3 with A = r^2+mr, plus an expansion of
   each certificate summand. Each sub-identity gets its own reviewed target before dispatch.
2. `core-nonneg`: an `add_nonneg`/`mul_nonneg`/`pow_nonneg`/`sq_nonneg`/`le_of_lt` tree with roughly 60
   steps and no identities.
3. `core-ineq`: `Iff.mpr sub_nonneg`, then rewrite with premise 1 (`Eq.trans_le`/`le_of_le_of_eq`), then
   premise 2 with x := r - m and `Iff.mpr sub_nonneg`.
4. `lambda-rewrite`: `neg_div_neg_eq`, `neg_sub`, `sq` of a negation (`neg_sq`), and linear rearrangements.
   These are small identities of moderate length and may need splitting.
5. `mass-bound`: `div_le_div_iff_of_pos` (ASCII name; check the pinned name, since `div_le_div_iff₀` is
   non-ASCII) plus premise 3. Positivity of the denominator comes from `mul_pos`/`pow_pos`/`add_pos`.
6. `horizon-ge-mass`: 3 steps, `intro m a q`, `apply le_add_of_nonneg_right`, `apply Real.sqrt_nonneg`.
   Rendered by `kernel.proof_body` and compiled (scratch).
7. `entropy-mass`: cancel pi (`mul_div_mul_left`/`div_mul_eq_div_div` style), `one_div_le_one_div_of_le`,
   then r_+^2 + a^2 <= 4m^2 via `add_sq`, `Real.sq_sqrt`, and `Real.sqrt_le_sqrt`/`Real.sqrt_le_left` for
   sqrt(D) <= m. This is moderate and may need a sub-identity target.
8. parent: an 11-step skeleton, rendered by `kernel.proof_body` and compiled against the full-tactic
   stand-ins (`scratch/skeleton_steps.json`):
   `intro m a q r0 hm h hr hring`, `apply Eq.trans_le (lambda_rewrite m r0 q)`, `apply le_trans`,
   `apply mass_bound`, `exact hm`, `exact le_of_lt (lt_of_le_of_lt (horizon_ge_mass m a q) hr)`,
   `apply Iff.mpr sub_pos`,
   `apply lt_of_le_of_lt (le_trans (le_add_of_nonneg_left (sq_nonneg a)) h)`,
   `apply lt_of_eq_of_lt (pow_two m)`,
   `exact mul_lt_mul_of_pos_left (lt_of_le_of_lt (horizon_ge_mass m a q) hr) hm`,
   `exact entropy_mass m a q hm h`.
   The real run replaces the lemma names with `Mitty_<FP:id>.result`, and the context offer must contain
   lambda-rewrite, mass-bound, horizon-ge-mass and entropy-mass.

## Sharp target (optional; certificate from the computer agent, compute/report.md)

Work with m = 1, x = r0 and p = q^2. On the domain the ring equation gives x^2-3x+2p >= 0, and x > r_+ >= 1
then forces x >= 2. Also r_+^2 + a^2 <= 4 - p. The sufficient condition 27 lambda^2 (4-p) <= 4 is
equivalent to F >= 0, where F = 4(x-p)(x^2+3x-2p)^2 - 27(x-1)^2(3x-4p)(4-p). With t = x-2 and
F0 = 4x(x-3)^2(x^2+12x-9), the two identities below were re-checked here as exact rationals:

- F = (1-p)F0 + p H1 + p(1-p)(92x^2-280x+124+16p), used for x >= 51/20.
- F = (1-p)F0 + p H2 + (-92x^2+280x-108)p^2 + 16p(1-p)(1+p), used for 2 <= x <= 51/20.

Here H1 and H2 are quintics in t with positive coefficients. The proposed chain has these parts:
homogenised identity lemmas in m; two nonnegativity lemmas, one for each case; the quadratic sign facts on
each x-interval; a lemma that the ring equation gives x >= 2m; the lambda-to-F reduction; and the parent
with a case split via `le_total`. The identities are even larger than the parent's, so the same `ring`
bottleneck applies.

## Scratch evidence (not verification evidence)

- `scratch/Parent.lean` proves every intermediate and the parent with full tactics (ring, positivity,
  nlinarith, field_simp). Run `cd mitty/environment && lake env lean ../../problems/kerr-newman-lyapunov-entropy-bound/lean/scratch/Parent.lean`.
  Output: `'parent' depends on axioms: [propext, Classical.choice, Quot.sound]`. It also checks that the
  sharp statement elaborates.
- `scratch/elaborate_targets.py` elaborates all 10 target files through `research.build_target` and
  `kernel.audit`. All 10 ELABORATE, with axioms [Classical.choice, Quot.sound, propext].
- `scratch/render_skeleton.py` renders `scratch/skeleton_steps.json` (horizon-ge-mass and the parent
  skeleton) with `kernel.proof_body`. Both compile.
