# Verification report (ORCHESTRATOR 3b'' cheap confirm, pass "confirm")

Inputs used: `scripts/statement_view.py ... --original`, the "Argument / sketch" section of `probe.md`, and the
primary sources CCLP hep-th/0506029 (eqs. (1)-(12)) and CGKP arXiv:1012.2888 (eqs. (1.7), (1.11), (3.37)-(3.39),
(4.2), Sec. 4.2.3), both fetched and text-extracted. compute/, attempts/, lean/, lit_check.md and the ledger were not
read. Scripts are in verification_confirm/ (check.py, check2.py, check3.py, check4.py), copied from the session scratchpad by the orchestrator. All were re-run independently
of the probe.

## Statement fidelity: MATCHES

- R: CGKP (4.2) gives R = ((D-1)V/A_{D-2})^{1/(D-1)} (A_{D-2}/A)^{1/(D-2)}. With D = 5 and A_3 = 2 pi^2,
  R^12 = (2V/pi^2)^3 (2 pi^2/A)^4. This is the statement's normalization, and the probe's Step 0 uses it.
- A: equals 4S, with S from CCLP (9) and CGKP (3.37). Checked symbolically.
- V: I recomputed it from scratch as V = (dE/dP) at fixed (S, J_a, J_b, Q). I used CCLP's E, J_a, J_b, Q, S (eqs. (9)-(12)),
  with m eliminated by the horizon condition, and P = 3g^2/(4 pi) (CGKP (1.7): P = (D-1)(D-2)g^2/(16 pi)). This is a
  5x5 Jacobian-ratio computation, done exactly at 8 random rational points. Every point gives exactly the
  statement's V. As a separate check, I matched the abq and q^2 terms by hand against CGKP (3.39) using V = -16 pi Theta/(D-2)
  (CGKP (1.11)). Both terms agree (pi^2 abq[...]/(3 Xi^2 r^2) and pi^2 q^2[...]/(6 Xi^2 r^2)).
- Domain: the statement requires r+ > 0, g > 0, a^2 g^2 < 1, b^2 g^2 < 1, abq < 0, an outer-horizon (T >= 0) condition
  and A > 0. The proof uses only Xa > 0, Xb > 0, r+ > 0 and A > 0 (to get N > 0), so it covers a superset of the
  domain. Confirmed side remark: CGKP (3.37)'s T has g^2(r+^2+a^2+b^2), while CCLP (8) has g^2(2r+^2+a^2+b^2), so the
  statement copies a CGKP typo. The proof never uses T, so it holds under either reading. CTC-freeness is not used
  either, so leaving it out of the statement does no harm.
- Scaling to r+ = 1: (r+, a, b, q, G) -> (lam r+, lam a, lam b, lam^2 q, G/lam^2) leaves R^12 invariant. Verified
  symbolically. It also preserves the sign of abq, Xa, Xb, the sign of A and the sign of the horizon condition.

## Step-by-step check

- Step 0: R^12|_{r+=1} - W^3/(27 N^4 Xa^2 Xb^2) simplifies to 0 (sympy, symbolic in a, b, q, G).
- Step 1: W - (u + v + w) expands to 0 identically (sympy). Here u = alpha beta Xa Xb,
  v = Xb[alpha^2 + (alpha b + a q)^2] and w = Xa[beta^2 + (beta a + b q)^2].
- Step 2 (AM-GM): with r+ = 1, alpha, beta >= 1, and Xa, Xb > 0 by hypothesis. So u > 0, and Xq >= alpha^2 > 0 and
  Yq >= beta^2 > 0 give v, w > 0. Three-term AM-GM (u+v+w)^3 >= 27uvw applies. Dividing by 27 N^4 Xa^2 Xb^2 > 0 is
  legitimate because N > 0 follows from A > 0 together with Xa Xb > 0 and r+ > 0. The inequality direction is correct.
- Step 3: alpha beta Xq Yq - N^4 - q^2[(a^2+b^2)N^2 + a^2 b^2 q^2] expands to 0 identically (sympy, polynomial in
  a, b, q). The derivation's division by a, b is therefore harmless. The right-hand side is manifestly >= 0.
- Conclusion: R^12 >= 1 + q^2[sN^2 + Pq^2]/N^4 >= 1. Since A > 0 and V > 0 (W > 0 gives V > 0), R > 0 is well
  defined, and R^12 >= 1 implies R >= 1. Sound.
- Equality case: R = 1 forces q^2(sN^2 + Pq^2) = 0 and u = v = w. If q = 0, then u = v reduces to Xa = alpha, i.e.
  a^2(1+G) = 0, so a = 0, and likewise b = 0. If q != 0, then N != 0 forces s = 0. Conversely, a = b = 0 gives
  W = 3, N = 1, Xa = Xb = 1 and R = 1. Correct. The equality case is not part of the target in any case.
- Exact rational test: 20000 random admissible points (abq < 0, CCLP outer-horizon condition, N > 0, general r+).
  At every point R^12 >= bound >= 1, with no violation. The minimum R^12 found was 1.00000024.

## Issues found

1. Side fact on N > 0 (labelled "not needed"). The sketch treats only the endpoint q = -(ab+h) and writes
   "a^2 b^2 G < ab" where |ab| is needed. The fix is routine: N is linear in q, the other endpoint is symmetric, and
   a^2 b^2 G < |ab| follows from |ab| G < 1. A numerical test of 1.0e6 samples on the outer-horizon domain with
   abq < 0 found N > 0 at every sample. The main proof does not depend on this. Severity: MINOR.
2. The consistency claim with GJN (the 2 e5^2 eps^2 leading term) was checked only against the lower bound's own
   expansion, not against GJN's paper. It does not bear on the proof. Severity: MINOR (unverified remark).
3. Step 0 cites compute/report.md for the normal form. I did not rely on that citation and re-derived the identity
   myself. Severity: none.

No FATAL issue or GAP found. Every identity is an exact polynomial or rational identity, confirmed by CAS. The only
inequality is AM-GM on three positive terms followed by a manifest sum of squares, and its hypotheses (Xa, Xb > 0,
N > 0) hold on the source's whole stated domain, including abq < 0 and the outer horizon.

## Verdict: CORRECT

## Confidence in verdict
High (about 95%). The argument is short, and every step is either an exact identity I verified symbolically or a
textbook inequality with checked hypotheses. A and V were re-derived from CCLP's charges via the first law, and they
match both the statement and CGKP (3.39) under CGKP's normalization V = -16 pi Theta/(D-2). The remaining risk is a
conceptual one outside the algebra. One example would be a different notion of "thermodynamic volume" for CCLP, such
as a different mass or frame convention. CGKP's own Theta (3.39) yields the same V, though, so the conjecture as posed
uses this V. Novelty ("already known") was not assessed in this pass.
