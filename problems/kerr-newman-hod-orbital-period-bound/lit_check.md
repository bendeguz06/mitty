# Literature check: kerr-newman-hod-orbital-period-bound

Date of check: 2026-12-04 (lit-checker, Mitty section 3)

```
VERDICT: OPEN (confidence med) for the main claim (analytic proof of T(r) >= 4 pi M for every
         Kerr-Newman black hole). No refutation found; no analytic proof found.
         Companion claim T_min <= 6 sqrt3 pi M for KN: SOLVED (analytic proof in arXiv:2505.23000v2,
         Sep 2026; Nucl. Phys. B 2026, 117722).
         Companion claim "T_min/M decreasing in a/M and Q/M": OPEN (numerical only).
```

## CITATION(S)

- S. Hod, "The fastest way to circle a black hole", PRD 84 (2011) 104024, arXiv:1201.0068.
  Origin of the conjecture T_inf >= 4 pi M; Kerr case done there (T_min monotone in a/M, T_min = 4 pi M at a = M).
- Y. Peng, "Lower bound on the orbital period of Kerr-Newman black holes", arXiv:2503.21218 (v1 only, 27 Mar 2025);
  published as "The lower bound on the orbital period of Kerr-Newman black holes", EPJC 85 (2025) 1113,
  doi:10.1140/epjc/s10052-025-14828-0. Numerical only: three one-parameter slices. dT/dr = 0 "too complex and
  numerical methods are needed". The EPJC abstract says "we numerically demonstrate that the lower bound is
  achieved at the extreme Kerr limit ... Our findings support Hod's conjectured lower bound within the
  Kerr-Newman family. However, they do not constitute a universal proof for arbitrary black holes."
- G. Liu, Y. Peng, H. Huang, F. Yang, arXiv:2505.23000v2 (16 Sep 2026), Nucl. Phys. B (2026) 117722.
  This merges the withdrawn arXiv:2504.09061. Section IV gives an analytic proof of T_min <= T(3M) <= 6 sqrt3 pi M for
  all KN with a >= 0 and a^2+Q^2 <= M^2 (eqs. 29-33). The lower bound for KN is stated only in Table I, with
  numerical support from Fig. 2, a 2D (a/M, Q/M) scan of T_min/M. No proof of the lower bound is given.
- E. Gallo, J. R. Villanueva, arXiv:1509.07379 (PRD 2015). Proves, for any stationary axisymmetric metric, that the
  critical points of the light-speed equatorial period T(r) are exactly the equatorial circular null geodesics.
  So T_min = 2 pi b_ph (the critical impact parameter) and Hod's bound is equivalent to Omega_LR <= 1/(2M).
  They state that "it has not yet been proven". They give an explicit counterexample: a 4D Einstein-Maxwell-dilaton
  (Kaluza-Klein) static black hole that violates T >= 4 pi M. That is not KN, but it refutes Peng's broad
  "general property for black hole spacetimes".
- Y.-W. Hsiao, D.-S. Lee, C.-Y. Lin, arXiv:1910.04372 (PRD 2020). Gives closed forms for the KN equatorial critical
  impact parameter b_sc (quartic eqs. 25-28; eq. 39: b_sc = a + r_sc^2/sqrt(M r_sc - Q^2), with their sign
  conventions). They find numerically that |b_sc| decreases with Q. They do not state a 2M lower bound.
- Y. Peng, G. Liu, arXiv:2610.40843v1 (29 Oct 2026). Their intro says "The 4 pi M bound is a theorem for the rotating
  Kerr [11] and Kerr-Newman families [13]", where [13] is Peng EPJC 2025. **This overstates the cited paper**, which
  is numerical and says so in its own abstract. The new results in this paper are for static spherical black holes
  only. They also construct static spacetimes satisfying WEC/NEC/SEC with T_min/M arbitrarily small.

## WHAT REMAINS OPEN

An analytic proof (or a counterexample) of: for all M > 0, a >= 0, Q with a^2 + Q^2 <= M^2, and every radius
r > r_+ where the prograde light-speed period T(r) of Peng eq. (5) is defined and positive, T(r) >= 4 pi M, with
equality approached only as (a, Q, r) -> (M, 0, M).

