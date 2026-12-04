# kerr-newman-hod-orbital-period-bound

**Slug:** `kerr-newman-hod-orbital-period-bound`
**Source:** Yan Peng, 'Lower bound on the orbital period of Kerr-Newman black holes', EPJC 2025, https://arxiv.org/abs/2503.21218 ; Yan Peng, 'An upper bound on the minimum orbital period of black holes', https://arxiv.org/abs/2504.09061 (withdrawn, merged into 2505.23000); original conjecture S. Hod, 'Fastest way to circle a black hole', PRD 84 (2011) 104024, https://arxiv.org/abs/1201.0068
**Source type:** arXiv paper; conjecture (Hod 2011) checked numerically for Kerr-Newman (arXiv 2503.21218)
**Recorded:** 2026-12-04 (scout, arXiv physics discovery round)

## Exact statement (verbatim from source)

[Peng 2025] Kerr-Newman metric in Boyer-Lindquist coordinates with \(\rho^2=r^2+a^2\cos^2\theta\), \(\Delta=r^2-2Mr+a^2+Q^2\); event horizon \(r_{horizon}=M+\sqrt{M^2-a^2-Q^2}\). For equatorial light-speed circular motion (\(ds^2=0\), \(d\phi=2\pi\), \(dt=T(r)\)):
$$-\Big(1 - \frac{2Mr-Q^2}{r^2}\Big) T(r)^2 - \frac{4 \pi a(2Mr - Q^2)}{r^2} T(r) +4 \pi^2 \Big[r^2 + a^2 + \frac{a^2(2Mr - Q^2)}{r^2}\Big] = 0,$$
"Solving this equation, we obtain the orbital period:
$$T(r) = 2\pi \frac{\sqrt{r^2-2Mr+a^2+Q^2}-\frac{2Ma}{r}+\frac{aQ^2}{r^2}}{1-\frac{2M}{r}+\frac{Q^2}{r^2}}."$$
"These results suggest that Hod's conjure may be a general property for black holes spacetimes in the form: \(T(r) \geqslant 4\pi M\), where the bound can be approached for the maximally rotating Kerr black hole." (Kerr-Newman case: for all \(M>0\), \(a,Q\) with \(a^2+Q^2\le M^2\), and all \(r>r_{horizon}\) at which \(T(r)>0\).)
Companion claim (Peng, arXiv:2504.09061, merged into 2505.23000): the minimum \(T_{\min}=\min_r T(r)\) satisfies \(T_{\min}\le 6\sqrt3\pi M\) for Kerr-Newman, with \(T_{\min}/M\) decreasing in \(Q/M\) and \(a/M\) ("This equation is too complex and numerical methods are needed.").

## Interpretation
(orchestrator: to be fixed before the freeze)

## Notability evidence
Hod's universal lower bound T >= 4 pi M on orbital periods (2011) has a series of follow-ups (Kerr proof by Hod; KN, 5D and d-dim charged extensions 2025-2026: 2506.21871, 2510.04223). EPJC version states the KN results 'provide evidence' but are not a proof.

## Known partial results
Kerr (Q=0): rigorous analytic proof by Hod (1201.0068), bound approached as a->M, r->M. Static d-dim charged case: analytic monotonicity in charge (Peng-Liu 2510.04223). KN: only tables/plots along three one-parameter slices (dT/dr=0 'too complex and numerical methods are needed').

## Last known status
Open (numerical evidence only) as of the EPJC 2025 publication; 2510.04223 (v2 Sep 2026) still cites the KN case as numerical. No analytic KN proof found.

## Tractability notes
Three parameters, scale-invariant -> 2 (a/M, Q/M) plus r. Scout check (grid 100x100 in (a,Q), r up to r+ + 9M, including the ergoregion where numerator and denominator are both negative): min T/(4 pi M) = 1.00075 approached at a=M, Q=0, r->M; no violation. T>=4piM is equivalent to a polynomial inequality after isolating the square root and case-splitting on the sign of 1-2M/r+Q^2/r^2; a short clean proof mirroring Hod's Kerr argument looks very plausible. The upper bound T_min <= 6 sqrt3 pi M only needs a witness radius (e.g. near the prograde photon orbit), likely easy; the monotonicity claim is harder.

## Lean formalizability notes
Statement: forall M>0, a Q with a^2+Q^2<=M^2, forall r > M+sqrt(M^2-a^2-Q^2), (T(r)>0 -> T(r) >= 4 pi M), with T an explicit expression using Real.sqrt. Needs only Real.sqrt, field_simp, nlinarith/polyrith with sqrt side conditions (Real.sq_sqrt, Real.sqrt_nonneg). Care: the formula's denominator vanishes at the ergosurface; formal statement should exclude it or use the quadratic form directly. Easy-to-medium formalization.

## Scores (scout)
N = 2, T = 0.6
