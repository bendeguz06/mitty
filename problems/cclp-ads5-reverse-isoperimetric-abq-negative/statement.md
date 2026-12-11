# cclp-ads5-reverse-isoperimetric-abq-negative

**Slug:** `cclp-ads5-reverse-isoperimetric-abq-negative`
**Source:** M. Cvetic, G.W. Gibbons, D. Kubiznak, C.N. Pope, 'Black Hole Enthalpy and an Entropy Inequality for the Thermodynamic Volume', PRD 84 (2011) 024037, https://arxiv.org/abs/1012.2888 (Sec. 4.2.3). Data: Z.W. Chong, M. Cvetic, H. Lu, C.N. Pope, PRL 95 (2005) 161301, https://arxiv.org/abs/hep-th/0506029 ; M. Amo, A.M. Frassino, R.A. Hennigar, 'Entropy Bounds for Rotating AdS Black Holes', PRL 2023, https://arxiv.org/abs/2307.03011 (Supplement, Sec. E). Status context: K. Goldstein, V. Jejjala, S. Nampuri, 'AdS7 black holes with arbitrarily small isoperimetric ratio', https://arxiv.org/abs/2612.00142 (30 Nov 2026), Supplement S6.
**Source type:** arXiv paper; explicitly stated conjecture, proved (proof not published) for abq >= 0, numerical only for abq < 0
**Recorded:** 2026-12-04 (scout, arXiv physics discovery round); statement file written 2026-12-05 (lit-checker)

## Exact statement (verbatim from source)

[CGKP 2011, eq. (4.2)] "we define
  R = ( (D-1)V / A_{D-2} )^{1/(D-1)} ( A_{D-2} / A )^{1/(D-2)}"
with A_{D-2} = 2 pi^{(D-1)/2}/Gamma((D-1)/2) (so A_3 = 2 pi^2 for D = 5).
[CGKP 2011, Sec. 4.2] "we make the conjecture that the ratio R defined in (4.2) actually satisfies the Reverse
Isoperimetric Inequality R >= 1 for all black holes, if one uses the 'thermodynamic' definition of the volume V."
[CGKP 2011, Sec. 4.2.3] "We have verified explicitly that R >= 1 ... for the charged rotating black hole in
five-dimensional ungauged minimal supergravity (i.e. setting g = 0 in the solution described in section 3.3). In each
case, the calculations are quite complicated, and we shall not present them here. In the case of the rotating black
hole in five-dimensional gauged minimal supergravity, we have constructed an analytical proof that R >= 1 in the case
that the product abq is non-negative. Numerical investigations indicate that R >= 1 also if abq is negative."

CCLP thermodynamic data (CGKP eq. (3.37)-(3.38); identical to Amo-Frassino-Hennigar eqs. (39)-(43)), g = 1/l > 0,
Xi_a = 1 - a^2 g^2, Xi_b = 1 - b^2 g^2:

  A = 2 pi^2 [ (r+^2 + a^2)(r+^2 + b^2) + abq ] / (Xi_a Xi_b r+)          (S = A/4)

  V = pi^2 (r+^2+a^2)(r+^2+b^2) [ 3 r+^2 + (a^2+b^2)(1 - 2 g^2 r+^2) + a^2 b^2 g^2 (g^2 r+^2 - 2) ] / (6 Xi_a^2 Xi_b^2 r+^2)
    - pi^2 abq [ -2 r+^2 + (a^2+b^2)(g^2 r+^2 - 1) + 2 a^2 b^2 g^2 ] / (3 Xi_a^2 Xi_b^2 r+^2)
    + pi^2 q^2 [ a^2 + b^2 - 2 a^2 b^2 g^2 ] / (6 Xi_a^2 Xi_b^2 r+^2)

  2m = [ (r+^2+a^2)(r+^2+b^2)(1+g^2 r+^2) + q^2 + 2abq ] / r+^2      (horizon condition, eliminates m)

  T = { r+^4 [1 + g^2 (r+^2 + a^2 + b^2)] - (ab+q)^2 } / ( 2 pi r+ [ (r+^2+a^2)(r+^2+b^2) + abq ] )

r+ must be the LARGEST root of Delta_5(r) = [(r^2+a^2)(r^2+b^2)(1+g^2 r^2) + q^2 + 2abq]/r^2 - 2m
(Amo et al. stress this; after eliminating m, Delta_5 is proportional to (r^2 - r+^2) times a factor
(ab+q)^2 - r^2 r+^2 - g^2 r^2 r+^2 (a^2+b^2+r^2+r+^2), which is strictly decreasing in r > 0, so r+ is the largest
root iff r+^4[1+g^2(r+^2+a^2+b^2)] >= (ab+q)^2, i.e. iff T >= 0. Lit-checker derivation, to be re-verified.)

OPEN CASE (target): for D = 5, R = (4V/(2pi^2))^{1/4} (2pi^2/A)^{1/3} >= 1, equivalently
  (2 V / pi^2)^3 >= ( A / (2 pi^2) )^4,
