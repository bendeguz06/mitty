# Novelty check: kerr-newman-lyapunov-entropy-bound (ORCHESTRATOR 6.2)

Date: 2026-12-05 (lit-checker, novelty mode). Builds on `lit_check.md` (2026-12-04), which is not repeated here.

```
VERDICT (A) sharp KN bound 27 lambda^2 (r_+^2 + a^2) <= 4 at every r0 > r_+ (so lambda^2 <= 4pi/(27S)
    on both equatorial rings, equality only at a=q=0, r0=3m), implying GKR eq. 5.6:
    NEW (confidence medium-high). No proof, and no statement for rotating BHs, of lambda^2 <= 4pi/(27S)
    or of lambda^2 <= pi/(4S) was found. Only GKR's numerical "confirmation" of 5.6 exists.
    Not an easy corollary of a published result. Gallo-Madler's proof of 4pi/(27S) is for static
    spherically symmetric BHs only. It uses r_gamma >= 3 r_H/2 (Hod) together with
    lambda <= 1/(sqrt3 r_gamma) evaluated at the photon sphere. That gives the a=0 slice, but S is not
    a function of r_H when a != 0, and their argument does not extend.
    The slices already settled (credit these): q=0 (Kerr) is elementary (lit_check: lambda^2 <= 1/(27m^2)),
    and a=0 (RN) is Gallo-Madler eq. 3.32. The solver's method needs no photon-ring equation: the KN
    lambda^2 depends on a only through r0, and the proof is a bound of the RN-form function at every r0 >= m,
    combined with S/pi <= 4m^2 - 2q^2. This method was not found anywhere.
VERDICT (B) lambda^2 <= 1/(16 m^2) for all r0 >= m (hence GKR 5.6, since S/pi <= 4m^2):
    NEW as a written statement, but TRIVIAL (an elementary observation). It deserves at most a remark.
    Its main content is that GKR 5.6 is a weak conjecture. The two inputs are the Kerr-only mass
    bound 1/(27m^2) (implicit in GKR eq. 4.68, made explicit in lit_check) and the standard S <= 4 pi m^2
    (the area bound for Kerr-Newman, i.e. Hawking's area bound for a single KN hole). Sanity grid
    (this check, 2000x500): max m^2 lambda^2 = 0.0393 at r0 = 2.85m, q^2 = 0.818m^2.
    That is below 1/16 = 0.0625 and above 1/27 = 0.0370, consistent with lit_check.
    The same grid gives max 27 lambda^2 (4m^2 - 2q^2) = 4.000, attained only at q=0, r0=3m.

PRIOR WORK TO CREDIT:
  - Giataganas-Kehagias-Riotto, JHEP 09 (2024) 168, arXiv:2403.10605: conjecture 5.6, KN formula 4.81,
    Kerr formula 4.68, Schwarzschild identity lambda^2 = 4pi/(27S) (4.51).
  - Gallo-Madler, EPJC 85 (2025) 299, arXiv:2412.10328v3: lambda^2 <= pi/(3S) (3.30) and 4pi/(27S) (3.31-3.32)
    for static spherical BHs. They explicitly pose the rotating case as open (Sec. 3 end; conclusions).
  - Hod, arXiv:2311.17462 / 2012.03962: lower bounds on light-ring radii, used by Gallo-Madler for the RN slice.
  - Cardoso et al. / Dolan (1007.5097) / Li-Lee-Guo-Chen (2105.14268): eikonal QNM-Lyapunov correspondence
    for Kerr/KN. This makes the result a bound on eikonal Im(omega) (context only).
```