Equivalent form: the prograde equatorial critical impact parameter of KN satisfies b_pro >= 2M, or equivalently the
prograde light-ring angular velocity satisfies Omega_LR <= 1/(2M). This equivalence uses Hod 2011 and
Gallo-Villanueva 2015, but needs care at extremality, where the prograde light ring sits at r = M. Also open:
monotonicity of T_min/M in a/M and in Q/M.

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- Q = 0 (Kerr): proved (Hod 2011). T_min = 2 pi (r_ph^{3/2}/sqrt(M) + a), which is monotone in a and equals 4 pi M at a = M.
- a = 0 (Reissner-Nordstrom): T_min/M >= 8 pi, from closed forms (2505.23000 Table I). The d-dim static
  charged case has analytic monotonicity in Q (Peng-Liu 2510.04223v2).
- KN upper bound T_min <= 6 sqrt3 pi M: analytic (2505.23000v2).
- KN lower bound: numerical only. Peng 2025 used 3 slices. 2505.23000v2 Fig. 2 is a 2D scan. The minimum is
  approached at extremal Kerr.
- Unverified sanity check by this checker, not from the literature: on the extremal KN boundary with the light ring
  at r = M, Peng's eq. (5) gives T = 2 pi (2M^2 - Q^2)/a with a = sqrt(M^2 - Q^2). This is >= 4 pi M because
  (2 - x)^2 >= 4(1 - x) for x = Q^2/M^2. It is consistent with the conjecture but is not a proof.

## QUERIES RUN (all 2026-12-04)

1. WebSearch (extended): "Kerr-Newman lower bound orbital period 4πM Hod conjecture proof"
2. WebFetch arXiv abs 2503.21218; WebFetch arXiv abs 1201.0068
3. INSPIRE API: refersto:recid for 2503.21218 (2 citing), 1201.0068 (82 citing; full list reviewed),
   2505.23000 (3), 2506.21871 (0), 2510.04223 (1), 2504.09061 (1)
4. INSPIRE API: abstracts of the key citing records (time-to-mass papers, Revisiting fastest way, EPJC KN, 2610.40843)
5. WebSearch (standard): Hod "time-to-mass ratio" circular orbits conjecture black hole arXiv
6. WebFetch Springer EPJC 10.1140/epjc/s10052-023-11311-6 (redirect to login; not accessible)
7. Downloaded and pdftotext: arXiv 1201.0068, 2503.21218, 2505.23000v2, 2510.04223v2, 2610.40843v1, 2506.21871
   (2506.21871 PDF download failed / not a PDF; content known via INSPIRE abstract only)
8. Downloaded: 1911.12368 (Feng-Lu), 2001.00027 (Yang-Lu), 1911.02019 (Lu-Lyu); grep for KN/Hod/period
9. WebSearch (standard): "Kerr-Newman" equatorial circular photon orbit critical impact parameter lower bound "2M" prograde analytic
10. WebSearch (extended): minimum orbital period Kerr-Newman black hole proof 2026 arXiv
11. WebSearch (standard): "fastest way to circle" charged rotating black hole Kerr-Newman orbital period bound
12. Downloaded: 1910.04372, 2210.08509, 2602.09568; grep for impact parameter / bounds
13. Springer EPJC 2025 full text: curl (PDF and fulltext.html), WebFetch, epjc.epj.org (403), SCOAP3 API,
    EuropePMC: **all failed; EPJC full text NOT read**. Abstract obtained via INSPIRE/Crossref.
14. Semantic Scholar API: citations of DOI 10.1140/epjc/s10052-025-14828-0 (1: 2505.23000) and of arXiv:2503.21218
    (4: 2610.40843, 2510.04223, 2506.21871, 2504.09061)
15. WebSearch (standard): "The lower bound on the orbital period of Kerr–Newman black holes" Peng Eur. Phys. J. C 85 1113
16. WebSearch (standard): upper bound angular velocity light ring Kerr-Newman "1/2M" null circular geodesic universal bound
17. WebSearch (standard): Hod conjecture orbital period 4πM Kerr-Newman AI proof OR "proved" OR "counterexample" 2026
18. Downloaded: 1509.07379 (Gallo-Villanueva), 1901.02601 (Peng hairy Kerr)
19. arXiv API (export.arxiv.org): abs:"orbital period" AND abs:"Kerr-Newman"; abs:"minimum orbital period";
    abs:"fastest way to circle"; abs:"light ring" AND "Kerr-Newman" AND bound (0 hits);
    abs:"impact parameter" AND "Kerr-Newman" AND "lower bound" (0 hits)

