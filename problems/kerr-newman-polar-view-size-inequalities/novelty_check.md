# Novelty re-check (method mode): kerr-newman-polar-view-size-inequalities

Date: 2026-12-10 (lit-checker, ORCHESTRATOR section 6.2, heavy tier). Claimed proof checked: attempts/solverC.md.

```
VERDICT: NEW (confidence med)
  No prior analytic proof of X, Y, Z >= 1 for Kerr-Newman at theta_0 = 0 was found. That includes the q = 0 (Kerr)
  special case, which the source also treated only numerically. The source explicitly calls the general proof
  "formidable" and verifies Sec. 4.1 by contour plots.
  The result is NOT a corollary of any known theorem we found. All existing proofs of the size chain
  (Yang-Lu 2001.00027, Hod 1701.06587 / 2012.03962 / 2603.03421, Lu-Lyu 1911.02019, Cvetic-Gibbons-Pope) are for
  static, spherically symmetric spacetimes. They do not apply to the stationary KN metric or to the polar-view
  "size" definitions of Feng-Lu.
  CAVEAT, which matters for scoring: the method is elementary. Parametrize by r = r_ph, eliminate a^2 via the
  cubic, square once, and use a bound linear in q^2. One ingredient is already in the literature: the outer
  polar photon orbit lies in [1, 3]M (Chen-Huang-Jiang 2210.08509, stated from plots, no proof). The sharper
  [2m, 3m] is a two-line IVT. The novelty is real but small: a closed gap left by the source paper, not a deep
  theorem.
```

## CITATION(S)

- Feng, Lu, "On the Size of Rotating Black Holes", EPJC 80 (2020) 551, arXiv:1911.12368 (v1 only; re-read 2026-12-10).
  - p.13, after (2.33): "The general proof appears to be formidable, and we shall verify them with explicit examples".
  - Sec. 3.1 (Kerr, theta_0 = 0): "We do not have a clever analytical way to demonstrate this, but it can be easily
    seen by numerical plots". This sentence is about monotonicity, and the Kerr X, Y, Z >= 1 also rest on plots
    plus expansions.
  - Sec. 4.1 (KN polar): numerical contour plots only. Analytic statements in the paper exist only for extremal
    or special one-parameter cases (e.g. lines 1115, 1293, 1355 of the pdftotext dump, in other sections).
- Chen, Huang, Jiang, "Radii of spherical photon orbits around Kerr-Newman black holes", PRD 107 (2023) 044066,
  arXiv:2210.08509, Sec. "Polar orbits".
  - Gives the same cubic x^3 - 3x^2 + (u+2w)x + u = 0 (u = a^2/M^2, w = q^2/M^2), the trigonometric closed form
    for x_out, and the claim 1 <= x_out <= 3 (from plots).
  - No size inequalities. This is the only prior appearance of the "r_ph <= 3m" lemma for KN polar orbits that we
    found. It is weaker than solverC's 2m <= r_ph and is not proved there.

## WHAT REMAINS OPEN (after the claimed proof, if it verifies)

- Monotonicity of X, Y, Z in lambda at fixed sigma (KN) and in lambda for Kerr. The source gives numerics only.
- The theta_0 = pi/2 (equatorial) KN case: a quartic, piecewise in r_+.
- The Kerr general-theta_0 case: a sextic.
- The Kerr-Sen and Kerr-Cvetic-Youm cases.
- The general stationary conjecture.

## BEST KNOWN BOUNDS / PARTIAL RESULTS (literature)

- Static/spherical chain: proved by Yang-Lu (2001.00027). Hod proved r_ph <= 3M (1701.06587) and lower bounds on
  photon-sphere and shadow radii (2012.03962, 2311.17462, 2603.03421). Several 2026 static papers (2603.01937,
  2601.01451, 2601.07289, 2606.27795, 2607.11840) are also static only.
- Kerr/KN polar view: only closed forms for r_ph (Feng-Lu (3.10), (4.9); Chen et al. (30)), small-lambda
  expansions, and plots.

## Method-specific search results

1. The lemma "2m <= r_ph <= 3m on the axis". Chen et al. 2023 state 1 <= x_out <= 3 from Fig. 1. The Kerr value
   1+sqrt2 <= r <= 3 for polar orbits is classical folklore (Teo 2003-type Kerr spherical-orbit literature).
   No source states the KN lower bound 2m. This is an elementary lemma either way, and is not a novelty driver.
2. The a^2 elimination identities (R_ph^2 = 2r(2mr-q^2)/(r+m), R_sh^2 = 4r^2(2mr-q^2)/((r+m)(r-m))). Not found in
   any searched source. Feng-Lu and Chen et al. instead use the trigonometric root formula.
3. The reductions "X, Y <=> r <= 3m" and "Z <=> quadratic in q^2". Not found.
4. The bounds 3sqrt3 M >= R_sh, R_sh >= sqrt3 R_ph and 2R_ph >= 3R_+ for Kerr or KN at any viewing angle. Not found
   proved. Every search returned only static proofs or numerical verification. 2601.09655 (Kerr shadow surrogate)
   and 1909.08039 (EHT axis-observer formula) give polar Kerr radii but no inequality proof (abstract-level check).
5. AI-assisted claims (GitHub, Zenodo, news). None found for this problem. The Nov 2026 "Claude solved two black
   hole physics problems" reports (eWeek, Science News) concern the Hawking-Page transition and the modular
   bootstrap, so they are unrelated.

## QUERIES RUN (all 2026-12-10)

1. INSPIRE API refersto:arxiv:1911.12368. **Blocked (proxy 403, host not allowed this session).** The 2026-12-05
   lit_check.md did use INSPIRE (60 citers).
2. Semantic Scholar API: citations of arXiv:1911.12368. Succeeded after a retry and returned 57 citers (listed
   below).