## Queries run (all 2026-12-05)
1. WebSearch (extended): Lyapunov exponent circular null geodesic Kerr-Newman upper bound entropy rotating black hole proof
2. WebSearch: Hod upper bound Lyapunov exponent null circular geodesic black hole "1/(3\sqrt{3}M)" OR "universal" bound
3. Semantic Scholar API: citations of arXiv:2412.10328 (18 results)
4. INSPIRE API: refersto:recid:2859446 (= 2412.10328), 26 results
5. INSPIRE API: refersto:recid:2769487 (= 2403.10605), sorted most recent, 31 results (same set as on 2026-12-04, no new citers)
6. INSPIRE API: abstracts of 2610.17273, 2608.18436, 2512.22834, 2505.01848
7. WebSearch: Kerr black hole Lyapunov exponent equatorial photon orbit maximum Schwarzschild "1/(3\sqrt{3}M)" bound eikonal quasinormal damping rate rotating
8. WebSearch: Hod "Lyapunov exponent" photonsphere upper bound black hole mass inequality arXiv
9. WebSearch: Kerr-Newman eikonal quasinormal mode imaginary part upper bound area OR entropy analytic inequality
10. WebSearch (extended): "Lyapunov exponent" "photon ring" rotating black hole bound "Bekenstein-Hawking entropy" conjecture proved Kerr-Newman 2026
11. WebSearch: AI proof Giataganas Kehagias Riotto entropy bound Lyapunov photon ring Kerr-Newman inequality
12. WebSearch: Kerr-Newman null circular orbit Lyapunov exponent "λ" "1/(4M)" OR "1/(3√3M)" maximum over spin and charge eikonal damping bound mass
13. arXiv API: au:Hod AND (abs:photonsphere OR abs:"null circular" OR abs:Lyapunov), 15 results
14. arXiv API: abs:Lyapunov AND abs:"Kerr-Newman" AND (abs:null OR abs:photon), 8 results
15. arXiv API: abs:Lyapunov AND abs:entropy AND (abs:"photon ring" OR abs:"photon sphere"), 12 results
16. Full-text grep (pdftotext) of 2412.10328v3, 2610.30736v1, and 2605.29923 for entropy, area, Kerr-Newman, and 27.

Not accessed: Google Scholar "cited by" (no direct access; INSPIRE and Semantic Scholar used instead). zbMATH is not relevant
for this physics topic. MathOverflow and blogs produced no hits in the general searches.

## Sources checked
- arXiv:2412.10328v3 full text, lines around eqs. 3.28-3.32 and the conclusions. 4pi/(27S) is proved only for static spherical BHs
  with |r^3 p_r| decreasing. The sentence "they showed that (3.28) holds for the whole Kerr-Newman family" refers to GKR's
  numerical check. One web-search summary misattributed a KN proof to this paper. Reading the text shows it does not contain one.
  The rotating case is explicitly listed as open.
- arXiv:2610.30736 (Lee-Gwak, Oct 2026) full text: eq. 108 bounds lambda by a local expression in the mass functions M, N and in a at the ring.
  Equality holds in vacuum (Kerr). There is no entropy, area, or global-mass bound, and KN is not treated explicitly. Not prior art for A or B.
- arXiv:2605.29923 (Giataganas et al., May 2026): lambda = kappa_ind (saturation of the chaos bound). It mentions the Bekenstein information bound,
  not Bekenstein-Hawking S. No lambda-S inequality.
- arXiv:2610.17273 (EGB null-energy bounds): static spherical, n >= 5. Not relevant.
- arXiv:2608.18436 (n-dim static bounds): static spherical. Not relevant.
- arXiv:2512.22834: MSS chaos bound for massive particles (Kiselev). Not relevant.
- arXiv:2505.01848, 2504.07906, 2512.20802: geometric light-ring and SDL papers for axisymmetric spacetimes. No lambda-S bound.
- arXiv:2109.07341 (Kan-Gwak): charged massive particle MSS bound in KN. Not relevant.
- arXiv:1212.5758 (Pradhan): KN null-orbit Lyapunov formula. No bound.
- arXiv:2105.14268, 1007.5097: eikonal correspondence. No bound on Im(omega) in terms of S or m.
- Hod arXiv listing (13): light-ring radius bounds (1701.06587, 2012.03962, 2311.17462), "fastest way to circle" (1201.0068, orbital period). No Lyapunov bound.
- arXiv:2603.12756, 2609.11525, 2505.11629: KN-variant geodesic papers. Abstracts have no bound.
- No AI-assisted claim regarding this bound was found.

## Notes
- The KN lambda^2 formula (GKR 4.81) is exactly the RN-form function of (r0, q) and does not contain a explicitly. Rotation
  enters only through r0 and S. So (A) is "RN-form function bound at all r0 >= m" plus "S/pi <= 4m^2 - 2q^2".
  The second ingredient follows from r_+^2 + a^2 = 2m r_+ - q^2 and is elementary. Its novelty rests on the
  polynomial SOS-type identity, which is not found in the literature.
- Novelty is real but modest. Notability is low to moderate: it answers the explicit Gallo-Madler question for the KN family only.
