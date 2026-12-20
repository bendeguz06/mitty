VERDICT: TRIVIAL
T_ESTIMATE: 0.95
RESIDUAL_NARROWER: no
INTENDED_READING: none
## Statement as read (verbatim, then your interpretation of every quantifier and definition)

Verbatim (statement.md, "OPEN CASE (target)"): "for D = 5, R = (4V/(2pi^2))^{1/4} (2pi^2/A)^{1/3} >= 1, equivalently
(2 V / pi^2)^3 >= ( A / (2 pi^2) )^4, for all (r+, a, b, q, g) with r+ > 0, g > 0, a^2 g^2 < 1, b^2 g^2 < 1, abq < 0,
T >= 0 (r+ the outer horizon), A > 0 [and V > 0 so that R is defined ...]", with A, V, T as printed in statement.md
(CGKP eq. (3.37)-(3.38) = AFH eqs. (39)-(43)).

Interpretation:
- Variables real; r+ > 0, g > 0; Xi_a = 1 - a^2 g^2 > 0, Xi_b = 1 - b^2 g^2 > 0; abq < 0.
- "T >= 0" means r+ is the outermost root of Delta_5. compute/report.md (a),(b) shows the T printed in CGKP (and copied
  into statement.md) has a typo, g^2(r+^2+a^2+b^2) instead of CCLP's g^2(2r+^2+a^2+b^2); the outer-horizon condition is
  the corrected one. The typo'd condition implies the corrected one, so it describes a SMALLER domain. This does not
  matter here: the argument below never uses any T condition, so it covers both readings.
- V and A are the printed formulas (compute/report.md checks A = 4S and V = dM/dP exactly at 40/40 points).
- "for all" over the whole semi-algebraic set; the claim is R^12 >= 1.
- By the scaling (r+, a, b, q, 1/g) -> (lam r+, lam a, lam b, lam^2 q, lam/g), which leaves R and every domain condition
  unchanged, we may take r+ = 1. Write G = g^2.

## Known results in the inputs (one line each, with where they appear)
- q = 0 (Kerr-AdS5): proved, CGKP Sec. 4.2.1 (statement.md "Known partial results"; lit_check).
- abq >= 0, g > 0: analytic proof claimed by CGKP 2011, never published (statement.md; lit_check).
- g = 0, any sign: "verified explicitly", unpublished (statement.md; lit_check).
- Numerics: AFH 2023 (~1e5 / ~1e7 sets), lit-checker 5.6e5 points, compute/report.md ~9e5 points plus Nelder-Mead at
  80/400 digits: no violation; R = 1 exactly on the static locus a = b = 0 for every q, g (compute report (d)).
- GJN 2026: R^12 = 1 + 2 e5^2 eps^2 + O(eps^4) at a/r+ = b/r+ = eps (statement.md).
- compute/report.md (e): F = W^3 - 27 N^4 Xa^2 Xb^2 has 696 monomials. F(a=b=0) = 0. Structure of the a = b and q = 0
  slices given. No proof.

## Residual (exact open question you attacked; "empty" for ALREADY_SETTLED)
For all a, b, q in R and g > 0 with r+ = 1 (after scaling), a^2 g^2 < 1, b^2 g^2 < 1, abq < 0,
(ab+q)^2 <= 1 + g^2(2 + a^2 + b^2) (corrected outer-horizon condition) and A > 0:
(2V/pi^2)^3 >= (A/(2pi^2))^4.
This is exactly the statement's target case, so the residual is not narrower. The argument below proves it with fewer
hypotheses: it needs only Xa > 0 and Xb > 0, for any sign of abq, any g >= 0, and no horizon condition.

## Argument / sketch (complete for TRIVIAL; crux and plan for TRACTABLE; best attempt for HARD)

Set r+ = 1, G = g^2, Xa = 1 - G a^2 > 0, Xb = 1 - G b^2 > 0, alpha = 1 + a^2, beta = 1 + b^2, s = a^2 + b^2, P = a^2 b^2.

**Step 0 (normal form).** From statement.md,
  A/(2pi^2) = N/(Xa Xb),  N := alpha beta + abq,
  2V/pi^2 = W/(3 Xa^2 Xb^2),
  W := alpha beta [3 + s(1-2G) + P G(G-2)] - 2abq [-2 + s(G-1) + 2PG] + q^2 [s - 2PG].
