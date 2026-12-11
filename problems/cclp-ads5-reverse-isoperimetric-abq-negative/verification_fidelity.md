# Verification report: statement fidelity (ORCHESTRATOR §6.1), fresh check

Verifier: opus, 2026-12-11. Inputs read: `statement_view.py --original`, `statement.md`, `attempts/probe-proof.md`.
I did not read verification_confirm.md, novelty_check.md, compute/ or lean/.
Sources fetched as arXiv TeX: 1012.2888 (CGKP, `Enthalpy12.tex`, the April 2011 final version) and hep-th/0506029 (CCLP, `ab5.tex`).
Scripts are in `verification_fidelity/` (`firstlaw.py`, `ids.py`, `neg.py`), copied from the session scratchpad by the orchestrator.

## Statement fidelity: MATCHES (the proved statement is strictly STRONGER than the source's open case; the open case is a special case of it)

### The source's open question, word by word
- CGKP Sec. 4, eq. (4.2) (`\label{Rdef}`): R = ((D-1)V/A_{D-2})^{1/(D-1)} (A_{D-2}/A)^{1/(D-2)}. Here A_{D-2} = 2pi^{(D-1)/2}/Gamma((D-1)/2), so A_3 = 2pi^2 (CGKP eq. after (3.x), `\cA_{D-2}`).
  In D = 5 this gives R = (4V/(2pi^2))^{1/4} (2pi^2/A)^{1/3}, and R^12 = (2V/pi^2)^3 (2pi^2/A)^4. The probe uses exactly this.
- Sec. 4.2: "we make the conjecture that the ratio R defined in (4.2) actually satisfies the Reverse Isoperimetric
  Inequality R >= 1 for all black holes, if one uses the 'thermodynamic' definition of the volume V."
- Sec. 4.2.3: "In the case of the rotating black hole in five-dimensional gauged minimal supergravity, we have constructed
  an analytical proof that R >= 1 in the case that the product abq is non-negative. Numerical investigations indicate
  that R >= 1 also if abq is negative." So the open case is: every CCLP black hole with g > 0 and abq < 0 has R >= 1.
  The source states no equality case.

### Which V and which A
- A = 4S, with S = pi^2[(r+^2+a^2)(r+^2+b^2)+abq]/(2 Xi_a Xi_b r+) (CGKP Sec. 3.x and CCLP). This matches statement.md.
- V is the thermodynamic volume. CGKP define it through Theta, using Lambda = -(D-1)g^2 = -4g^2 (Ricci normalization,
  not the usual -6g^2) and Theta = -(D-2)V/(16 pi). CGKP print Theta = Theta_0 + (abq and q^2 terms) for CCLP, not V itself.
  The statement.md V formula is therefore a derived formula. I checked it independently in sympy.
  (a) I took CCLP's E, J_a, J_b, Q, S and Phi, Omega_a, Omega_b, with CCLP's kappa (which has 2r+^2), and eliminated m
      with the horizon condition. The first law dE = T dS + Omega dJ + Phi dQ + Theta dLambda closes exactly: the
      r+, a, b, q components vanish identically. The dg component, with Lambda = -4g^2, gives V = -16 pi Theta/3.
      This V equals the statement.md V identically.
  (b) The same V comes from CGKP's printed Theta when Theta_0 is the Kerr-AdS5 value written in terms of r+ (Kerr m). If
      Theta_0 is read with the CCLP m, the result is not the first-law V. So the first law fixes the reading of
      "Theta_0 is the value for five-dimensional Kerr-AdS", and statement.md uses the correct reading.
  Side observation: with Lambda = -6g^2 the first-law V is off by a factor 2/3. CGKP's normalization Lambda = -(D-1)g^2
  must be used together with Theta = -(D-2)V/(16 pi). Statement.md's V is right under CGKP's convention, which is also
  the standard V = dM/dP.
- I also confirmed with sympy: A from statement.md equals 4S. The probe's normal form R^12(r+=1) = W^3/(27 N^4 Xa^2 Xb^2)
  holds identically. The scaling (r+,a,b,q,G) -> (lam r+, lam a, lam b, lam^2 q, G/lam^2) leaves R^12 invariant, so
  setting r+ = 1 loses nothing when r+ > 0. W = u+v+w holds, and so does alpha beta Xq Yq - N^4 = q^2[(a^2+b^2)N^2 + a^2 b^2 q^2].

### The parameter domain: source versus proved theorem
The proved theorem (probe-proof "Conclusion") says: for all real a, b, q, all r+ > 0, all g >= 0 with Xi_a = 1-a^2g^2 > 0
and Xi_b > 0, and N = (r+^2+a^2)(r+^2+b^2)+abq > 0 (that is, A > 0), R >= 1. V > 0 is derived, not assumed.

