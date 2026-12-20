VERDICT: TRIVIAL
T_ESTIMATE: 0.97
RESIDUAL_NARROWER: no
INTENDED_READING: none
## Statement as read (verbatim, then your interpretation of every quantifier and definition)

Verbatim (statement.md, Feng-Lü arXiv:1911.12368, eqs. (2.33), (4.5), (4.7), Sec. 4.1): "Our numerical contour plots indicate that X >= 1, Y >= 1 and Z >= 1 for all lambda, sigma in [0,1]", where
X = 3 sqrt3 M / R_sh, Y = R_sh / (sqrt3 R_ph), Z = 2 R_ph / (3 R_+), M = m.

Interpretation (statement.md "Interpretation", which I adopt):
- Scale m = 1. Write A = a^2, Q = q^2. Domain: A >= 0, Q >= 0, A + Q <= 1 (all (lambda, sigma) in [0,1]^2, extremal included).
- r = r_ph is the largest real root of p(r) = r^3 - 3r^2 + (A + 2Q) r + A.
- r_+ = 1 + s with s = sqrt(1 - A - Q); R_+^2 = r_+^2 + A; R_ph^2 = r^2 + A; R_sh^2 = (6r^2 - 4Qr - 2A)/(r - 1).
- Claim: for every (A, Q) in the domain,
  (Z) 4 R_ph^2 >= 9 R_+^2, (Y) R_sh^2 >= 3 R_ph^2, (X) R_sh^2 <= 27,
  each with equality iff A = Q = 0.
Re-read check (the "trivial published conjecture" warning): the definitions match (2.33), (4.5), (4.7) as quoted. As a sanity check of (4.7), for a = 0 it gives R_sh^2 = 2r^3/(r - 1), which equals the standard Reissner-Nordström value r^4/(r^2 - 2r + q^2) once r^2 = 3r - 2q^2 is used. Schwarzschild gives r = 3, R_ph = 3, R_+ = 2, R_sh = 3 sqrt3, so X = Y = Z = 1. The source's remark that "the general proof appears to be formidable" is about general stationary black holes, not about the explicit KN polar case. So the triviality is not a sign of a misreading.

## Known results in the inputs (one line each, with where they appear)
- Spherically symmetric chain (1.4) proved under energy conditions: Yang-Lü arXiv:2001.00027 (statement.md "Known partial results"; lit_check.md citations). Does not cover rotation.
- Kerr / KN closed forms, small-lambda expansions X, Y, Z = 1 + O(lambda^2), extremal values (4.11): Feng-Lü (statement.md; lit_check.md "Best known bounds"). These are not proofs.
- KN theta_0 = 0 inequalities: numerical contour plots only (Feng-Lü Sec. 4.1). No published proof, no counterexample (lit_check.md verdict OPEN, confidence med).
- Unaudited lit-checker reduction (statement.md "Tractability notes"; lit_check.md "Lit-checker sanity reduction"): not literature and labelled unaudited, so it is not treated as settling anything. It is audited below and turns out to be correct.

## Residual (exact open question you attacked; "empty" for ALREADY_SETTLED)
The full main claim, unchanged. For all A, Q >= 0 with A + Q <= 1, with r the largest real root of p, prove (Z), (Y), (X), each with equality iff A = Q = 0. The residual is not narrower than the statement. Its parts (M) and (E) are listed in statement.md as separate stronger variants, not as part of the claim.

## Argument / sketch (complete for TRIVIAL; crux and plan for TRACTABLE; best attempt for HARD)

**Step 0: location of r.** p(3) = 4A + 6Q >= 0. Also p(2) = 3A + 4Q - 4 <= 4(A + Q) - 4 - A <= -A <= 0. For r >= 2, p'(r) = 3r(r - 2) + A + 2Q >= 0, and p'(r) > 0 for r > 2. So p is strictly increasing on (2, inf). It therefore has exactly one root in [2, 3] that is the largest real root. (Any root below 2 is smaller, and there is no root above 3 unless p(3) < 0.) Hence r := r_ph is in [2, 3]. Moreover r = 3 iff p(3) = 0 iff A = Q = 0, because p is strictly increasing past 2. (r = 2 occurs only at A = 0, Q = 1, the extremal RN case, where p = r(r - 1)(r - 2).)

