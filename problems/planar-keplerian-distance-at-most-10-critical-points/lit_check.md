# Literature check: planar-keplerian-distance-at-most-10-critical-points

Date of check: 2026-12-10 (lit-checker, standard-tier TRIAGE, Mitty section 3)

```
VERDICT: SOLVED (negatively: the conjecture "<= 10" is FALSE; the sharp planar maximum is 12), confidence high on the
         mathematical fact (explicit rational counterexample, independently reproduced numerically here with a
         consistent Morse count), medium on "published/accepted" status (source is an unrefereed AI-assisted preprint;
         no exact-arithmetic or interval certificate was re-run by us).
```

## CITATION(S)

- Source of the conjecture: G. F. Gronchi, G. Baù, C. Grassi, Celest. Mech. Dyn. Astron. 135 (2023) 48, arXiv:2305.13900, Sect. 7
  (proved bound 12; belief that 10 is the max; 10-point example Table 2).
- Refutation: Dave Goel, "The Gronchi-Baù-Grassi coplanar conjecture is false: exact stationary-point maxima are 12 (coplanar
  ellipses) and 5 (non-obtuse parabolas)", Hexagon preprint hexagon:2612.00926v1, 9 Dec 2026 (one day old; Zenodo
  doi:10.5281/zenodo.25009552; CC BY-SA 4.0). Theorem 1.1 and Sect. 3.2: exact rational pair
  a1 = 1, e1 = 39999/40001, beta1 = 400/40001, e2 = 399/401, beta2 = 40/401, a2 = 21 e1/(20 e2), cos w = 4095/4097,
  sin w = 128/4097 (w ~ 1.79 deg) with 12 distinct nondegenerate real critical points of d^2: 4 minima, 2 maxima, 6 saddles.
  The paper is AI-generated ("overwhelmingly", Claude/ChatGPT/Gemini steered by the author), no Lean formalization, no
  reviewer comments on the page. Note: the author is a single non-affiliated contributor; treat as unrefereed.

## WHAT REMAINS OPEN

Nothing for this exact statement (planar, count including crossings): upper bound 12 (GBG 2023, upgraded to full multiplicity
by Goel Lemma 3.3) and a 12-point example give max = 12. Residual caveats: (i) peer review / independent exact
certification of Goel's example; (ii) Goel's collinear-axes sub-results (max 6 if periapses opposite, 10 if same
direction) and the open parameter-set claim are not checked here. The 3D sibling (below) is NOT settled.

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- Planar ellipse-ellipse: max = 12 (Goel 2026); previously <= 12 proved, 10 attained, "10" conjectured.
- Planar circle-ellipse: max = 6 (GBG 2023, Sect. 7).
- Why numerics missed it: Goel says the 12-point configurations live in a thin boundary layer (one ellipse very thin, e1 ~ 0.99995,
  major axes within ~2 degrees, two roots within 1e-6 and 1e-4 rad of degenerate endpoints). Our random search (below) saw
  only counts 4, 5, 6, 8, 10 in ~6000 random samples, consistent with the numerical-test history.
