# kerr-newman-polar-view-size-inequalities

**Slug:** `kerr-newman-polar-view-size-inequalities`
**Source:** Xing-Hui Feng, H. Lü, 'On the Size of Rotating Black Holes', Eur. Phys. J. C 80 (2020) 551, https://arxiv.org/abs/1911.12368 (single arXiv version v1, 27 Nov 2019). Builds on the static chain of Lü-Lyu (arXiv:1911.02019) and Yang-Lü (arXiv:2001.00027).
**Source type:** arXiv paper; conjecture verified by numerical contour plots only
**Recorded:** 2026-12-04 (scout, arXiv physics discovery round); statement file written 2026-12-05 by lit-checker

## Exact statement (verbatim from source)

[Feng-Lü 2020, eq. (1.4)] "Recently a sequence of inequalities relating all these size parameters of spherically symmetric black holes was proposed, namely
$$\tfrac32 R_+ \le R_{\rm ph} \le \frac{R_{\rm sh}}{\sqrt3} \le 3M . \qquad (1.4)$$
... with our generalizations of those variables to incorporate stationary rotating black holes, we conjecture that they continue to be valid. In order to verify the inequalities, we define
$${\cal X}=\frac{3\sqrt3 M}{R_{\rm sh}},\quad {\cal Y}=\frac{R_{\rm sh}}{\sqrt3 R_{\rm ph}},\quad {\cal Z}=\frac{2R_{\rm ph}}{3R_+} \qquad (2.33)$$
and verify that \({\cal X}\ge1, {\cal Y}\ge1\) and \({\cal Z}\ge1\). ... The general proof appears to be formidable, and we shall verify them with explicit examples in the subsequent sections."

Kerr-Newman, Sec. 4 (M = m): "\(X = r^2+a^2,\ \Delta = r^2-2mr+a^2+q^2\). The horizon mean radius is \(R_+=\sqrt{r_+^2+a^2},\ r_+=m+\sqrt{m^2-a^2-q^2}\)."

Sec. 4.1, \(\theta_0=0\) (observer on the rotation axis): "The radius of the relevant photon orbits \(R_{\rm ph}=\sqrt{r_{\rm ph}^2+a^2}\) is determined by the largest root of the cubic polynomial
$$r_{\rm ph}^3-3m r_{\rm ph}^2+(a^2+2q^2) r_{\rm ph}+a^2 m=0 . \qquad (4.5)$$
... The shadow remains a round disk, and the radius is
$$R_{\rm sh}=\sqrt{\frac{6m r_{\rm ph}^2-4q^2 r_{\rm ph}-2a^2 m}{r_{\rm ph}-m}} . \qquad (4.7)$$
... We introduce the dimensionless parameters \((\lambda,\sigma)\) by \(\frac am=\lambda\sqrt{1-\sigma^2},\ \frac qm=\lambda\sigma\). Both parameters lie in the region [0,1]. ... Our numerical contour plots indicate that \({\cal X}\ge1, {\cal Y}\ge1\) and \({\cal Z}\ge1\) for all \(\lambda,\sigma\in[0,1]\). We also notice that for fixed mass m = 1 and charge q = \(\lambda\sigma\), the bigger than angular momentum, the smaller is the black hole size."

Kerr sub-case (Sec. 3.1, \(\sigma=0\)): "We find that (X, Y, Z) are all monotonically increasing function as the parameter \(\lambda\) runs from 0 to 1. We do not have a clever analytical way to demonstrate this, but it can be easily seen by numerical plots."

## Interpretation (lit-checker proposal; orchestrator to confirm at freeze)

Fix m = 1 (scale invariance). Domain: a >= 0, q >= 0 (only a^2, q^2 enter), a^2 + q^2 <= 1 (black hole, extremal included).
Let r_ph be the largest real root of p(r) = r^3 - 3r^2 + (a^2+2q^2) r + a^2, r_+ = 1 + sqrt(1-a^2-q^2),
R_+^2 = r_+^2 + a^2, R_ph^2 = r_ph^2 + a^2, R_sh^2 = (6 r_ph^2 - 4 q^2 r_ph - 2a^2)/(r_ph - 1).
Claim (main, the Feng-Lü conjecture for KN at theta_0 = 0):
  (Z) 4 R_ph^2 >= 9 R_+^2,  (Y) R_sh^2 >= 3 R_ph^2,  (X) R_sh^2 <= 27,
for all such (a, q), with equality in all three iff a = q = 0.
Size measures: R_+ is the entropy (area) radius sqrt(A/4pi); R_ph = sqrt(g_thetatheta(r_ph, 0)); R_sh is the radius of the round polar shadow. (For theta_0 = 0 the paper's general "shortest diameter" definition (2.28) reduces to this radius.)

Stronger variants in the same source, also numerical only:
 (M) monotonicity: for fixed q, X, Y, Z non-decreasing in a (Sec. 4.1 remark; Sec. 3.1 for q = 0).
 (E) the equatorial view theta_0 = pi/2 (Sec. 4.2): quartic (4.12), R_ph and R_sh defined from the two equatorial light rings, with the r_ph^- -> r_+ replacement when the prograde ring is inside the horizon. This is the genuinely messier version.

## Notability evidence
Rotating extension of the Lü-Lyu / Yang-Lü size chain (the static spherical case is a theorem under energy conditions, arXiv:2001.00027). 60 INSPIRE citations of the source, none proving the KN case. Low attention as a mathematical problem.

## Known partial results
Spherically symmetric: proved (Yang-Lü 2001.00027 and successors). Kerr theta_0=0: closed form in lambda, small-lambda expansions (3.11), extremal values; no proof of monotonicity. KN extremal (lambda = 1) closed forms (4.11). No analytic proof for general KN.

## Tractability notes (lit-checker, unaudited)
With r = r_ph as the parameter, a^2 = r(3r - r^2 - 2q^2)/(r+1) and the formulas collapse:
R_ph^2 = 2r(2r - q^2)/(r+1), R_sh^2 = 4r^2(2r - q^2)/(r^2-1), hence Y^2 = 2r/(3(r-1)), so (Y) <=> r_ph <= 3.
p(2) = 3a^2 + 4q^2 - 4 <= 0, p(3) = 4a^2 + 6q^2 >= 0, p' > 0 on [2, inf): r_ph in [2, 3].
(X) <=> 8r^3 - 4q^2 r^2 - 27r^2 + 27 <= 0, implied by (r-3)(8r^2-3r-9) <= 0 on [2,3].
(Z): with Q = q^2 and 1 - a^2 - q^2 = (r-1)(r^2-2r-1+Q)/(r+1), (Z) <=> 16r^2-18r-18+Q(r+9) >= 18(r+1) sqrt(1-a^2-q^2); after squaring,
D = 4r^2(3-r)(17r+33) + 8rQ(4r^2-9r-45) + Q^2(r+9)^2 >= 0, which holds using Q <= r(3-r)/2 (from a^2 >= 0).
Numerically confirmed on a 300x300 grid (scratch check, not a proof artifact). The main claim looks like a one-page elementary proof.

## Lean formalizability notes
Characterize r_ph by p(r_ph) = 0, r_ph >= 2 (or largest root). Everything reduces to polynomial inequalities in (r, Q) plus one Real.sqrt. nlinarith / polyrith should suffice. Easy-to-medium.

## Scores (scout)
N = 2, T = 0.55