for all (r+, a, b, q, g) with r+ > 0, g > 0, a^2 g^2 < 1, b^2 g^2 < 1, abq < 0, T >= 0 (r+ the outer horizon),
A > 0 [and V > 0 so that R is defined; absence of naked CTCs is a further physical condition that CCLP state
qualitatively but do not write down for the general non-extremal case].

## Interpretation
(orchestrator: to be fixed before the freeze). Points to fix: (i) whether V > 0 and CTC-freeness are hypotheses or
should be derived; (ii) extremal boundary T = 0 included; (iii) g = 0 case is covered by CGKP's (unpublished)
verification, so the open case is g > 0, abq < 0. Scaling (r+, a, b, q, 1/g) -> (lam r+, lam a, lam b, lam^2 q, lam/g)
leaves R invariant, so the problem has 4 effective real parameters.

**Interpretation notes, 2026-12-11** (from §6.1 fidelity, verification_fidelity.md, and verifiers V2 and V3). The verbatim text above is unchanged.
- **T misprint.** The T quoted above reproduces a misprint in CGKP eq. (3.37): it has g^2(r+^2+a^2+b^2) where CCLP hep-th/0506029 eq. (8) has g^2(2r+^2+a^2+b^2). The first law closes only with the CCLP form, so "outer horizon / T >= 0" means the CCLP form. The theorem proved does not use T, so it covers both readings.
- **a^2 g^2 < 1, b^2 g^2 < 1.** Neither paper writes these conditions explicitly, but they are part of the problem. The CCLP metric (g_thetatheta = rho^2/Delta_theta) is Lorentzian and nondegenerate only when Xi_a, Xi_b > 0. Without them the claim fails: R^12 can drop to about 2e-14 when Xi_a, Xi_b < 0.
- **V versus Theta.** CGKP print Theta, not V, with Theta = -(D-2)V/(16 pi). The V used here is the CCLP first-law volume, and the V formula above agrees with it exactly.
- **Answers to (i) and (ii).** For (i), V > 0 is derived, not assumed, and no CTC condition is needed. For (ii), the extremal boundary is included.

## Notability evidence
The RII (CGKP 2011, ~790 INSPIRE citations) is a central conjecture of extended black-hole thermodynamics. On
2026-11-30, arXiv:2612.00142 gave analytic counterexamples in D = 7 gauged supergravity and explicitly states that
its mechanism "does not extend directly to the standard rotating AdS5 solutions of minimal or U(1)^3 gauged
supergravity" and "does not establish the RII in other regimes of the five-dimensional rotating solutions".

## Known partial results
- abq >= 0: analytic proof claimed by CGKP 2011, not published.
- g = 0 (ungauged), any sign of abq: "verified explicitly" by CGKP 2011, not published.
- q = 0 (Kerr-AdS5): proved in CGKP 2011 (Sec. 4.2.1).
- Amo-Frassino-Hennigar 2023: stronger RRII (implies RII) numerically on ~1e5 random CCLP sets; intermediate
  Conjecture 2-2 on ~1e7 sets; no violations.
- Goldstein-Jejjala-Nampuri 2026: at a/r+ = b/r+ = eps, fixed e5 = q/r+^2, R^12 = 1 + 2 e5^2 eps^2 + O(eps^4),
  persisting for g r+ -> 0 when 0 < |e5| < 1.
- Novelty re-check 2026-12-11 (novelty_check.md): no published or posted proof for CCLP with g > 0, for either sign of
  abq. No paper supplies CGKP's unpublished abq >= 0 proof. Checked: all 791 INSPIRE and 723 Semantic Scholar forward
  citations of 1012.2888, INSPIRE full text, and GitHub/Zenodo. No general theorem covers CCLP: Kumar 2508.13235 is
  Einstein gravity only, Feng-Lu 1701.05204 is static only, Kumar 2606.28427 is conditional, and the RII is false in
  D = 7 sugra (2612.00142). New 5D multi-charge solutions (2611.13074, 2612.12275, 2611.41150) do not discuss the RII.
- Lab claim (probe.md, 2026-12-11, UNVERIFIED by an independent verifier at the time of writing): R >= 1 for all abq and
  g >= 0, via W = u+v+w, AM-GM, and the identity alpha beta Xq Yq - N^4 = q^2[(a^2+b^2)N^2 + a^2 b^2 q^2]. The
  lit-checker confirmed the three algebraic identities exactly in sympy. AM-GM step and domain not re-audited here.

## Last known status
Open as of 2026-12-05 (see lit_check.md).

## Tractability notes (scout)
After eliminating m, R >= 1 becomes a polynomial inequality on a semi-algebraic set in 4 effective variables.
Counterexample search is cheap. A proof would likely need SOS/CAD. The abq < 0 corner lowers A (raises nothing in
S), which is why the sign matters. Lit-checker pure-python random scan (5.6e5 admissible points, abq < 0, r+ = 1,
including near-ultraspinning a -> 1/g and b << a): min R = 1.0000 (near Schwarzschild), no violation. Not a proof.

## Lean formalizability notes
Polynomial inequality after clearing denominators; a counterexample is a rational point checked by norm_num; a
proof needs a heavy positivity certificate.

## Scores (scout)
N = 3, T = 0.3
