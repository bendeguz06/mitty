# Attempt: analytic (AM-GM in three natural pieces of the volume numerator W)

## Summary (3 lines)
Attempted: an analytic proof of cclp-rii-core-poly (F = W^3 - 27 rp^2 N^4 Xa^2 Xb^2 >= 0), modelled on the CGKP Kerr-AdS AM-GM argument.
Proved: W = T1 + T2 + T3 with T1, T2, T3 >= 0, and T1 T2 T3 = rp^2 Xa^2 Xb^2 (N^4 + q^2 [rp^2 (a^2+b^2) N^2 + rp^4 a^2 b^2 q^2]). So F = [AM-GM gap] + [explicit square term] >= 0. This uses ONLY a^2 g^2 <= 1 and b^2 g^2 <= 1. It needs no sign of abq, no horizon or temperature condition, and no sign of rp or g. Exact sympy identities, plus a Lean 4 / Mathlib file that compiles with no sorry (standard axioms only).
Verdict: FULL PROOF CLAIMED. The proof is Lean-checked, but only as a tactic proof outside the restricted kernel step language (see below). It is not yet recorded through `mitty research verify`.

## Context receipt
- `python -m mitty research show cclp-rii-core-poly`: fingerprint `eefcc3a61854ed5adb353876eec6aa5f084bced53777dd8a0a7aa3380d45d34c`, status unsolved, review approved.
- `python -m mitty research context cclp-rii-core-poly <fp> --limit 8` succeeded. It needs `lean` on PATH: the first call without PATH failed with "No such file or directory: 'lean'".
  offer = `84861ea3c963bdf6d7dbce2bc94e1b4570b1cee254ce9b0c616bbda0a2d2427d`. The full output is in `attempts/solverC/context_receipt.json`. The 8 offered premises (Kerr-Newman etc.) are irrelevant and unused.
- Goal and imports were as in the target (`Mathlib.Analysis.SpecialFunctions.Pow.Real`), with no assumptions.