3. Semantic Scholar API: citations of arXiv:2210.08509. **Failed (HTTP 429); not used.**
4. arXiv API:
   - abs:shadow AND abs:Kerr-Newman AND abs:bound (14 hits)
   - abs:polar AND abs:shadow AND abs:Kerr-Newman
   - abs:shadow AND abs:"upper bound" AND abs:rotating
   - abs:photon AND abs:Kerr-Newman AND abs:inequality (only 1911.12368 and 2010.02754)
   - abs:"rotating black holes" AND abs:size AND abs:inequalities (only 1911.12368)
   - abs:"polar photon" AND abs:Kerr
   - abs:Hod AND abs:shadow AND abs:bound
   - au:Hod AND abs:shadow
   - au:Hod AND abs:photonsphere
   - au:Hod AND abs:polar
   - au:Lu_H AND abs:size AND abs:"black hole"
   - abs:"spherical photon orbits" AND abs:"Kerr-Newman"
   - abs:"shadow radius" AND abs:"Kerr-Newman" AND (monoton OR decreas) (0 hits)
5. arXiv API id_list abstracts: 2412.12665, 2602.04502, 2509.06244, 2404.17277, 2210.08509, 2405.05077, 2202.09126.
6. WebSearch:
   - Hod polar photon orbits Kerr-Newman black hole radius bound analytic
   - (extended) "shadow" "polar observer" Kerr-Newman radius "3\sqrt{3}" upper bound proof decreasing spin charge
   - "Schwarzschild" largest shadow rotating black holes bound proof Kerr-Newman "3\sqrt{3}M" shadow upper bound theorem
   - Kerr-Newman polar shadow radius analytic "r_{ph}" cubic "a^2 m" Feng Lu inequality proved analytically
   - "On the size of rotating black holes" conjecture proof OR proved OR analytic 2025 OR 2026
   - photon sphere area horizon area "A_{ph}" "A_{sh}" rotating Kerr-Newman bound proof "36\pi M^2" stationary
   - Kerr black hole shadow observed from pole radius "2(1+\sqrt{2})" polar orbit monotonically decreases spin analytic
   - github OR zenodo "Kerr-Newman" "polar" "size inequalities" Feng Lu proof Lean OR AI
   - AI proof open problem black hole shadow inequality "Kerr-Newman" 2026 GPT-5 OR Gemini OR Claude OR AlphaEvolve
7. Full text: arXiv pdf 1911.12368 and 2210.08509 (pdftotext, grep for proof/analytic/polar).
8. WebFetch arXiv abs 2601.09655.

Not accessible or not done:
- Google Scholar: no API.
- zbMATH: physics topic, not meaningfully indexed.
- Hexagon: no search endpoint known.
- INSPIRE: blocked in this session.
- MathOverflow and blogs: no hits surfaced through the general web searches.
- The EPJC published text: not re-read. INSPIRE (05 Dec) listed no erratum.

## SOURCES CHECKED

- 1911.12368 (Feng-Lu): the source; numerics only for KN polar. "Formidable" quote confirmed.
- 2210.08509 (Chen-Huang-Jiang): same cubic plus closed form; 1 <= x_out <= 3 from plots; no size inequalities.
- 2001.00027 (Yang-Lu): spherical proof of the chain; no rotation.
- 1911.02019 (Lu-Lyu): static conjecture.
- 1701.06587 and 2012.03962 (Hod): static upper and lower photon-sphere bounds.
- 2603.03421 (Hod, shadows): static lower bound.
- 2311.17462 (Hod): static or traceless.
- 2603.09816, 2601.07289, 2601.01451, 2603.01937: static or higher-dimensional bounds; no rotation.
- 2412.12665: photon-region boundary in generic stationary spacetimes; no size bounds.
- 2602.04502: topology of the KN and Kerr-Sen trapped set; no size bounds.
- 2509.06244: conditions for shadow formation; no bounds.
- 2404.17277: KN spherical orbits (Mino); no inequalities.
- 2405.05077: gravitational decoupling deformations; numerics.
- 2202.09126: conformal Killing tensors and photon surfaces; no size bounds.
- 2601.09655: Kerr shadow surrogate; no proof of polar bounds (abstract only).
- 2611.40812: rotating Horava shadow area increases with spin; a different theory.
- The 57 Semantic Scholar citers of 1911.12368 were checked by title. They are EHT constraints, modified-gravity
  shadows, photon-surface uniqueness (2601.00565, 2508.06099, 2401.14116, 2402.03266, 2208.02690) and
  similar. None claims a proof of the rotating size inequalities. Not every abstract was read.
- eWeek and Science News, Nov 2026 Anthropic black-hole claims: unrelated problems.

## NOTES

- Statement fidelity. solverC attacks the frozen statement in statement.md, which matches Feng-Lu (2.33), (4.5),
  (4.7). The method-level claims checked out against the source: same cubic as Chen et al. (26) after rescaling;
  extremal Kerr (X, Y, Z) = (1.07616, 1.06680, 1.23184) matches Feng-Lu (3.12)-type values.
- Because the Kerr polar case (q = 0) was also only numerical in the source, the proof also closes Sec. 3.1's
  inequality claim. It does not close the monotonicity claim.
- The novelty is honest but small. Expect a reviewer to call it "a straightforward exercise once r_ph is used as the
  parameter". Its value rests on the source explicitly leaving it open. The monotonicity variant or the equatorial
  case would be more substantive follow-ups.
- Confidence is med, not high: INSPIRE forward citations could not be re-traced today (blocked), and
  Semantic Scholar for 2210.08509 hit a 429. However, the 05 Dec INSPIRE trace of 60 citers plus today's Semantic
  Scholar list of 57 citers agree that there is no resolution.