| condition | source (CGKP/CCLP) | proved theorem | effect |
|---|---|---|---|
| g | open case is g > 0 (gauged); g = 0 was "verified explicitly" | g >= 0 | stronger |
| sign of abq | open case abq < 0 | any sign | stronger (also covers the unpublished abq >= 0 case) |
| r+ | outer horizon, the largest root of Delta_r (CCLP) | any r+ > 0; no horizon condition used | stronger |
| T >= 0 / non-extremality | implied by r+ being the outer horizon | not used | stronger |
| no naked CTCs, no naked singularities | CCLP: "parameters lie in appropriate ranges"; never written for the general case | not used | stronger |
| a^2g^2 < 1, b^2g^2 < 1 | not written explicitly in either source | ASSUMED | see the reading choice below; it is forced by Lorentzian signature |
| A > 0 | needed for R to be defined | assumed (N > 0) | same as the source |
| V > 0 | needed for R to be real | derived (W = u+v+w > 0) | stronger |
| equality case | not posed | claims R = 1 iff a = b = 0 | extra; at abq < 0 it gives R > 1 strictly |

The quantifier is "for all black holes" in the source and "for all admissible parameters" in the proof. The proof's
parameter set contains every CCLP black hole with g > 0 and abq < 0. So the open case is a special case of the proved
statement. The proof also never uses r+ being the largest root, so the CGKP temperature typo (below) cannot change the
conclusion.

### Reading choices (explicit)
1. **Xi_a > 0 and Xi_b > 0 (a^2g^2 < 1, b^2g^2 < 1).** Neither CGKP nor CCLP writes this inequality. The proof needs it,
   and it is load-bearing: I sampled the region Xi_a, Xi_b < 0 with N > 0 and W > 0 and found R^12 as small as about 2e-14.
   So the theorem would be false without the hypothesis. The hypothesis is still forced by the source's own solution:
   - In the CCLP metric, Delta_theta = 1 - a^2g^2 cos^2(theta) - b^2g^2 sin^2(theta) and g_thetatheta = rho^2/Delta_theta.
   - If Xi_a and Xi_b have opposite signs, Delta_theta changes sign inside theta in (0, pi/2), so the metric degenerates.
     In that case A < 0 anyway when N > 0.
   - If both are negative, Delta_theta < 0 everywhere. At large r this makes g_tt > 0 and g_thetatheta, g_phiphi, g_psipsi
     < 0, which is not Lorentzian.
   - If either Xi = 0, the solution is not defined.
   So every Lorentzian CCLP black hole has Xi_a, Xi_b > 0. This is the standard Kerr-AdS/CCLP range. statement.md lists
   it explicitly, and I accept the reading.
2. **"Thermodynamic V" is the CGKP V = -16 pi Theta/3 with Lambda = -4g^2, which is the standard dM/dP.** The first law
   from CCLP's charges confirms it (see above).
3. **Theta_0 means the Kerr-AdS5 Theta written in terms of r+, not in terms of the CCLP mass parameter m.** The first law
   fixes this reading.

## Issues found
1. statement.md, the T formula and the "largest root iff T >= 0" domain description. statement.md copies CGKP's printed
   T, numerator r+^4[1+g^2(r+^2+a^2+b^2)] - (ab+q)^2. CCLP's surface gravity has 2r+^2 in place of r+^2, and with the
   printed T the first law fails. With CCLP's kappa the first law closes; I checked this. So statement.md's "T >= 0"
   condition is the typo'd one. It describes a strictly smaller set than the true outer-horizon domain, so the posed
   problem in statement.md is slightly weaker than the source. The proof never uses T or the horizon condition and covers
   the larger set, so this does not affect fidelity of the proved result. Severity: MINOR, in the statement file only.
   statement.md's lit-checker derivation of the horizon factor ("to be re-verified") should be redone with 2r+^2.
2. statement.md calls the V formula "CGKP eq. (3.37)-(3.38)". CGKP print Theta, not V, and the V formula needs
   Lambda = -(D-1)g^2 and the Kerr-m reading of Theta_0. I confirmed the formula is correct. Severity: MINOR, citation
   wording only.
3. probe-proof "Side fact", N > 0 on the outer-horizon domain. The text has an erratum (ab -> |ab|). The side fact is not
   used: A > 0 is in any case a precondition for R to be defined in the source. Not a fidelity issue. Severity: MINOR.
4. The equality-case claim is not part of the source problem. It is consistent with my checks: at a = b = 0, R^12 = 1
   identically. It does not change fidelity. Severity: none.

## Verdict: CORRECT (statement fidelity). The proved theorem MATCHES the source's open case, as a strictly stronger statement.
It covers g >= 0, every sign of abq, and every r+ > 0 with A > 0. It needs no horizon, T or CTC conditions. Its only
extra hypothesis, a^2g^2 < 1 and b^2g^2 < 1, holds automatically for every Lorentzian CCLP solution.

## Confidence: high
- The R normalization, A, V and the reduction to W^3/(27 N^4 Xa^2 Xb^2) were all re-derived from the original TeX
  sources with exact sympy, including an independent first-law derivation of V from CCLP's charges.
- The only judgment call is that Xi_a, Xi_b > 0 is part of "black hole" in the source. It is justified by the CCLP
  metric's signature.
- A random scan of 2e5 points over the proved domain, with any sign of abq and g in [0,3], gave min R^12 = 1.00000001.
  No counterexample.
- This report checks fidelity only. I re-verified the algebraic identities, but I did not re-audit the proof's steps in
  full.