## Statement as attacked (verbatim, frozen target statement)
∀ rp a b q g : ℝ, 0 < rp → 0 < g → a ^ 2 * g ^ 2 < 1 → b ^ 2 * g ^ 2 < 1 → a * b * q < 0 → 0 ≤ (rp ^ 4 * (1 + g ^ 2 * (2 * rp ^ 2 + a ^ 2 + b ^ 2)) - (a * b + q) ^ 2) → 0 ≤ (((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (3 * rp ^ 2 + (a ^ 2 + b ^ 2) * (1 - 2 * g ^ 2 * rp ^ 2) + a ^ 2 * b ^ 2 * g ^ 2 * (g ^ 2 * rp ^ 2 - 2)) - 2 * a * b * q * (-2 * rp ^ 2 + (a ^ 2 + b ^ 2) * (g ^ 2 * rp ^ 2 - 1) + 2 * a ^ 2 * b ^ 2 * g ^ 2) + q ^ 2 * (a ^ 2 + b ^ 2 - 2 * a ^ 2 * b ^ 2 * g ^ 2)) ^ 3 - 27 * rp ^ 2 * ((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q) ^ 4 * (1 - a ^ 2 * g ^ 2) ^ 2 * (1 - b ^ 2 * g ^ 2) ^ 2)

## Argument
Notation (all real): Xa = 1 - a^2 g^2, Xb = 1 - b^2 g^2, N = (rp^2+a^2)(rp^2+b^2) + abq,
W = (rp^2+a^2)(rp^2+b^2)(3rp^2 + (a^2+b^2)(1-2g^2rp^2) + a^2b^2g^2(g^2rp^2-2)) - 2abq(-2rp^2 + (a^2+b^2)(g^2rp^2-1) + 2a^2b^2g^2) + q^2(a^2+b^2-2a^2b^2g^2).
The target's conclusion is literally 0 <= W^3 - 27 rp^2 N^4 Xa^2 Xb^2 =: F. This was checked by parsing the JSON string with sympy (verify_full.py, line 1).

Step 0 (how the decomposition was found; not needed for the proof). At q = 0 the bracket of W is (rp^2+a^2)Xb + (rp^2+b^2)Xa + rp^2 Xa Xb (times rp^2 where needed). AM-GM on these three pieces is the Kerr-AdS proof. For q != 0 the coefficients of W in q also factor through Xa, Xb:
  -2rp^2 + (a^2+b^2)(g^2rp^2-1) + 2a^2b^2g^2 = -[(rp^2+a^2)Xb + (rp^2+b^2)Xa],  a^2+b^2-2a^2b^2g^2 = a^2 Xb + b^2 Xa.
Collecting by Xb and Xa and completing the square in q gives the pieces below.

Step 1 (identity I1). Define
  x2 = rp^2 (rp^2+a^2)^2 + (b(rp^2+a^2) + a q)^2,
  y2 = rp^2 (rp^2+b^2)^2 + (a(rp^2+b^2) + b q)^2,
  T1 = Xb x2,  T2 = Xa y2,  T3 = rp^2 (rp^2+a^2)(rp^2+b^2) Xa Xb.
Then W = T1 + T2 + T3 identically (polynomial identity in rp, a, b, q, g; exact sympy expand, verify_full.py (I1)).

Step 2 (identity I2). (rp^2+a^2)(rp^2+b^2) x2 y2 = N^4 + D, where
  D = q^2 [ rp^2 (a^2+b^2) N^2 + rp^4 a^2 b^2 q^2 ]   (exact sympy, (I2)).
Hence T1 T2 T3 = rp^2 Xa^2 Xb^2 (N^4 + D) (I3).
(At rp = 1: (1+u)(1+v)x2y2 - N^4 = Q^2 E(Q) with E a quadratic in Q whose discriminant is -4a^2b^2(1+u)^2(1+v)^2(a^2+b^2) <= 0. Then E = (a^2+b^2)N^2 + a^2b^2Q^2; see ident1.py, ident2.py.)

Step 3 (AM-GM, identity I5). For all real x, y, z:
  (x+y+z)^3 - 27xyz = (x+y+z)[(x-y)^2+(y-z)^2+(z-x)^2]/2 + 3[x(y-z)^2 + y(z-x)^2 + z(x-y)^2]
(exact sympy, (I5)). If x, y, z >= 0 the right side is >= 0.

Step 4 (assembly, identity I4). F = [(T1+T2+T3)^3 - 27 T1T2T3] + 27 rp^2 Xa^2 Xb^2 D (exact sympy, (I4)).
Hypotheses a^2g^2 < 1 and b^2g^2 < 1 give Xa > 0 and Xb > 0. Then:
- T1 = Xb·x2 >= 0, because x2 is a sum of squares (rp^2 (rp^2+a^2)^2 is a square of rp(rp^2+a^2)).
- T2 = Xa·y2 >= 0, by the same argument.
- T3 = rp^2 (rp^2+a^2)(rp^2+b^2) Xa Xb >= 0.
By Step 3 the first bracket is >= 0. The second term 27 rp^2 Xa^2 Xb^2 q^2 [rp^2(a^2+b^2)N^2 + rp^4a^2b^2q^2] is a product of squares and nonnegative sums of squares, so it is >= 0. Hence F >= 0. QED.

Hypotheses actually used: only a^2g^2 <= 1 and b^2g^2 <= 1. The hypotheses 0 < rp, 0 < g, abq < 0 and T-numerator >= 0 are not used.

Lean: `attempts/solverC/lean/CorePoly.lean` contains `amgm3`, `core_poly_general` (hypotheses only ha : a^2 g^2 <= 1, hb : b^2 g^2 <= 1) and `core_poly`. The statement of `core_poly` is the target statement string inserted verbatim. The file compiles under `lean +leanprover/lean4:v4.24.0` with LEAN_PATH set to the pinned packages in mitty/environment/.lake/packages. The `ring` step for `key` needs `set_option maxHeartbeats 0` and takes about 2.5 min. Output (CorePoly.lean.out): `'core_poly' depends on axioms: [propext, Classical.choice, Quot.sound]`. There is no sorry.

Caveat for the kernel gate: mitty/kernel.py `proof_body` accepts only intro/exact/apply-of-named-terms/constructor/rfl/assumption/decide. It does NOT accept `ring`, `positivity` or `linarith`, and the target imports no local lemma. So `attempts/solverC/candidate.json` (fingerprint, offer, premises [], steps `intro ...`, `exact core_poly_general ...`) will be rejected by `research verify` unless `core_poly_general` is first made available as a local premise or the formalizer chooses another route. This is a tooling issue, not a mathematical one. Also, the 60 s Lean timeout in kernel.lean is below the ~150 s `ring` time; splitting `key` into smaller identities (I1, I3 separately) would help.

## What was actually proved (precise)
For all real rp, a, b, q, g with a^2 g^2 <= 1 and b^2 g^2 <= 1:
  W^3 - 27 rp^2 N^4 Xa^2 Xb^2 = AMGM(T1,T2,T3) + 27 rp^2 Xa^2 Xb^2 q^2 [rp^2(a^2+b^2)N^2 + rp^4 a^2 b^2 q^2] >= 0.
This contains the frozen target cclp-rii-core-poly (its hypotheses imply a^2g^2 <= 1 and b^2g^2 <= 1). It also covers abq >= 0 and q = 0 (it subsumes q0-sanity).

Equality analysis (consistency check): F = 0 needs q^2 rp^2 (a^2+b^2) N^2 = 0 and T1 = T2 = T3. For a = b = 0 we get T1 = T2 = T3 = rp^6, so F = 0 for every q. This matches compute/report.md (R = 1 on the whole static locus). The leading small-spin term 27 rp^4 q^2 (a^2+b^2) N^2 is the analogue of the Goldstein-Jejjala-Nampuri expansion R^12 = 1 + 2 e5^2 eps^2 + ..., and it is consistent with it.

## What blocks the rest
Nothing mathematical for this lemma. Remaining items:
(i) Pass the kernel gate. The tactic proof is outside the restricted step language and over the 60 s timeout (see the caveat above).
(ii) Check for "already known". The argument is short and sign-independent, while CGKP 2011 call abq < 0 "numerical only". Lit-checker should search for this decomposition (e.g. Amo-Frassino-Hennigar 2023, later RII papers).
(iii) Parent promotion is out of scope here. The parent needs area-pos, volume-pos, clear-denominators, rpow-reduction and horizon-forward, as the core-poly review notes.

## Useful lemmas (independently checkable, with proofs)
- L1: -2rp^2 + (a^2+b^2)(g^2rp^2-1) + 2a^2b^2g^2 = -[(rp^2+a^2)Xb + (rp^2+b^2)Xa]; a^2+b^2-2a^2b^2g^2 = a^2Xb + b^2Xa. (Expand.)
- L2 (I1): W = Xb x2 + Xa y2 + rp^2(rp^2+a^2)(rp^2+b^2)XaXb.
- L3 (I2): (rp^2+a^2)(rp^2+b^2) x2 y2 = N^4 + q^2[rp^2(a^2+b^2)N^2 + rp^4a^2b^2q^2].
- L4 (I5): the three-variable AM-GM SOS identity.
All were checked by exact sympy expansion and, combined, by the Lean kernel.

## Computational evidence
- attempts/solverC/verify_full.py, .out: parses the frozen target JSON and checks F == W^3 - 27rp^2N^4Xa^2Xb^2 and I1-I5 exactly (all True). It also checks F >= 0 exactly at 300 random rationals with arbitrary signs of abq and no horizon condition (all pass).
- attempts/solverC/ident1.py, ident2.py: discovery of D and its discriminant.
- attempts/solverC/scan1.py: d/dQ[W^{3/4} - 27^{1/4}(XaXb)^{1/2} N] at Q = -q = 0 is < 0 at all 2e6 sampled points. So R decreases as abq turns negative, which is why the convexity/monotone route (1) fails and AM-GM was needed.
- attempts/solverC/scan2.py, scan3.py: F >= 0 for all real q, with no horizon condition, at 3e5 random (a, b, G); this led to the sign-free statement.
- attempts/solverC/lean/CorePoly.lean, CorePoly.lean.out: kernel-checked proof.
- attempts/solverC/candidate.json, context_receipt.json.
