# Verification report (V3, ORCHESTRATOR §6.3 independent adversarial review)

Inputs used: only `scripts/statement_view.py ... --original` and `attempts/probe-proof.md`. I read the source
LaTeX of hep-th/0506029 (CCLP) and 1012.2888 (CGKP) myself. My own code is in
`verification_v3/` (copied from the session scratchpad by the orchestrator) (`firstlaw.py`, `alg.py`, `num.py`).

## Statement fidelity: MATCHES

- CGKP (4.2) with D = 5 gives R = (4V/(2 pi^2))^{1/4} (2 pi^2/A)^{1/3}. So R^12 = (2V/pi^2)^3 (2 pi^2/A)^4, as the
  statement says.
- The open case is CGKP Sec. 4.2.3: gauged (g > 0), abq < 0. The proof shows more. It proves R >= 1 whenever
  Xa, Xb > 0 and N > 0, that is A > 0. It uses no sign of abq, q, a or b, and no horizon-branch or temperature
  condition. So every admissible point of the open case is covered, whichever outer-horizon criterion is used.
- A is the horizon area 4S, from CCLP's S, as RII requires. V is CGKP's "thermodynamic" volume. CGKP print Theta,
  with Theta = -(D-2)V/(16 pi) = -3V/(16 pi). Converting their Theta gives exactly the statement's abq and q^2
  terms. I also derived V from scratch; see Issue-free check 1.
- The scaling to r+ = 1 is valid. It maps (r+, a, b, q, 1/g) to (lam r+, lam a, lam b, lam^2 q, lam/g), and R is
  invariant under it, which I checked exactly in `alg.py`. Xa and Xb are invariant too.

## Independent checks performed

1. **I derived V from the first law, without trusting the printed V.** I took CCLP's E, S, J_a, J_b and Q exactly
   as printed in the hep-th/0506029 source, eliminated m with the horizon condition, and set P = 3g^2/(4 pi)
   (Lambda = -6 g^2). I then solved grad_(r+,a,b,q,g) E = Jac^T (T, Omega_a, Omega_b, Phi, V) in exact rational
   arithmetic at 6 random points, with mixed signs of a, b and q. At all 6 points:
   - Omega_a, Omega_b, Phi = sqrt3 q r+^2/N and V agree with the printed formulas to exactly 0.
   - The **true T has 2 r+^2** (CCLP: `r_+^4[1+g^2(2r_+^2+a^2+b^2)]`). The statement's T, with r+^2, is off by a
     nonzero amount at every point. This is the known CGKP (3.37) typo.

   The printed V is therefore the correct thermodynamic volume.
2. **I checked the proof's algebra symbolically with sympy** (`alg.py`), and every difference expands to 0:
   - W equals the r+ = 1 numerator of 6 Xa^2 Xb^2 r+^2 V/pi^2.
   - W = u + v + w.
   - alpha beta Xq Yq - N^4 = q^2[(a^2+b^2) N^2 + a^2 b^2 q^2].
3. **Logic.** These steps hold:
   - R^12 = W^3/(27 N^4 Xa^2 Xb^2).
   - u > 0 because alpha beta > 0 and Xa Xb > 0. v and w are each a positive factor times a sum of squares, so
     they are >= 0.
   - AM-GM for three nonnegative reals gives W^3 >= 27 uvw = 27 Xa^2 Xb^2 alpha beta Xq Yq.
   - G cancels.
   - The polynomial identity gives a ratio >= 1.

   The step that divides by a^2 b^2 is harmless, because the final identity is polynomial and I verified it
   directly. The equality analysis (R = 1 iff a = b = 0) is also correct.
4. **Boundary and stress tests** (`num.py`, mpmath at 60 digits, computing R directly from the printed A and V
   with the correct T):
   - I ran 2x10^5 random samples on the true outer-horizon domain with abq < 0, g = 1, r+ in [1e-3, 1e3],
     |a| and |b| up to 1 - 1e-12, and q up to the extremal endpoints. The minimum R found was 1 + 6.5e-8, at
     a and b near 0, which matches the equality case.
   - At extremality with a g = 1 - 1e-12, b = -a, R = 14.3.
   - At r+ = 1e-3 with q extremal, R = 8.66 and 5.38. Here N is about 1e-7, close to A -> 0+.
   - At r+ = 1e3 with |q| ~ 1.4e9, R = 1.33.

   No violation was found.

## Issues found

1. **Statement (not proof), T formula / outer-horizon criterion.**
   - The claim: the statement copies CGKP's T with `1 + g^2 (r+^2 + a^2 + b^2)`. Its "lit-checker derivation" says
     r+ is the largest root iff r+^4[1+g^2(r+^2+a^2+b^2)] >= (ab+q)^2.
   - Why it is wrong: CCLP's surface gravity, and my first-law solve, have 2 r+^2. The factor the statement itself
     writes, evaluated at r = r+, also gives 2 r+^2. So the statement's T >= 0 domain is slightly wrong.
   - Effect: none on the proof, which never uses T and covers the whole region {Xa, Xb > 0, N > 0}.
   - Severity: MINOR (statement hygiene; fix in the statement file).
2. **Proof side remark, N > 0 on the outer-horizon domain.**
   - The erratum "|ab|" has already been applied.
   - The argument only checks the two endpoints q = -ab ± h. This is enough because N is affine in q, but the
     proof does not say so.
   - Effect: none. The remark is not used, since the theorem's hypothesis A > 0 already gives N > 0.
   - Severity: MINOR.
3. **Proof Step 3, the a, b != 0 restriction.** The expansion divides by a^2 and b^2. The proof patches this "by
   continuity", which is correct for a polynomial identity, and I verified the identity directly as a polynomial.
   Severity: MINOR (cosmetic).

I found no FATAL issue and no GAP. Specifically:
- I found no hidden sign assumption on N, Xa, Xb, q or abq. Only Xa, Xb > 0 (given) and N > 0 (equivalent to the
  given A > 0) are used.
- I found no branch dependence.
- I found no circularity.

## Verdict: CORRECT

## Confidence in verdict

High, about 95%.
- Every algebraic step was re-verified symbolically, and each one reduces to an exact polynomial identity.
- The only external input, the formula for V, was re-derived independently from CCLP's printed charges through the
  extended first law in exact arithmetic.
- High-precision boundary sampling agrees with the result.

Residual risk:
- It is not mathematical. It is whether CCLP's E and charges are the accepted ones. They are the standard ones,
  reproduced verbatim in CGKP (3.37).
- Whether the result is "already known" (for example, implicitly in later RII literature) is outside this review.
  That is a lit-check question.