Hence R^12 = (2V/pi^2)^3 (2pi^2/A)^4 = W^3 / (27 N^4 Xa^2 Xb^2). This identity also appears in compute/report.md,
checked exactly at 50 points.

**Step 1 (the three brackets in terms of Xa, Xb).** Direct expansion:
  Xa Xb = 1 - Gs + G^2 P,
  alpha Xb = 1 + a^2 - G b^2 - GP,   beta Xa = 1 + b^2 - G a^2 - GP.
So
  (i)   Xa Xb + alpha Xb + beta Xa = 3 + s - 2Gs + G^2 P - 2GP = 3 + s(1-2G) + PG(G-2);
  (ii)  -(alpha Xb + beta Xa) = -2 - s + Gs + 2GP = -2 + s(G-1) + 2PG;
  (iii) a^2 Xb + b^2 Xa = s - 2GP.
Substituting:
  W = alpha beta Xa Xb + Xb [alpha^2 beta + 2 alpha abq + a^2 q^2] + Xa [alpha beta^2 + 2 beta abq + b^2 q^2].
Since alpha^2 beta = alpha^2 + (alpha b)^2 and beta^2 alpha = beta^2 + (beta a)^2,
  W = u + v + w, where
  u := alpha beta Xa Xb,
  v := Xb * Xq,  Xq := alpha^2 + (alpha b + a q)^2,
  w := Xa * Yq,  Yq := beta^2 + (beta a + b q)^2.
Hand check at a = 0.5, b = 0.3, q = -0.4, G = 1: the direct formula and u+v+w both give W = 3.40619375.

**Step 2 (AM-GM).** Xa, Xb > 0 gives u > 0, v >= 0, w >= 0. For nonnegative reals, (u+v+w)^3 >= 27 uvw, so
  W^3 >= 27 * alpha beta Xa Xb * Xb Xq * Xa Yq = 27 Xa^2 Xb^2 * (alpha beta Xq Yq).
G has dropped out.

**Step 3 (polynomial identity).**
  alpha beta Xq Yq - N^4 = q^2 [ (a^2 + b^2) N^2 + a^2 b^2 q^2 ].
Derivation. Put t = abq. Then Xq = alpha^2 beta + 2 alpha t + t^2/b^2 and Yq = alpha beta^2 + 2 beta t + t^2/a^2
(for a, b != 0; the final identity is polynomial, so it extends by continuity). Expanding:
  alpha beta Xq Yq = alpha^4 beta^4 + 4 alpha^3 beta^3 t + alpha^2 beta^2 (alpha/a^2 + 4 + beta/b^2) t^2
    + 2 alpha beta (alpha/a^2 + beta/b^2) t^3 + alpha beta t^4/(a^2 b^2),
  N^4 = (alpha beta + t)^4 = alpha^4 beta^4 + 4 alpha^3 beta^3 t + 6 alpha^2 beta^2 t^2 + 4 alpha beta t^3 + t^4.
Using alpha/a^2 = 1 + 1/a^2, beta/b^2 = 1 + 1/b^2 and alpha beta - a^2 b^2 = 1 + s, the difference is
  t^2 [ (s/P) alpha^2 beta^2 + 2 (s/P) alpha beta t + (1+s) t^2/P ]
  = (t^2/P) [ s (alpha beta + t)^2 + t^2 ] = q^2 [ s N^2 + a^2 b^2 q^2 ].
Hand checks: (a,b,q) = (1,1,-1): 100 - 81 = 19 = 1*(2*9 + 1). (2,1,-3): 1300 - 256 = 1044 = 9*(5*16 + 36).
(1,2,1): 21460 - 20736 = 724 = 5*144 + 4.

**Conclusion.** For every admissible point (in fact whenever Xa, Xb > 0 and N != 0):
  R^12 = W^3/(27 N^4 Xa^2 Xb^2) >= alpha beta Xq Yq / N^4 = 1 + q^2 [ (a^2+b^2) N^2 + a^2 b^2 q^2 ] / N^4 >= 1.
So R >= 1 whenever R is defined (A > 0, i.e. N > 0; then W = u+v+w > 0, so V > 0 is automatic).
- Equality case: R = 1 forces q^2 [s N^2 + P q^2] = 0 and u = v = w. If q = 0, u = v gives Xa = alpha, so a = 0, and
  likewise b = 0. If q != 0, then s = 0, so a = b = 0. Hence R = 1 iff a = b = 0, which is RN-AdS with any q. This
  matches compute/report.md (d).
