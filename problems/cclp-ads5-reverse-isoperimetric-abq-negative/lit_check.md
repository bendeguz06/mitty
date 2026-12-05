# Literature check: cclp-ads5-reverse-isoperimetric-abq-negative

Date of check: 2026-12-05 (lit-checker, Mitty section 3)

```
VERDICT: OPEN (confidence med). No proof and no counterexample found for the D = 5 CCLP black hole with
         g > 0 and abq < 0. The most recent relevant paper (arXiv:2612.00142, 30 Nov 2026) explicitly leaves
         the D = 5 rotating case open. Also note: the abq >= 0 "analytic proof" of CGKP 2011 was never
         published, so even that case is a claim, not a checkable theorem.
```

## CITATION(S)

- Cvetic, Gibbons, Kubiznak, Pope, arXiv:1012.2888, PRD 84 (2011) 024037. Conjecture (Sec. 4.2). Sec. 4.2.3: for
  CCLP, "analytical proof that R >= 1 in the case that the product abq is non-negative. Numerical investigations
  indicate that R >= 1 also if abq is negative." g = 0 ungauged CCLP "verified explicitly" (not shown).
  Thermodynamic data eq. (3.37)-(3.40).
- Chong, Cvetic, Lu, Pope, hep-th/0506029. The solution; r+ = "largest positive root of Delta_r = 0"; naked-CTC
  avoidance requires B_phi, B_psi >= 0 outside the horizon, worked out only for the supersymmetric case.
- Amo, Frassino, Hennigar, arXiv:2307.03011 (PRL 2023). Supplement E: same V, A as the scout record; stresses that
  r+ must be the largest root of Delta_5 (eq. 44). Numerical: RRII (which implies RII) on ~1e5 random CCLP sets;
  intermediate conjecture on ~1e7 sets; no violations. No proof.
- Goldstein, Jejjala, Nampuri, arXiv:2612.00142 (30 Nov 2026). D = 7 gauged sugra counterexamples with R -> 0
  (mechanism: 1/g pole from the g-linked D = 7 Chern-Simons/self-duality coupling). Supplement S6: mechanism "does
  not extend directly" to AdS5 minimal / U(1)^3 (CS couplings independent of g; V smooth in g^2). Expansion at
  a/r+ = b/r+ = eps: R^12 = 1 + 2 e5^2 eps^2 + O(eps^4). "This ... does not establish the RII in other regimes of
  the five-dimensional rotating solutions." 0 citing papers on INSPIRE as of today.

## WHAT REMAINS OPEN

For all r+ > 0, g > 0, a^2 g^2 < 1, b^2 g^2 < 1, abq < 0, with r+ the outer horizon (equivalently T >= 0, see
statement.md), A > 0 (and V > 0): (2V/pi^2)^3 >= (A/(2pi^2))^4, with V, A as in statement.md. Also unpublished
(hence effectively unverified): abq >= 0 with g > 0, and g = 0 with abq < 0.

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- q = 0 (Kerr-AdS5): proved, CGKP Sec. 4.2.1 (R as function of a single variable, monotone).
- abq >= 0: claimed proof, unpublished (CGKP 2011).
- g = 0, all signs: claimed explicit verification, unpublished (CGKP 2011).
- Numerics: CGKP (unspecified), AFH 2023 (~1e5 sets for RRII), this checker (5.6e5 admissible random points with
  abq < 0, incl. near a -> 1/g, b << a, small and large g; min R = 1.0000 attained only near Schwarzschild).
- Perturbative: GJN 2026 small-rotation expansion is positive at leading order (sign-of-q independent).

## KNOWN COUNTEREXAMPLES TO THE RII (none in this family)

