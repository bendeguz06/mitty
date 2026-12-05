# Literature check: kerr-newman-polar-view-size-inequalities

Date of check: 2026-12-05 (lit-checker, Mitty section 3)

```
VERDICT: OPEN (confidence med) in the literature: no published analytic proof of X, Y, Z >= 1 for
         Kerr-Newman at theta_0 = 0 (polar observer), and no counterexample. Only the source's own
         numerical contour plots exist.
         CAVEAT (important for scoring): the problem looks ELEMENTARY. The lit-checker's quick
         unaudited reduction (below) gives X and Y in a few lines and Z via a two-variable polynomial
         inequality. Treat it as an easy folklore-level target, not as evidence that the problem is hard.
```

## CITATION(S)

- X.-H. Feng, H. Lü, "On the Size of Rotating Black Holes", EPJC 80 (2020) 551, arXiv:1911.12368 (v1 only).
  This is the source. KN theta_0 = 0 is in Sec. 4.1, eqs. (4.5)-(4.11). The verification is numerical ("Our numerical
  contour plots indicate..."). The paper says "The general proof appears to be formidable". The Kerr
  monotonicity is also numerical ("We do not have a clever analytical way to demonstrate this").
- H. Lü, H.-D. Lyu, "Schwarzschild black holes have the largest size", arXiv:1911.02019: static chain (1.4) proposed.
- R.-Q. Yang, H. Lü, "Universal bounds on the size of a black hole", EPJC 80 (2020) 949, arXiv:2001.00027. They prove the
  area chain 9A_H/4 <= A_ph <= A_sh/3 <= 36 pi M^2 in spherical symmetry under energy conditions. The source of
  this problem cites it as [37]. It does not treat rotation.

## WHAT REMAINS OPEN

(Main) For m = 1, a, q >= 0, a^2 + q^2 <= 1, with r_ph the largest root of r^3 - 3r^2 + (a^2+2q^2) r + a^2:
  4(r_ph^2 + a^2) >= 9(r_+^2 + a^2),
  (6 r_ph^2 - 4q^2 r_ph - 2a^2)/(r_ph - 1) >= 3(r_ph^2 + a^2),
  (6 r_ph^2 - 4q^2 r_ph - 2a^2)/(r_ph - 1) <= 27,
with equality iff a = q = 0. Only the first one (Z) has real content; see NOTES.
(Stronger, same source, numerical only) Monotonicity: X, Y, Z non-decreasing in a at fixed q. Also in lambda at
fixed sigma (Kerr: in lambda). Our scratch grid also shows they are non-decreasing in q at fixed a.
(Harder sibling, numerical only) The theta_0 = pi/2 version (Sec. 4.2, quartic (4.12), two-ring R_ph and R_sh,
r_ph^- replaced by r_+ when inside the horizon). Also the Kerr-Sen and Kerr-Cvetic-Youm polar and equatorial
versions (Secs. 5-6), and the Kerr general-theta_0 version (Sec. 3.3, sextic).

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- Literature: spherical symmetry is proved (2001.00027, and later static works 2603.01937, 2603.03421,
  2606.27795, 2607.11840: all static only). For Kerr and KN there are only closed forms (3.10), (4.9), (4.11), the
  expansions X, Y, Z = 1 + O(lambda^2), and plots.
- Lit-checker sanity reduction. This is NOT from the literature, is unaudited, and is grid-checked only.
  Parametrize by r = r_ph. Then a^2 = r(3r-r^2-2q^2)/(r+1), R_ph^2 = 2r(2r-q^2)/(r+1) and
  R_sh^2 = 4r^2(2r-q^2)/(r^2-1), so Y^2 = 2r/(3(r-1)). We have p(2) = 3a^2+4q^2-4 <= 0, p(3) = 4a^2+6q^2 >= 0, and
  p' > 0 on [2, inf), so r in [2, 3]. Then (Y) <=> r <= 3, and (X) <=> (r-3)(8r^2-3r-9) - 4q^2 r^2 <= 0, which holds.
  For (Z), with Q = q^2, after squaring:
  D = 4r^2(3-r)(17r+33) + 8rQ(4r^2-9r-45) + Q^2(r+9)^2 >= 0. Using Q <= r(3-r)/2 gives
  D >= 4r^2(3-r)[17r+33 + t(4r^2-9r-45)] with t in [0,1], and both endpoint values are positive for r in (1, 3].
  A 300x300 (lambda, sigma) grid check confirms the identities and that sign(D) matches Z >= 1.

## QUERIES RUN (all 2026-12-05)

1. curl arXiv PDF 1911.12368 (v1; v2 does not exist) + pdftotext; read Secs. 1-4 in full.
2. INSPIRE API: arxiv:1911.12368 -> recid 1767648, citation_count 60; refersto:recid:1767648 (all 60 titles
   reviewed; abstracts read for 2611.40812, 2606.27795, 2601.00565, 2405.05077, 2108.02415, 2107.08352, 2007.14121,
   2001.00027).
3. INSPIRE API: refersto 2001.00027 (36 citing) and 1911.02019 (71 citing), filtered on rotat/Kerr/stationary/size/
   bound/inequal/spin. Abstracts read for 2607.11840, 2111.04912, 2603.01937, 2603.03421.
4. Semantic Scholar API: citations of arXiv:1911.12368. **Failed (HTTP 429, twice); not used.** INSPIRE was used instead.
5. arXiv API (export.arxiv.org, sorted by date): abs:"size of a black hole"; abs:"size of black holes";
   all:shadow AND "photon sphere" AND universal AND rotating; abs:shadow AND "Kerr-Newman" AND "upper bound";
   abs:"shadow radius" AND bound AND rotating; abs:"polar observer" AND "Kerr-Newman";
   all:shadow AND Kerr-Newman AND inequalities (only hit: 1911.12368 itself).
6. WebSearch (extended): Kerr-Newman polar observer shadow radius photon orbit inequality proof "3\sqrt{3}M" horizon size bound rotating black hole
7. WebSearch (standard): "On the size of rotating black holes" Feng Lu inequalities proof Kerr-Newman
8. WebSearch (standard): Hod polar shadow Kerr-Newman black hole analytic bound shadow radius spin charge monotonic decreasing
9. WebSearch (standard): photon sphere area horizon area inequality "9/4" rotating black hole Kerr proof Yang Lu conjecture
10. WebSearch (standard): Feng Lü size inequalities rotating black holes X Y Z >= 1 analytic proof Kerr-Newman 2024 OR 2025 OR 2026
11. WebSearch (standard): AI proves black hole shadow inequality Kerr-Newman conjecture GPT OR Gemini OR AlphaProof 2026

Not done or not accessible: Google Scholar (no API), zbMATH (physics topic; not indexed meaningfully),
MathOverflow and blogs (no hits surfaced in the general searches). The EPJC published version was not read. The
arXiv v1 is the only version, so a published-version erratum cannot be excluded, but none is listed on INSPIRE.
No AI-assisted claims were found.

## SOURCES CHECKED

- arXiv:1911.12368 (Feng-Lü): source. Numerical verification only. Verbatim statement in statement.md.
- arXiv:2001.00027 (Yang-Lü): spherical proof of the area chain; no rotating case.
- arXiv:1911.02019 (Lü-Lyu): static conjecture; Schwarzschild largest.
- arXiv:2606.27795, 2603.01937, 2603.03421, 2607.11840, 2601.01451, 2601.07289, 2508.19823, 2012.03962,
  2311.17462: static/spherical bounds on photon sphere and shadow radii; none rotating.
- arXiv:2611.40812: rotating Horava shadow area can increase with spin (different metric and measure);
  irrelevant to KN.
- arXiv:2210.08509 (Chen et al.): radii of KN spherical photon orbits. Root counting, no size inequalities.
- arXiv:2110.04610, 2002.04280 (photon regions/umbilic conditions): structural results, no size bounds.
- arXiv:2108.02415, 2405.05077, 2107.08352, 2007.14121: shadow phenomenology; no proof.
- arXiv:2512.06918 (angular-momentum Penrose inequality, surfaced by search): concerns mass, area and J; not
  this chain.
- Remaining 1911.12368 citers (EHT-constraint and dark-matter shadow papers): cite it as background only, judging
  by titles. Not all abstracts were read.

## NOTES

- Statement drift risk: "size" here means the theta_0 = 0 measures (entropy radius R_+, R_ph = sqrt(r_ph^2+a^2),
  round shadow radius). Do NOT mix with the area-based Yang-Lü chain or the theta_0 = pi/2 "shortest diameter"
  measure. The scout's statement matches the paper's eqs. (2.33), (4.3), (4.5), (4.7) exactly.
- Domain: (lambda, sigma) in [0,1]^2 equals {a, q >= 0, a^2+q^2 <= 1}; the sign of a and q is irrelevant.
  At lambda = 1 (extremal) r_ph in [2, 1+sqrt2] stays well-defined.
- Tractability: elementary, and X and Y are essentially trivial (Y <=> r_ph <= 3m). Z is the only real content and
  appears to be one squaring plus a linear-in-Q estimate. Novelty value is low ("easy corollary" risk at the
  novelty re-check). A more substantial target in the same paper is the monotonicity variant (M) for Z, or the
  equatorial theta_0 = pi/2 KN version (quartic, piecewise definition).