- Consistency with GJN: at a = b = eps, q = e5, the lower bound is 1 + 2 e5^2 eps^2 + O(eps^4). This is exactly the
  GJN leading term (AM-GM loses only O(eps^4), because u, v, w differ by O(eps^2)).
- Side fact: N > 0 holds automatically on the outer-horizon domain. At the extreme q = -(ab+h), h^2 = 1 + G(2+s), we
  get N = 1 + s - ab h, and a^2 b^2 h^2 < a^2 b^2 + ab(2+s) <= 3s^2/4 + s < (1+s)^2, using a^2 b^2 G < ab. (Not
  needed for the main argument.)

Re-read check (rule for published conjectures). The argument uses only the printed A and V. Both are independently
confirmed against the first law in compute/report.md (a). It never uses the sign of abq, the value of g, or T, so
neither the T typo nor the "largest root" subtlety can hide a misreading. The one ingredient that could be wrong is the
V formula itself, and that was checked exactly against CCLP charges.

## Trivial parts (sub-questions settled in this pass, each with its argument; or "none")
The argument settles the whole residual. As by-products, with the same proof:
- abq >= 0, g > 0 (CGKP's unpublished claim): covered, since Steps 1-3 never use the sign of abq.
- g = 0, any sign (CGKP's unpublished "explicit verification"): covered (Xa = Xb = 1).
- q = 0 (Kerr-AdS5, known): becomes a one-line AM-GM, because the Step 3 defect vanishes.
- Quantitative form: R^12 >= 1 + q^2 [(a^2+b^2) N^2 + a^2 b^2 q^2] / N^4 (r+ = 1 units).
- V > 0 is automatic whenever Xa, Xb > 0.

## Why trivial / where it gets hard
Two observations make it easy:
1. Each bracket of V regroups exactly into Xa, Xb, alpha, beta (Step 1).
2. The q-dependent groups complete to sums of squares, so W splits into three nonnegative terms. After AM-GM, the
   remaining G-free quartic defect is the manifest square q^2 [s N^2 + P q^2].
The sign of abq, which CGKP's case split hinged on, plays no role. Nothing is hard here. The only real risks are
(a) an algebra slip, which a CAS can rule out in seconds, and (b) the "already known" failure mode: CGKP's unpublished
abq >= 0 proof, or some later paper on AFH's RRII, might already contain this decomposition. The triage lit-check did
not look for a proof of this shape.

Note for the orchestrator: TRIVIAL here means "short complete argument", not "uninteresting". The argument settles a
published conjecture's open case, and the full CCLP family, in under a page. It deserves verifier, CAS and lit
follow-up before it is filed as a skip.

## Suggested solver strategies (3–5, genuinely different)
1. Verification route (primary): have a verifier redo Steps 0-3 from statement.md's formulas, with exact symbolic
   checks of identities (i)-(iii) and Step 3, and an AM-GM sanity check. Restore r+ explicitly: alpha = r+^2 + a^2,
   beta = r+^2 + b^2, and the decomposition of W is homogeneous.
2. Novelty route: a targeted literature search for this decomposition and for "V as sum of squares", or for
   AM-GM-based RII proofs for CCLP/Kerr-AdS. Check AFH 2307.03011's supplement, Amo's RII review, and CGKP Sec. 4.2.1's
   Kerr-AdS argument (it may be exactly the q = 0 case of this AM-GM).
3. Extension route: try the same regrouping for AFH's stronger RRII and for the U(1)^3 gauged supergravity 5D black
   holes (Cvetic-Lu-Pope), where GJN say their D = 7 mechanism does not apply.
4. Statement hygiene: issue a statement revision that fixes the T typo (CCLP's g^2(2r+^2+a^2+b^2)). The result does
   not depend on it.

## Suggested computations (small cases, counterexample searches, lemma tests)
- sympy: expand W - (u+v+w) and alpha beta Xq Yq - N^4 - q^2[(a^2+b^2)N^2 + a^2b^2q^2]; both should be 0 identically.
- Exact rationals: at random admissible points, check R^12 >= 1 + q^2[sN^2 + Pq^2]/N^4, and check that the gap is
  O(eps^4) near a = b = 0.
- Lean: the result is a polynomial identity (ring) plus three-term AM-GM (nlinarith with the standard hint, or
  Mathlib's inner_le_nnorm_mul / geom_mean_le_arith_mean3_weighted). This looks very feasible for a later /formalize.