- Super-entropic (ultraspinning a -> l, noncompact horizon) limits: Hennigar-Kubiznak-Mann 1411.4309; Hennigar-
  Kubiznak-Mann-Musoke 1504.07529 (includes ultraspinning CCLP: R < 1); 1611.02324, 1912.03576, 2104.10476,
  2609.14108 (calls ultraspinning doubly-rotating 5D minimal sugra "the most complicated superentropic system so
  far found"). These are NOT members of the compact CCLP family (Xi_a > 0); they are a different solution obtained
  by a singular limit with phi rescaling. Relevance: suggests the region a g -> 1 is where to look for violations,
  but for q = 0 the compact family satisfies R >= 1 all the way to a g -> 1.
- Charged BTZ (D = 3), Horndeski (1705.08970), torus-like (2306.01030), Horava-Lifshitz (2103.04365): other theories.
- D = 7 gauged sugra with compact horizons: 2612.00142 (first counterexamples with compact horizons, causal exterior,
  T > 0, V > 0). Caveat stated there: uses the conventional variation of g that also varies linked matter couplings.
- "Johnson" literature: C.V. Johnson 1906.00993 (instability of super-entropic black holes); also Appels-Cuspinera-
  Gregory-Krtous-Kubiznak 1911.12817 ("Are superentropic black holes superentropic?"). Both concern
  super-entropic/ultraspinning or BTZ objects, not CCLP.

## CLAIMED GENERAL PROOFS (do not cover this case)

- N. Kumar, arXiv:2508.13235v4 (2025-26), "geometric-analytic proof ... in Einstein gravity": restricted to Einstein
  (and a static fixed-charge Einstein-Maxwell check) within a Sherif-Dunsby rigidity class; does not treat CCLP or
  Chern-Simons theories. Would be contradicted if extended to D = 7 sugra.
- N. Kumar, arXiv:2606.28427v2: conditional ("If the stationary boundary Hessian is non-negative along this
  comparison ..."). No CCLP computation.
- Mann-Pourhassan-Dehghani 2609.14108: conjectures, evidence; no CCLP abq < 0 statement.
- Bakhtiarizadeh 2512.07825: new inequality 4 pi J^2/(3MV) < 1; RRII + it => RII; not tested on CCLP.

## QUERIES RUN (all 2026-12-05)

1. INSPIRE API: arxiv:1012.2888 -> recid 881245 (788 citations); refersto:recid:881245, all 790 records listed,
   grepped titles for isoperim|super-entrop|five|5D|AdS5|gauged|Chong|volume/entropy inequal|bound|counterex|violat.
2. INSPIRE API: abstracts of 2612.00142, 2609.14108, 2606.28427, 2508.13235, 2504.17941, 2209.09031, 1502.06755,
   1611.02324, 2611.13074, 2611.41150, 2307.03011, 2512.07825, 2601.22565.
3. INSPIRE API forward citations: 2307.03011 (18, all listed), 2612.00142 (0), 2609.14108 (1),
   hep-th/0506029 (482; grepped for isoperimetric/entropy bound/super-entropic/thermodynamic volume: 4 hits, all known).
4. Downloaded + pdftotext + grep: 1012.2888, 2307.03011, 2612.00142, 2609.14108, 2508.13235, 2606.28427,
   1504.07529, 1912.03576, hep-th/0506029, Amo RII review (yukawa.kyoto-u.ac.jp PDF).
5. arXiv API: all:"reverse isoperimetric" sorted by date (40 most recent, through 2026-11-30).
6. arXiv API: abs:isoperimetric AND abs:supergravity (8 hits, all reviewed by title).
7. Semantic Scholar API: paper lookup arXiv:1012.2888 -> HTTP 429 (rate limited; NOT accessed).
8. zbMATH API: "reverse isoperimetric black hole" (returned unrelated/irrelevant; physics topic poorly indexed).
9. WebSearch (extended): reverse isoperimetric inequality five-dimensional gauged supergravity charged rotating black
   hole abq negative proof.
10. WebSearch (standard): "reverse isoperimetric" Chong-Cvetic-Lu-Pope black hole thermodynamic volume inequality 2026.
11. WebSearch (standard): mathoverflow OR physics.stackexchange "reverse isoperimetric inequality" black hole (no Q&A hits).
12. WebSearch (standard): AI solves reverse isoperimetric inequality black hole conjecture counterexample 2026 (none).
13. WebSearch (standard): "isoperimetric ratio" "minimal gauged supergravity" rotating black hole five dimensions
    violation super-entropic.
14. Own numerical scan (pure python, 1.5e6 draws, 5.6e5 admissible) of R on abq < 0.

Not done / not accessible: Google Scholar (no API), Semantic Scholar (429), blogs (Tao/Kalai etc.: off-topic
for this physics conjecture; general web search surfaced nothing). No AI-assisted claims found.

## SOURCES CHECKED

- arXiv:1012.2888 (CGKP): conjecture; abq >= 0 proof claimed, unpublished; abq < 0 numerical.
- hep-th/0506029 (CCLP): solution, horizon = largest root; CTC condition only qualitative for non-BPS.
- arXiv:2307.03011 (AFH): formulas; largest-root caveat; numerics, no violations.
- arXiv:2612.00142 (GJN): D = 7 counterexamples; D = 5 explicitly left open (S6).
- arXiv:2609.14108 (Mann et al.): ultraspinning 5D sugra superentropic; no compact-CCLP violation.
- arXiv:2508.13235, 2606.28427 (Kumar): Einstein-gravity / conditional proofs; do not cover CCLP.
- arXiv:2512.07825 (Bakhtiarizadeh): new J-bound; CCLP not tested.
- arXiv:2601.22565 (Di): ultraspinning; RRII revised; not compact CCLP.
- arXiv:1504.07529, 1411.4309, 1611.02324, 1912.03576, 2104.10476: superentropic limits (noncompact); not this family.
- arXiv:2504.17941 (Arcodia-Giribet-Laurnagaray): CCLP conserved charges; no RII.
- arXiv:2209.09031 (Awad-ElSayed): CCLP counterterm thermodynamics/volume; no RII statement in abstract.
- arXiv:1502.06755 (Grunau-Neumann): CCLP stability; no RII in abstract.
- Amo, "An Introduction to Reverse Isoperimetric Inequality" (review PDF): "a formal proof ... remains elusive".

## NOTES

- Statement drift: the list/scout formula for V matches CGKP (via Theta) and AFH exactly; A = 4S matches.
- Domain subtlety: "largest root" reduces to T >= 0 (lit-checker derivation in statement.md, verify before freeze).
  V > 0 should be checked or assumed; GJN note V < 0 regular states exist in D = 7. CTC-freeness for the general
  non-extremal CCLP is not written down anywhere found; CGKP/AFH do not impose it explicitly.
- Tractability: algebraic inequality in 4 effective variables after scaling. Counterexample seems unlikely given
  all numerics (incl. ours); the D = 7 mechanism provably does not transfer. A proof is a semi-algebraic positivity
  problem with degree-high polynomials (A^4 vs V^3, denominators Xi^8); hard but finite. Possibly approachable by
  reducing to equal rotation a = -b (cohomogeneity-1) first, then general case.