**Step 1: eliminate A.** From p(r) = 0 we get A(r + 1) = r(3r - r^2 - 2Q), so A = r(3r - r^2 - 2Q)/(r + 1). Then:
- R_ph^2 = r^2 + A = [r^3 + r^2 + 3r^2 - r^3 - 2Qr]/(r + 1) = 2r(2r - Q)/(r + 1).
- 6r^2 - 4Qr - 2A = 2r[(3r - 2Q)(r + 1) - (3r - r^2 - 2Q)]/(r + 1) = 2r(4r^2 - 2Qr)/(r + 1). So R_sh^2 = 4r^2(2r - Q)/(r^2 - 1).
- s^2 = 1 - A - Q = [(r + 1)(1 - Q) - 3r^2 + r^3 + 2Qr]/(r + 1) = (r - 1)(r^2 - 2r - 1 + Q)/(r + 1), using r^3 - 3r^2 + r + 1 = (r - 1)(r^2 - 2r - 1).
- R_+^2 = (1 + s)^2 + A = 2 - Q + 2s.
Note that 2r - Q >= 4 - 1 > 0 and r - 1 >= 1, so every expression is positive and well defined.

**(Y).** Y^2 = R_sh^2/(3 R_ph^2) = [4r^2/(r - 1)]/(6r) = 2r/(3(r - 1)). For r > 1, Y >= 1 iff 2r >= 3r - 3 iff r <= 3. This holds by Step 0, with equality iff r = 3 iff A = Q = 0.

**(X).** R_sh^2 <= 27 iff 4r^2(2r - Q) <= 27(r^2 - 1) iff (r - 3)(8r^2 - 3r - 9) - 4Qr^2 <= 0. The expansion (r - 3)(8r^2 - 3r - 9) = 8r^3 - 27r^2 + 27 checks out. On [2, 3] we have r - 3 <= 0, and 8r^2 - 3r - 9 >= 32 - 6 - 9 = 17 > 0 because this quadratic is increasing for r > 3/16. Also -4Qr^2 <= 0. So the left side is <= 0, with equality iff r = 3 and Q = 0 iff A = Q = 0. This gives X = 3 sqrt3/R_sh >= 1.

**(Z).** 4R_ph^2 >= 9R_+^2 iff 8r(2r - Q) >= 9(r + 1)(2 - Q + 2s) iff
L := 16r^2 - 18r - 18 + Q(r + 9) >= 18(r + 1)s.
For r >= 2, 16r^2 - 18r - 18 >= 10 > 0 (it is increasing for r > 9/16), so L > 0. Since both sides are then non-negative, (Z) is equivalent to L^2 >= 324(r + 1)^2 s^2 = 324(r^2 - 1)(r^2 - 2r - 1 + Q). Expand D := L^2 - 324(r^2 - 1)(r^2 - 2r - 1 + Q):
- Q^0 term: (16r^2 - 18r - 18)^2 - 324(r^4 - 2r^3 - 2r^2 + 2r + 1), where (16r^2 - 18r - 18)^2 = 256r^4 - 576r^3 - 252r^2 + 648r + 324. The difference is -68r^4 + 72r^3 + 396r^2 = 4r^2(3 - r)(17r + 33).
- Q^1 term: 2(16r^2 - 18r - 18)(r + 9) - 324(r^2 - 1), where 2(16r^3 + 126r^2 - 180r - 162) - 324r^2 + 324 = 32r^3 - 72r^2 - 360r = 8r(4r^2 - 9r - 45).
- Q^2 term: (r + 9)^2.
So D = 4r^2(3 - r)(17r + 33) + 8rQ(4r^2 - 9r - 45) + Q^2(r + 9)^2. This agrees with the triage formula.
On [2, 3], 4r^2 - 9r - 45 < 0, since its roots are (9 +- sqrt801)/8, about -1.4 and 4.66. The constraint A >= 0 means Q <= r(3 - r)/2. So 8rQ(4r^2 - 9r - 45) >= 4r^2(3 - r)(4r^2 - 9r - 45), and
D >= Q^2(r + 9)^2 + 4r^2(3 - r)[(17r + 33) + (4r^2 - 9r - 45)]
 = Q^2(r + 9)^2 + 16r^2(3 - r)(r - 1)(r + 3) >= 0,