- Independent verification by lit-checker (float64, NOT a certificate): Newton from a 60x60, 120x120, 240x240 grid of starts on
  the (u1, u2) torus for exactly Goel's parameters, convergence |grad| < 1e-10, dedup 1e-6 rad: 12 distinct critical points,
  min pairwise separation 0.335 rad, Hessian classification 4 min / 2 max / 6 saddle (Euler characteristic 0 check passes),
  residuals ~1e-15..1e-18. Two minima are the crossing points (d^2 ~ 0). Sanity check: same code on the source's Table 2 pair
  returns 10, as published. Script lives in the lit-checker scratchpad only (not in the repo). One point has Hessian det ~ 2.9e-5
  (small but far from 0 relative to its entries; consistent with Goel's claim of nondegeneracy; exact check not done).

## OVERLAP WITH SIBLING `keplerian-distance-max-12-stationary-points-3d` (do not work on it here; note for ledger)

- Albouy-Cabral-Santos Problem 8, second question (circle + confocal ellipse in R^3: max 10?) is now claimed answered YES by
  (a) A. Mishra, A. Senthilkumar, "A circle and a confocal ellipse have at most ten distance-stationary points", Research Square
  rs-11496437 v1 (9 Nov 2026, computer-assisted, AI tools used, unrefereed; code at github.com/anshM123/Albouy-Cabral-Santos-list-Problem-8),
  and (b) Goel (computer-free, Theorem 4.1, same unrefereed preprint).
- First question (two noncircular confocal ellipses in R^3: is 12 the max?) remains OPEN per Goel: complex multiplicity <= 16
  proved everywhere; <= 12 certified (interval arithmetic) on 86.64% of a compact 6D atlas, 13.36% uncovered. Goel's planar
  12-example also shows 12 is attained in a coplanar sub-family (examples with 12 already existed, Gronchi 2002). The sibling's
  N and T should be re-scored: a partial certified result by a (very recent, AI-heavy) preprint exists, which both lowers
  novelty and shows a computer-assisted route is feasible but heavy (6 parameters).

## QUERIES RUN (all 2026-12-10 unless stated)

1. WebSearch: Gronchi Baù Grassi "Revisiting the computation of the critical points of the Keplerian distance" (finds arXiv, CMDA, ar5iv).
2. WebSearch: maximum number of critical points Keplerian distance two coplanar confocal ellipses conjecture 10.
3. WebFetch/curl+pdftotext: arXiv PDF 2305.13900 (read Sect. 7 in full; verified statement, Table 2/3, degree-5 argument).
4. INSPIRE API arxiv:2305.13900: no record (astro/mathph not indexed). Failed/empty.
5. Semantic Scholar API citations of arXiv:2305.13900: returned 3 citers (2023-2025: MOID evolution of NEAs, conjunction filter, orbit determination); a prior call was HTTP 429. ADS: HTTP 301 redirect only, not usable.
6. OpenAlex API: cites:W4387173554 (CMDA DOI 10.1007/s10569-023-10161-4), 5 citers: conjunction filter (2025), orbit determination one position vector (2024), Cassyni talk (2024), NEA MOID evolution (2025), Mishra-Senthilkumar (2026). Goel preprint not (yet) indexed but cites GBG.
7. arXiv API: all:"Keplerian distance" (only 2305.13900 relevant); all:MOID AND critical points (Baluev 1805.10456, 2011.12148; nothing on the count).
8. WebSearch: "Keplerian distance" critical points ... Kholshevnikov Vassiliev Gronchi bound 12 OR 16 2024-2026 (surfaced Tounchev JGSP 57 (2020): non-confocal ellipses in R^3, counts 4..16).
9. WebSearch: Albouy Cabral Santos "Some problems on the classical n-body problem" Problem 8 Gronchi solved status (no status report found).
10. WebSearch: Gronchi "Keplerian distance" ... Morse OR Sturm OR resultant OR Groebner proof maximum number (nothing).
11. WebSearch: Baluyev Kholshevnikov "distance between two arbitrary unperturbed orbits" number of extrema.
12. OpenAlex fetch of rs-11496437 abstract (Mishra-Senthilkumar) + curl/pdftotext of researchsquare PDF (read intro, AI statement, refs).
13. WebSearch: "A circle and a confocal ellipse have at most ten distance-stationary points" (no independent coverage).
14. WebSearch: github anshM123 Albouy-Cabral-Santos-list-Problem-8 (repo exists per GitHub API; contents not inspected).
15. WebSearch: Tounchev "distance between two ellipses" critical points.
16. WebSearch (extended): two coplanar confocal ellipses squared distance at most ten critical points proof computer-assisted certified 2026 -> found Goel.
17. WebFetch hexagonmath.org/2612.00926v1 (abstract, comments, links) and curl+pdftotext of hexagonmath.org/pdf/2612.00926v1 (read abstract, Intro, Thm 1.1, Sect. 3.2 parameters).
18. WebSearch: Dave Goel Gronchi-Baù-Grassi coplanar conjecture is false ... zenodo (no second source; Zenodo record not fetched).
19. Own numerics (numpy, repo venv): validate on Table 2 (10 found); Goel parameters (12 found, Morse 4/2/6); random search 4 x 1500 samples (e in [0,1]^0.7, log-uniform a2/a1 in [e^-1.2, e^1.2], uniform w): counts {4:1246, 5:2, 6:4114, 8:501, 10:137}, never > 10.
Not done: Google Scholar (no access), zbMATH, MathOverflow, Tao/Kalai blogs, erdosproblems-style trackers (none for this problem), Open Problem Garden. Zenodo record and Goel's GitHub/source not opened. Goel Lemma 3.3/Prop proofs not audited.

## SOURCES CHECKED

- arXiv:2305.13900 (GBG 2023): source; conjecture informal, count includes crossings; table 2/3 example has 2 crossings among its 10.
- hexagonmath.org/2612.00926v1 (+PDF): Goel; explicit counterexample; AI-generated; unrefereed; 29 pp.
- Research Square rs-11496437 (Mishra-Senthilkumar): circle+ellipse in R^3 <= 10, computer-assisted; cites GBG conjecture only as context.
- arXiv:1305.3191 (ACS list): Problem 8 statement (via scout record; not re-fetched).
- Tounchev JGSP 57 (2020) 111-122: abstract only; different setting (generic non-confocal ellipses, 4..16).
- arXiv:1206.2584 (Gronchi-Tommei type averaged orbit distance): background only.
- Semantic Scholar / OpenAlex citer lists: no other citer addresses the count.
- Gronchi 2002 (SIAM J. Sci. Comput. 24), 2005 (CMDA 93), Kholshevnikov-Vassiliev 1999, Baluev-Kholshevnikov 2005: known only via abstracts/search snippets; not read in full.

## NOTES

- Statement drift: the scout's record says "at most 10 (proved bound 12)". Correct, but the conjecture is informal and counts crossings. Goel's refutation counts the same thing (12 nondegenerate critical points of d^2, of which 2 are crossings).
- Risk: Goel's paper is AI-generated and one day old. The checker's own float64 reproduction supports the example robustly (12 well-separated roots, Morse-consistent), but an exact/interval certificate is the proper confirmation; a cheap exact check (rational parameters, count real roots of the degree-5 trig polynomial (41) by Sturm sequences in exact arithmetic, plus 2 crossings) would settle it in minutes.
- Mitty implication: this candidate is not a viable open target. If kept, only a task of the form "exact-arithmetic certification of Goel's 12-point example" (and checking his Lemma 3.3) remains; that is verification, not discovery. The 3D ellipse-ellipse max-12 question (sibling) is the live version.
