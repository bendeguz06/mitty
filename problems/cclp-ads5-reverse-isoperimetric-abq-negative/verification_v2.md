# Verification report (V2, ORCHESTRATOR §6.3 independent adversarial review)

Inputs used: `scripts/statement_view.py cclp-ads5-reverse-isoperimetric-abq-negative --original`, `attempts/probe-proof.md`,
the arXiv sources of 1012.2888 (CGKP) and hep-th/0506029 (CCLP). All scripts are my own, in
verification_v2/ (copied from the session scratchpad by the orchestrator; downloaded arXiv sources dl/, dl2/ omitted, re-fetch 1012.2888 and hep-th/0506029) (c1.py: identities; c2.py/c2b.py: first law; c4.py: random numerics).

## Statement fidelity: MATCHES (the proof establishes a strictly stronger statement)

- R definition: CGKP (Rdef) with D = 5, A_3 = 2 pi^2, gives R^12 = (2V/pi^2)^3 (2 pi^2/A)^4. Matches the target.
- V is the thermodynamic volume. CGKP define V through Theta = -(D-2)V/(16 pi), and the conjecture (isoa) is stated for this V, not
  for V'. I recomputed V = -16 pi Theta/3 from the CGKP source (Theta_0 from (Thetaodd), D = 5, plus the abq and q^2 corrections),
  and it agrees term by term with the V in the statement. I also checked V independently. With E, S, J_a, J_b, Q, Phi, Omega_a,
  Omega_b from CCLP/CGKP, P = 3g^2/(4 pi) (CGKP (PLam) with Lambda = -4g^2) and m eliminated by the horizon condition,
  dE - T dS - Omega_a dJ_a - Omega_b dJ_b - Phi dQ - V dP = 0 holds exactly (sympy, all 5 directions r+, a, b, q, g).
  This needs the CCLP temperature. See issue 1.
- A = 4S with S from CCLP. This matches.
- The proof uses only Xa, Xb > 0, N != 0 (and N > 0 so that R is real). It never uses g > 0, abq < 0, T >= 0 or CTC conditions.
  So it covers the target domain and more. It assumes nothing that the target does not grant.
- Scaling to r+ = 1: I verified symbolically that R^12 is invariant under (r+, a, b, q, G) -> (lam r+, lam a, lam b, lam^2 q, G/lam^2).

## Issues found

1. Statement (not the proof). The statement's T is copied from CGKP, which has the typo `1 + g^2(r+^2 + a^2 + b^2)`. CCLP
   (hep-th/0506029, the kappa equation) has `1 + g^2(2 r+^2 + a^2 + b^2)`. With the CGKP T the first law fails, already at q = 0.
   With the CCLP T it holds exactly. The statement's domain "T >= 0" is therefore slightly too small: since typo-T >= 0 implies
   true-T >= 0, it is a subset of the true outer-horizon domain. The lit-checker's "largest root iff ..." remark carries the same
   typo. The proof never uses T, so it covers the true domain too. Severity for the proof: none. The statement file should be
   corrected (MINOR, statement hygiene).
2. Side remark on N > 0: "a^2 b^2 G < ab" should be "< |ab|" (the erratum already notes this). With that fix the remark is
   correct. a^2 b^2 G < min(a^2, b^2) <= |ab|, then P <= s^2/4 and |ab| <= s/2 give a^2 b^2 h^2 < 3s^2/4 + s < (1+s)^2. Also,
   N is affine in q, and the other endpoint gives N = 1 + s + ab h > 0. Not used by the main argument. MINOR.
3. Step 3 divides by a^2, b^2. This is harmless because the final identity is polynomial. I checked it directly as a polynomial
   identity (sympy expand gives 0). MINOR.

I checked every other step and found no further issue:
- Step 0: A/(2pi^2) = N/(Xa Xb) and 2V/pi^2 = W/(3 Xa^2 Xb^2) at r+ = 1. Sympy gives an exact difference of 0.
- Step 1: W = alpha beta Xa Xb + Xb[alpha^2 + (alpha b + a q)^2] + Xa[beta^2 + (beta a + b q)^2]. Sympy gives an exact
  difference of 0. This holds for all signs of a, b, q.
- Step 2: u = alpha beta Xa Xb > 0, and v = Xb Xq >= 0, w = Xa Yq >= 0 because Xq and Yq are sums of squares and Xa, Xb > 0.
  AM-GM (u+v+w)^3 >= 27uvw is applied correctly, and W > 0 follows, so V > 0 automatically. Dividing by 27 N^4 Xa^2 Xb^2 > 0 is
  valid. The inequality directions are correct.
- Step 3: alpha beta Xq Yq - N^4 = q^2[(a^2+b^2) N^2 + a^2 b^2 q^2]. Sympy gives an exact difference of 0. The right-hand side
  is >= 0, so R^12 >= 1.
- Equality: R = 1 forces q^2(sN^2 + Pq^2) = 0 and u = v = w.
  - If q = 0: Xq = alpha^2 beta, so u = v gives Xa = alpha, hence a = 0. Likewise b = 0.
  - If q != 0: s N^2 = 0 with N != 0, so s = 0.
  - Conversely, a = b = 0 gives W = 3, N = 1, R = 1.
  The equality case is correct (RN-AdS, any q).
- Independent numerics: 47,294 random admissible points (abq < 0, true T >= 0, A > 0, g in [1e-2, 1e2], r+ in [1e-2, 1e2],
  |a|g and |b|g up to 1 - 1e-6, |q|/r+^2 in [1e-3, 1e3]), at 40 digits, using the original un-normalized A and V. Min R =
  1.0000000000004 > 1. No point had V <= 0, and no point had A <= 0.

## Verdict: CORRECT

## Confidence in verdict

High. Every algebraic identity was re-derived symbolically from scratch. The only physics input is the formula for V, and I
validated it two independent ways: against the CGKP Theta expression in the source, and through the exact extended first law
with the CCLP charges. The argument is short, its only inequality is AM-GM on manifestly nonnegative terms, and it needs no
domain hypothesis beyond Xa, Xb > 0 and A > 0, so there is no hidden use of abq sign, T or the horizon choice. Residual risks
are outside the proof. One is whether this AM-GM / sum-of-squares decomposition is already in the literature (a novelty
question, not a correctness one). The other is the T typo in the statement file (issue 1), which affects only the description
of the domain, not the result.