since r is in [2, 3]. Equality forces Q = 0 and r = 3, that is A = Q = 0. Conversely, Schwarzschild gives equality. Hence Z >= 1, with equality iff a = q = 0.

Only p(r) = 0, r in [2, 3], A >= 0, Q >= 0 and A + Q <= 1 are used. Every identity above is a finite polynomial expansion that can be checked by hand or with one CAS call. No [GAP].

## Trivial parts (sub-questions settled in this pass, each with its argument; or "none")
- (Y), (X), (Z) and the equality case: all settled above. This is the whole residual.
- Bonus, outside the residual: part of the stronger variant (M). Since dp/dA = r + 1 > 0, dp/dQ = 2r > 0 and p'(r) > 0 at the root, r_ph is strictly decreasing in A at fixed Q and in Q at fixed A. Then:
  - Y^2 = 2r/(3(r - 1)) is decreasing in r, so Y is non-decreasing in a at fixed q, and in q at fixed a.
  - R_sh^2 = 4f(r, Q) with f = (2r^3 - Qr^2)/(r^2 - 1). We have df/dr = 2r(r^3 - 3r + Q)/(r^2 - 1)^2 > 0 for r >= 2, and df/dQ < 0 at fixed r. So R_sh is decreasing in a at fixed q and in q at fixed a, and X is non-decreasing in both.
  - What remains of (M) is the monotonicity of Z. Both R_ph^2 = 2r(2r - Q)/(r + 1) (increasing in r) and R_+^2 = 2 - Q + 2s decrease as a grows, so the ratio is a real competition. It was not attempted.

## Why trivial / where it gets hard
For KN with a polar observer, everything is explicit. Taking r_ph as the parameter turns p(r_ph) = 0 into a rational formula for a^2. Y collapses to the single fact r_ph <= 3. X is a sign check on [2, 3]. Z needs one squaring and a linear bound in Q = q^2 using a^2 >= 0. The source's "formidable" remark is about general stationary metrics. The genuinely harder content in the same paper is:
- (M) for Z (monotonicity in a at fixed q);
- (E), the equatorial view theta_0 = pi/2 (quartic (4.12), two light rings, the piecewise r_+ replacement);
- the general-theta_0 Kerr case (a sextic), and Kerr-Sen / Kerr-Cvetic-Youm.
Novelty of the main claim is low ("easy corollary" risk). The orchestrator may prefer to re-target (M)-Z or (E).

## Suggested solver strategies (3–5, genuinely different)
1. Write out the argument above in full: r_ph parametrization, then (Y) iff r_ph <= 3, (X) by factoring, and (Z) by squaring plus the bound Q <= r(3 - r)/2.
2. For (M)-Z, if re-scoped: use the parameters (r, Q) with Q in [max(0, 2 - (r - 1)^2), r(3 - r)/2]. Moving a at fixed q means moving r at fixed Q. So show that d/dr log(R_ph^2/R_+^2) <= 0 at fixed Q, with ds/dr computed from s^2 = (r - 1)(r^2 - 2r - 1 + Q)/(r + 1). This is one rational-plus-sqrt sign condition. Clear the sqrt by squaring, then apply a Sturm or SOS certificate on the two-variable box.
3. For (E): parametrize each equatorial light ring by its own radius r_+-ring / r_--ring (a is a rational function of r on the circular-orbit locus). Then reduce to polynomial inequalities piecewise, splitting at the point where the prograde ring enters the horizon.
4. Lean route for the main claim: characterize r_ph by p(r_ph) = 0 and r_ph >= 2. Prove r_ph <= 3 from monotonicity of p. Then discharge each inequality with nlinarith, using the hints (r - 3), (r - 1), Q*(r + 9), and s^2 = 1 - A - Q.

## Suggested computations (small cases, counterexample searches, lemma tests)
- CAS check of the four expansions: R_ph^2, R_sh^2, s^2 and D in terms of (r, Q).
- Exact rational spot checks: Schwarzschild (A = Q = 0, r = 3), extremal RN (A = 0, Q = 1, r = 2: R_ph = 2, R_+ = 1, R_sh = 4), and extremal Kerr (A = 1, Q = 0, r = 1 + sqrt2).
- For (M)-Z: a dense grid of the sign of dZ/da at fixed q over the (r, Q) region, followed by an SOS / Positivstellensatz search for the squared derivative condition.
