# kerr-newman-lyapunov-entropy-bound

**Slug:** `kerr-newman-lyapunov-entropy-bound`
**Source:** D. Giataganas, A. Kehagias, A. Riotto, 'Quasinormal Modes and Universality of the Penrose Limit of Black Hole Photon Rings', JHEP 09 (2024) 168, https://arxiv.org/abs/2403.10605 ; discussed in E. Gallo, T. Madler, 'Bounds for Lyapunov exponent of circular light orbits in black holes', EPJC 2025, https://arxiv.org/abs/2412.10328
**Source type:** arXiv paper; proposed bound 'confirmed' (no proof given) for Kerr-Newman (arXiv 2403.10605)
**Recorded:** 2026-12-04 (scout, arXiv physics discovery round)

## Exact statement (verbatim from source)

[Giataganas-Kehagias-Riotto 2024, Sec. 5] "We suggest an alternative robust upper bound which is universally satisfied with the central quantity being the entropy of the black hole. The bound is motivated by the standard relation between the surface gravity and the entropy in Schwarzschild black holes \(\kappa^2_{Schw}=\pi/(4S)\), and reads \(\lambda^2\le\frac{\pi}{4S}\). (5.6) We have confirmed that is satisfied for the outer photon rings of the static or stationary black holes under study, for the whole parametric space including the extremal limits." Kerr-Newman data (Sec. 4.6.4): \(\Delta(r)=r^2-2 m r+a^2+q^2\), \(r_{h\pm}=m\pm\sqrt{m^2-a^2-q^2}\); for the equatorial photon ring of radius \(r_0\) (outer = retrograde ring, solution of the photon-ring equation \(16a^2r^2\frac{\Delta(r)}{\Delta'(r)^2}-\frac{r^2(r\Delta'(r)-4\Delta(r))^2}{\Delta'(r)^2}=0\)),
$$\lambda^2=\frac{(m-r_0)^2 (4 q^2-3 m r_0)}{(q^2-m r_0) (r_0 (3 m+r_0)-2 q^2)^2},\qquad \omega_{orb}^2=\frac{4 m r_0-4 q^2}{(r_0 (3 m+r_0)-2 q^2)^2},$$
and \(S=\pi(r_{h+}^2+a^2)\) (Bekenstein-Hawking entropy).

## Interpretation
(orchestrator: to be fixed before the freeze)

## Notability evidence
Proposed as a replacement for the violated chaos bound lambda <= kappa (MSS-type) for photon rings; picked up by Gallo-Madler (2412.10328), who prove a weaker spherical version lambda^2 <= pi/(3S) and a sharper lambda^2 <= 4pi/(27S) for a class of static BHs, and write: 'It would be intriguing to establish a general proof of the validity of some form of these inequalities for rotating black holes'.

## Known partial results
Static spherically symmetric: Gallo-Madler prove lambda^2 <= pi/(3S) under DEC, and lambda^2 <= 4pi/(27S) assuming Hod's monotone radial-pressure condition. Kerr-Newman: only numerical 'confirmation' in 2403.10605.

## Last known status
No proof for rotating (Kerr / Kerr-Newman) black holes as of Gallo-Madler v3 (2025-03-10).

## Tractability notes
Explicit 2-parameter (a/m, q/m) problem with r0 a root of r^2-3mr+2q^2 -/+ 2a sqrt(mr-q^2)=0. Scout check (300x300 grid, both equatorial rings): lambda^2 * 4S/pi <= 16/27 everywhere, with maximum exactly 16/27 at Schwarzschild. So the GKR bound (5.6) holds with large margin and the SHARP Kerr-Newman version lambda^2 <= 4pi/(27 S) (equality only at a=q=0) also appears true -- a more interesting, still elementary target. Parametrize by r0 to remove the root (a is then explicit), reducing to a polynomial inequality in (r0, q) after squaring.

## Lean formalizability notes
Use r0 as a parameter with a expressed via the photon-ring equation (a = (r0^2-3m r0+2q^2)/(2 sqrt(m r0 - q^2)) up to sign), plus side constraints r0>r_h+, a^2+q^2<=m^2. Needs Real.sqrt, field_simp, nlinarith. Medium.

## Scores (scout)
N = 2, T = 0.65
