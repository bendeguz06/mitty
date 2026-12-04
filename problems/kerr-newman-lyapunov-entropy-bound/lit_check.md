# Literature check: kerr-newman-lyapunov-entropy-bound

Date: 2026-12-04 (lit-checker, Mitty §3)

```
VERDICT: OPEN (confidence med) for the genuinely rotating-and-charged case (a != 0 AND q != 0).
         The two boundary slices are already settled: q = 0 (Kerr) is an elementary corollary,
         and a = 0 (Reissner-Nordstrom) is covered by Gallo-Madler. The full Kerr-Newman
         statement is therefore PARTIALLY SOLVED (boundary cases only); no analytic proof or
         refutation of either lambda^2 <= pi/(4S) or lambda^2 <= 4pi/(27S) for general KN
         was found.

CITATION(S):
  - Giataganas, Kehagias, Riotto, JHEP 09 (2024) 168, arXiv:2403.10605 (source; eq. 5.6, numerical "confirmed" only)
  - Gallo, Madler, EPJC 85 (2025) 299, arXiv:2412.10328 (static spherical proofs; open question for rotating BHs)

WHAT REMAINS OPEN:
  An analytic proof, for all Kerr-Newman parameters a^2+q^2 <= m^2 with a != 0 and q != 0, of
  lambda^2 <= pi/(4S) (GKR 5.6), or of the sharper lambda^2 <= 4pi/(27S), on the outer
  (retrograde) equatorial photon ring. The scout also checked the inner (prograde) ring.
  lambda is measured in Boyer-Lindquist coordinate time t, and S = pi(r_+^2 + a^2) = A/4 with G = c = hbar = 1.

BEST KNOWN BOUNDS/PARTIAL RESULTS:
  - Static spherically symmetric case (Gallo-Madler 2412.10328, Thm-level): lambda^2 <= pi/(3S)
    under DEC + non-positive trace (eq. 50). lambda^2 <= 4pi/(27S) additionally assuming
    |r^3 p_r| decreasing (Hod's condition => r_gamma > 3r_H/2), eq. 52, saturated by Schwarzschild.
    Reissner-Nordstrom satisfies these hypotheses (traceless EM, |r^3 p_r| = Q^2/(8 pi r) decreasing),
    so the a = 0 slice of the sharp bound is proved there.
  - Kerr (q = 0): GKR eq. 4.68 gives lambda^2 = 3(m-r0)^2/(r0^2 (3m+r0)^2). A one-line calculus
    check shows the maximum over r0 is 1/(27 m^2), attained at r0 = 3m: d/dr[(r-1)/(r(r+3))] has
    numerator -(r-3)(r+1). Since S_Kerr = 2 pi m r_+ <= 4 pi m^2, this gives
    lambda^2 <= 1/(27m^2) <= 4pi/(27S) on both rings. So the Kerr slice is an elementary corollary,
    effectively known, and is not new.
  - GKR eq. 4.70 (Kerr, outer ring): omega_orb^2 <= lambda^2 <= (16/27) kappa_+^2 with
    kappa_+ := (r_h+ + r_h-)/(2(r_h+^2+a^2)) = 1/(2 r_+). This is stated as found, not proved, and the
    "+" sign looks like a typo. It is weaker than the entropy bound anyway.
  - Kerr-Newman: only GKR's numerical "confirmation". The mass bound lambda^2 <= 1/(27 m^2) FAILS
    for KN (our quick grid: max 27 m^2 lambda^2 ~ 1.06; e.g. a=0.3, q=0.7 retrograde gives 1.046).
    So the Kerr trick does not extend, and the charged-rotating case needs a real argument.
  - Lee-Gwak 2610.30736 (Oct 2026): for rotating BHs with anisotropic matter (KN is w = 1 in
    their family), an upper bound on lambda in terms of local mass functions M(r0), N(r0), a at the ring
    (eq. 108), plus photon-ring radius bounds (r_PR <= Kerr value at the same M_inf, a). They do not
    state an entropy or area bound. Their radius bounds are a possible lemma.

QUERIES RUN (all 2026-12-04):
  1. WebSearch (extended): Lyapunov exponent photon ring entropy bound λ^2 ≤ π/(4S) Kerr-Newman proof
  2. WebSearch: Gallo Mädler "Bounds for Lyapunov exponent of circular light orbits" citations rotating black holes
  3. Semantic Scholar API: citations of arXiv:2403.10605 (17 results)
  4. Semantic Scholar API: citations of arXiv:2412.10328 (18 results)
  5. INSPIRE API: refersto:recid:2769487 (= 2403.10605), 31 results. (Queries "refersto:arxiv:..." and
     "refersto eprint ..." returned garbage, i.e. a malformed query. The recid form worked.)
  6. WebSearch (extended): "Lyapunov exponent" "Kerr-Newman" photon orbit upper bound entropy "Bekenstein-Hawking" analytic proof 2025
  7. WebSearch: Hod bound Lyapunov exponent null circular geodesics rotating Kerr black hole universal upper bound
  8. WebSearch: "4\pi/(27S)" OR "4π/27S" Lyapunov exponent black hole entropy
  9. arXiv API: all:Lyapunov AND all:entropy AND ("photon ring" OR "photon sphere" OR "light ring"), sorted by date
 10. arXiv API: all:Lyapunov AND all:Kerr AND all:bound AND (null OR photon), sorted by date
 11. WebSearch (extended): "Lyapunov" "photon ring" bound "entropy" rotating black hole Giataganas Kehagias Riotto conjecture proof OR counterexample 2026
 12. WebSearch: AI proof Lyapunov exponent photon sphere Kerr-Newman entropy inequality GPT OR Gemini OR Claude OR AlphaEvolve
 13. Semantic Scholar keyword search failed with HTTP 429 and was not retried. arXiv author listing URL returned 404.
 Not checked: Google Scholar "cited by" (no direct access; Semantic Scholar and INSPIRE used instead), zbMATH (physics, unlikely indexed), MathOverflow/blogs (no relevant hits in the general web searches).

SOURCES CHECKED:
  - arXiv:2403.10605 (GKR, HTML). Eq. 5.6 is proposed and "confirmed", with no proof or plot. Eq. 4.81 gives KN lambda^2. Eq. 4.68-4.70 cover Kerr.
    Eq. 4.51: Schwarzschild lambda^2 = 4pi/(27S). Time normalization is implicit (Killing time t, E=1).
  - arXiv:2412.10328v3 (Gallo-Madler): eq. 48 = the GKR conjecture, "they showed that (48) holds for the whole KN family"
    (attribution to the numerical check). Eqs. 50, 52 are proved for static spherical BHs. "It would be intriguing to
    establish a general proof ... for rotating black holes". Notes that the r_H-form and S-form are not equivalent for spinning BHs.
  - arXiv:2605.29923 (Giataganas-Giudice-Kehagias-Quevedo-Riotto, May 2026): lambda = kappa_ind saturation. No entropy bound. lambda is in asymptotic coordinate time.
  - arXiv:2603.08643 (photon ring scramblers, 2026): no lambda-vs-S bound, Kerr only.
  - arXiv:2608.09797 (thermal origin of QNMs, 2026): abstract has no entropy bound.
  - arXiv:2610.30736 (Lee-Gwak, Oct 2026): lambda <= local expression (eq. 108), 2 pi T_ind >= lambda, no S or area.
  - arXiv:2608.18436 (n-dim static bounds, Aug 2026): static only, no entropy bound.
  - arXiv:2612.00277 (Lovelock Penrose limit, Nov 30 2026): abstract has no entropy bound.
  - arXiv:2504.21460 (rotating regular BHs QNMs): no entropy bound.
  - arXiv:2504.20876 (Tavlayan-Tekin, Kerr KS entropy): about KS entropy and plunging particles, not this bound.
  - arXiv:1212.5758, 2109.07341, 2312.13075, 2506.21882, 2506.00833, 2510.16479: charged-particle or AdS MSS chaos-bound papers, not relevant.
  - The other INSPIRE/S2 citers (2411.07980, 2503.09350, 2501.17950, 2510.25062, 2504.07906, 2505.01848, 2409.13324,
    2412.08551, 2607.03434, 2609.01290, 2512.20802, 2603.28557, 2608.21797, 2609.20934, 2609.25228, 2606.01915, 2604.00753,
    2607.01912, 2404.07589, 2503.15257): titles and abstracts are on QNMs, Penrose limits, ringdown, and phase transitions. None is about the entropy bound.
    Full texts were not read.

NOTES:
  - Exact quantity: lambda is the coordinate-time (Boyer-Lindquist t, normalized at infinity) Lyapunov exponent of the
    equatorial circular null orbit. Verified: GKR eq. 4.81 agrees to 6 digits with a direct computation
    lambda^2 = R''(r0)/(2 r0^4 tdot^2) on a parameter grid, for both prograde and retrograde rings
    (scratch script, preserved in the repo as compute/litcheck_grid_check.py). The formula depends on a only through r0.
  - GKR assert 5.6 only for the OUTER ring, which is retrograde (r0 in [3m, 4m] for Kerr). Our grid finds the sharp
    bound holds for both rings, with equality only at a = q = 0. This agrees with the scout.
  - S = A/4 = pi(r_+^2 + a^2), with G = c = hbar = k_B = 1.
  - The sharper 4pi/(27S) is not stated as a conjecture by GKR. It comes from Gallo-Madler (static) plus the scout's numerics.
  - Novelty is limited. The Kerr slice is trivial, and the RN slice follows from Gallo-Madler. A proof for KN would be a modest
    but genuine new result (a 2-parameter algebraic inequality). Notability is low to moderate.
```