Not done or not accessible: Google Scholar (no API access, not queried directly), zbMATH (physics topic, not
indexed meaningfully), MathOverflow and blogs (no relevant hits expected; the general web search surfaced none).
No AI-assisted claims on this problem were found.

## SOURCES CHECKED

- arXiv:1201.0068 (Hod 2011): conjecture eq. (37) T_inf >= 4 pi M; Kerr T_min monotone in a/M, so the Kerr case is done.
- arXiv:2503.21218v1 (Peng): numerical only; 3 slices; verbatim statement below.
- EPJC 85 (2025) 1113 (published Peng): abstract only (via INSPIRE). It says "numerically demonstrate" and
  "do not constitute a universal proof". Full text inaccessible.
- arXiv:2505.23000v2 (Liu-Peng-Huang-Yang, NPB 2026): KN upper bound proved analytically; KN lower bound numerical (Fig. 2).
- arXiv:2504.09061v3: withdrawn and merged into 2505.23000.
- arXiv:2506.21871 (Peng, 5D charged): static 5D; not KN.
- arXiv:2510.04223v2 (Peng-Liu, d-dim RN): analytic monotonicity in charge; calls the KN case examined (numerical).
- arXiv:2610.40843v1 (Peng-Liu, Oct 2026): calls the KN 4 pi M bound a "theorem" citing Peng EPJC. This is a
  mis-citation and contains no new KN proof. Static spherical results only.
- arXiv:1509.07379 (Gallo-Villanueva): T-critical points = circular null geodesics for any axisymmetric metric;
  the conjecture "has not yet been proven"; EMD/KK black-hole counterexample to the general conjecture.
- arXiv:1910.04372 (Hsiao-Lee-Lin): closed-form KN critical impact parameter; numerically |b_sc| decreases with Q;
  no 2M bound stated.
- arXiv:2210.08509 (Chen-Huang-Jiang): KN equatorial photon-orbit radii; extremal KN prograde orbit exists only
  for u < 1/4. No period bound.
- arXiv:2602.09568v2 (Li-Cheng-Yang 2026): reviews critical orbits incl. KN; no period bound found by grep.
- arXiv:1911.12368 (Feng-Lu): KN size inequalities (upper-type bounds; different shadow measure); not this bound.
- arXiv:1911.02019 (Lu-Lyu), arXiv:2001.00027 (Yang-Lu): static size bounds; note that Hod's R_sh >= 2M
  conjecture has a known counterexample (static case).
- arXiv:1901.02601 (Peng 2019): hairy Kerr; the extremal-period circle equals the null geodesic; no 4 pi M proof.
- Hod EPJC 83 (2023) 177 (naked singularities; abstract via INSPIRE): T/M -> 2 pi for super-spinning Kerr naked
  singularity, so the bound fails without a horizon. Not KN black holes.
- Hod PLB 864 (2025) 139430 (abstract): T_inf/M(r) >= 6 sqrt3 pi with the local mass M(r), spherical only.
- Hod 2305.04947 (EPJC 2023): Schwinger-discharge bound; unrelated regime.
- Mazharimousavi, Phys. Scripta 99 (2024) 105280 (abstract): static dirty black hole; not KN.
- Pradhan arXiv:1212.5758: KN Lyapunov/ISCO; T_timelike > T_photon; no 4 pi M bound.

## EXACT STATEMENT IN PRIMARY SOURCE (verbatim, arXiv:2503.21218v1)

Metric (eq. 1): Boyer-Lindquist KN, "rho^2 = r^2 + a^2 cos^2 theta, Delta = r^2 - 2Mr + a^2 + Q^2 ... The outer and
inner event horizon radius r_horizon of a Kerr-Newman black hole is given by the formula
r_horizon = M ± sqrt(M^2 - a^2 - Q^2)."

Definition of T(r): "As we are interested in the minimum orbital period, we focusing on objects approaching the
speed of light. ... At the light speed limit, there is ds^2 = 0 ... Setting the coordinate dphi = 2pi to represent a
full orbital period, and letting dt = T(r) denote the time period":
  -(1 - (2Mr - Q^2)/r^2) T(r)^2 - (4 pi a(2Mr - Q^2)/r^2) T(r) + 4 pi^2 [r^2 + a^2 + a^2(2Mr - Q^2)/r^2] = 0   (4)
"Solving this equation, we obtain the orbital period:
  T(r) = 2 pi [ sqrt(r^2 - 2Mr + a^2 + Q^2) - 2Ma/r + aQ^2/r^2 ] / [ 1 - 2M/r + Q^2/r^2 ]."   (5)

Bound: "These results suggest that Hod's conjure may be a general property for black holes spacetimes in the form:
T(r) ⩾ 4πM, (7) where the bound can be approached for the maximally rotating Kerr black hole."
Abstract: "we found a lower bound for the orbital period of Kerr-Newman black holes as T(r) ⩾ 4πM, where r is the
orbital radius, T(r) is the orbital period observed from infinity and M is the black hole mass."

Parameter range in the source: **not stated explicitly**. Only the slices (a = Q = 0.5, M from 0.707109 to 1),
(M = 1, Q = 0.5, a from 0.5 to 0.866015) and (M = 1, a = 0.5, Q from 0.5 to 0.866015) are tested. The quantity
actually computed is T_min = min over r > r_+ of T(r). The paper never states the domain of r, the ergoregion
treatment, or the sign of a. 2505.23000v2 adds: "Of the two algebraic branches, we take the branch, which gives the
shorter period for a >= 0."

Hod's original (1201.0068 eq. 37): "it is tempting to conjecture a general lower bound on orbital periods around
compact objects: T_inf >= 4 pi M, where M is the mass of the central object." Hod's Kerr formula (19) is
T(r) = 2 pi (sqrt(Delta) ∓ 2Ma/r)/(1 - 2M/r), with the upper sign for co-rotating orbits.

## NOTES

- Statement fidelity: the problem's parenthetical "(Kerr-Newman case: for all M > 0, a, Q with a^2 + Q^2 <= M^2, and
  all r > r_horizon at which T(r) > 0)" is the scout's interpretation, not the source. It is a reasonable
  formalization, but the orchestrator should fix the following:
  (i) a >= 0 versus |a|. For a < 0, eq. (5) is the retrograde branch, which has a larger period. The bound then
      plausibly still holds, but it should be stated.
  (ii) Inside the ergoregion (1 - 2M/r + Q^2/r^2 < 0) the root choice of eq. (4) must be specified. Both roots can
       be positive there; Hod notes T -> infinity at r -> 2M only for counter-rotating orbits. Stating the bound for
       the smallest positive root of the quadratic (4) is cleanest.
  (iii) At the ergosurface, eq. (5) is 0/0-type for the prograde branch. The quadratic form avoids this.
- Equivalence route (tractability): by Gallo-Villanueva 2015 and Hod 2011, min_r T = 2 pi b_pro (light-ring
  angular velocity). With the Hsiao-Lee-Lin relation b = a + r_ph^2/sqrt(M r_ph - Q^2), the problem reduces to a
  two-parameter algebraic inequality on the prograde light-ring radius. A clean analytic proof looks plausible.
  But the pointwise statement "T(r) >= 4 pi M for all r" is equivalent to the light-ring statement only if T has no
  smaller boundary or ergoregion values; at extremality r_ph -> r_+ = M.
- Risk of "already known": medium-low. The equivalent statement b_pro >= 2M (or Omega_LR <= 1/(2M)) for KN could be
  buried in the shadow/lensing literature. Searches for that phrasing found nothing (queries 9, 16, 19). Gallo and
  Villanueva explicitly called the conjecture unproven in 2015.
- Literature contamination: 2610.40843 (Oct 2026) calls the KN bound a "theorem". A future reader may cite this.
  The cited source (Peng EPJC 2025) is numerical by its own abstract. The checker could not read the EPJC full text,
  so it cannot exclude that the published version added an analytic argument. The abstract wording ("numerically
  demonstrate", "do not constitute a universal proof") argues against it. This is the main reason the confidence is
  med, not high.
- The general (non-KN) conjecture is false. Gallo-Villanueva give an EMD black-hole counterexample, Hod gives naked
  singularities with T/M -> 2 pi, and Peng-Liu 2610.40843 give static energy-condition-satisfying examples with
  T_min/M -> 0. Any write-up must restrict the claim to KN.
