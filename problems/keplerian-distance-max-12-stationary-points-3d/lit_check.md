# TRIAGE (standard tier) lit check: keplerian-distance-max-12-stationary-points-3d

VERDICT: SURVIVES TRIAGE (would be OPEN; needs heavy novelty pass). Not declared OPEN. Forward citations NOT traced (see notes).
CITATION(S): Albouy-Cabral-Santos, Celest. Mech. Dyn. Astr. 113 (2012), arXiv:1305.3191, Problem 8 (Gronchi). Kholshevnikov-Vassiliev, Celest. Mech. Dyn. Astr. 75 (1999) (conjecture, doi 10.1023/A:1008312521428 as found). Gronchi 2002, 2005 (doi 10.1007/s10569-005-1623-5). Gronchi-Bau-Grassi arXiv:2305.13900 (restates Problem 8).
WHAT REMAINS OPEN: whether max for two confocal ellipses in R^3 (both e>0) is 12 (proved <=16, 12 attained); whether circle-ellipse max is 10.
BEST KNOWN BOUNDS/PARTIAL RESULTS: <=16 (degree-8 trig polynomial / degree-16 polynomial); examples with 12 and with 10 (circle-ellipse) by Gronchi 2002; planar ellipse-ellipse <=12 (conj. 10) and planar circle-ellipse =6 (2305.13900). Tounchev 2020 (non-confocal ellipses; counts 4..16) is a different setting.
QUERIES RUN (all WebSearch, 2026-12-10): same five as the planar report (see planar lit_check.md), incl. "Kholshevnikov Vassiliev conjecture 12 stationary points distance two confocal ellipses solved"; no resolution found.
SOURCES CHECKED: as in planar report; searches surfaced no post-2023 paper. arxiv.org and Semantic Scholar unreachable (DNS), so forward citations of 1305.3191, 2305.13900, Gronchi 2002/2005 NOT traced; zbMATH/MO/Tao not checked.
NOTES: Statement is verbatim Problem 8 (two questions bundled; the "circle-ellipse <=10" part is a second question, make sure the target is one of them). Low-confidence on non-resolution. This is the harder, higher-dimensional sibling of the planar problem (degree-8 trig polynomial); 25 years open since K-V 1999, authors' extensive numerics found no >12.
Suggested N=3, T=0.3 (harder than planar; proof of sharp 12 would need new algebraic idea; counterexample with 13-16 is the only cheap route).

---

# NOVELTY (heavy tier) lit check: keplerian-distance-max-12-stationary-points-3d

Date: 2026-12-10 (lit-checker, heavy tier, ORCHESTRATOR section 3). Triage section above kept unchanged.

```
VERDICT: PARTIALLY SOLVED
  (a) ellipse-ellipse in R^3, both e>0, "is 12 the max?":  OPEN (confidence medium-high). Forward citations traced.
      Best progress is an unrefereed AI-generated preprint (Goel, 9 Dec 2026) that certifies <=12 on 86.64% of a
      6D parameter atlas only, and itself states the problem as open (its Conjecture "Global spatial two-ellipse bound").
  (b) circle-ellipse in R^3, "can the bound be reduced to 10?":  SOLVED (YES, max = 10), by two independent
      unrefereed 2026 preprints (one computer-assisted, one computer-free). Confidence high that the claims exist,
      medium that they are correct (neither refereed; not audited line by line here; numerics below consistent).
```

## CITATION(S)

- Source: A. Albouy, H. E. Cabral, A. A. Santos, Celest. Mech. Dyn. Astr. 113 (2012) 369-375, arXiv:1305.3191, Problem 8 (Gronchi).
- Kholshevnikov-Vassiliev, CMDA 75 (1999); Gronchi, SIAM J. Sci. Comput. 24 (2002) "On the stationary points of the squared
  distance between two ellipses with a common focus"; Gronchi, CMDA 93 (2005); Gronchi-Bau-Grassi, CMDA 135 (2023) 48, arXiv:2305.13900.
- (b) solved by: A. Mishra, A. Senthilkumar, "A circle and a confocal ellipse have at most ten distance-stationary points",
  Research Square rs-11496437 v1, 9 Nov 2026 (computer-assisted 4-parameter box subdivision with blow-ups at the parabolic limit;
  AI tools used; code github.com/anshM123/Albouy-Cabral-Santos-list-Problem-8).
  AND D. Goel, "The Gronchi-Bau-Grassi coplanar conjecture is false: exact stationary-point maxima are 12 (coplanar ellipses)
  and 5 (non-obtuse parabolas)", Hexagon hexagonmath.org/2612.00926v1, 9 Dec 2026, Zenodo 10.5281/zenodo.25009551/2,
  LaTeX source at github.com/david44hello/paper_confocal-conics-stationary-points (tex/P056_confocal_conics.tex), Theorem A
  (Section "Circle and Spatial Confocal Ellipse: Computer-Free Proof of M <= 10"): M <= 10 with full local complex
  multiplicity, sharp on an open set. Witness: a=1, e=R=1/2, alpha=0, I=pi/2.
- (a) partial: Goel, same preprint: Theorem "coprimality" (M <= 16 everywhere, with full complex multiplicity; stationary
  locus always zero-dimensional) and Theorem E (M <= 12 certified by outward-rounded IEEE/MPFR interval verifiers over
  86.639% half-balanced / 87.216% unweighted coordinate volume of a 12-chart compact 6D atlas; 196.3M leaf boxes; 13.36%
  residual explicitly listed, concentrated near faces c=0, c=1, b=0). He states Conjecture (Global spatial two-ellipse
  bound): M <= 12 for all distinct noncircular confocal ellipses in R^3, with complex multiplicity. Acknowledgement:
  "done overwhelmingly by AI models (Claude, ChatGPT, Gemini)".

## WHAT REMAINS OPEN

(a) Whether every pair of distinct confocal ellipses in R^3 with e1, e2 > 0 has <= 12 real stationary points of d^2
(M_max in [12, 16]). No >12 example exists in any source found; no proof of <=12. Coplanar sub-case now settled (max 12,
Goel Thm B; upper bound GBG 2023), so 12 is attained also on an open 6D spatial set (IFT; Goel) as well as by Gronchi 2002.
Remaining: the non-coplanar 6D family; in Goel's atlas the uncertified 13.36% residual.
(b) Nothing for the question as posed (modulo referee/independent audit of the two preprints).

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- Ellipse-ellipse R^3: <=16 (KV 1999, Gronchi 2002 generic; Goel 2026 everywhere with multiplicity); 12 attained (Gronchi 2002;
  Goel coplanar rational example persists into open spatial set); <=12 certified on 86.64% of Goel's atlas (unrefereed).
- Coplanar ellipse-ellipse: max = 12 (GBG <=12 + Goel 12-example; GBG's "10" conjecture refuted). See planar sibling lit_check.
- Circle-ellipse R^3: max = 10 (Mishra-Senthilkumar 2026; Goel Thm A 2026); previously <=12 algebraic (Gronchi), 10 attained.
- Coplanar circle-ellipse: max = 6 (GBG 2023; also Goel Thm A case I=0).
- Lean: google-deepmind/formal-papers-2023 arxiv/2305.13900 formalizes GBG (planar <=12, 10-witness, planar circle-ellipse <=6);
  carries the planar 10 conjecture as an explicit hypothesis; nothing on the spatial 12 or spatial circle 10.
- Own numerics (float64 Newton from 36x36 grid on torus, dedupe 1e-5, NOT a certificate), 2026-12-10: Goel circle witness
  reproduces exactly 10. Random spatial samples (e ~ sqrt(U), a2/a1 log-uniform in [e^-1.5, e^1.5], random Euler angles):
  ellipse-ellipse 1500 samples {4:338, 6:930, 8:201, 10:31} (max 10; 12 is rare, consistent with literature);
  circle-ellipse 1500 samples {4:450, 6:778, 8:236, 10:36} (max 10). No counterexample to either bound.

## QUERIES RUN (all 2026-12-10)

1. Semantic Scholar API citations of DOI:10.1007/s10569-005-1623-5 (Gronchi 2005): ~110 citers, all MOID/conjunction/orbit-
   determination applications; only count-relevant citer is 2305.13900.
2. Semantic Scholar API citations of DOI:10.1023/A:1008312521428 (KV 1999): ~75 citers; count-relevant: Gronchi 2002, Gronchi 2005,
   ACS 2012/1305.3191, 2305.13900; also "Distance Between Two Keplerian Orbits" (2021, Kholshevnikov school survey) and
   "Selected Problems of Classical and Modern Celestial Mechanics I/II" (2023) - titles only, nothing indicates a resolution.
3. Semantic Scholar API citations of arXiv:1305.3191 (after several HTTP 429 retries, succeeded in background loop): ~95 citers,
   all on central configurations / n-body except 2305.13900. No Problem-8 resolution among them.
4. Semantic Scholar API citations of arXiv:2305.13900: 3 citers (2505.01686 MOID evolution; 2410.20928 conjunction filter;
   2312.14764 orbit determination). Neither 2026 preprint indexed yet.
5. Semantic Scholar lookup DOI:10.1137/S1064827501400765 (Gronchi 2002, guessed DOI): not found; search endpoint 429.
   Gronchi 2002 S2 page exists (paper c93d5f84...), its citer list not separately retrieved (citers of 1999/2005 overlap).
6. arXiv API: all:"stationary points" AND ellipses AND focus (0 hits); all:Keplerian AND "stationary points" (1811.06373, irrelevant);
   all:"Kholshevnikov" (nothing relevant); all:"confocal ellipses" AND distance (0); all:"Albouy" AND "Problem 8" (0);
   all:"orbit distance" AND critical (only 2305.13900 relevant).
7. OpenAlex API: blocked by proxy (403) this session.
8. WebSearch (extended): two confocal ellipses R^3 squared distance stationary points at most 12 proof 2026 -> Mishra-Senthilkumar,
   Goel (Hexagon), GitHub anshM123, Gronchi 2002/2005 pages; no proof of spatial 12.
9. WebSearch: "Problem 8" Albouy Cabral Santos confocal ellipses twelve stationary points solved OR proof OR counterexample -> nothing new.
10. gh API: repo search "Keplerian distance stationary points", "Gronchi conjecture", "confocal ellipses stationary" ->
    david44hello/paper_confocal-conics-stationary-points (Goel). anshM123 repo: gh access denied (403).
11. WebFetch github.com/david44hello/paper_confocal-conics-stationary-points (README; 2 commits); curl raw tex source (168 KB), read
    abstract, intro, summary table, Thm A statement and most of proof, Thm E statement, discussion and conjectures.
12. WebFetch github.com/google-deepmind/formal-papers-2023/tree/main/arxiv/2305.13900 (Lean formalization; see above).
13. WebFetch hexagonmath.org/2612.00926v1 and researchsquare.com/article/rs-11496437/v1: both FAILED (host not allowed this session);
    the planar sibling's earlier check had read both.
14. Own numerics (scratchpad script crit3d.py, system python3/numpy 2.5.3).
Not done: Google Scholar, zbMATH, MathOverflow, blogs (no hits expected; none surfaced in web searches); Mishra-Senthilkumar
code/proof not audited; Goel's interval verifiers not re-run; Goel Thm A proof read but not fully audited.

## SOURCES CHECKED

- arXiv:1305.3191: Problem 8 statement (via search snippet + scout; matches statement.md verbatim).
- arXiv:2305.13900 (GBG 2023): restates Problem 8; planar results only.
- Goel tex source (github david44hello/...): (a) open, 86.64% certified; (b) proved computer-free; coplanar 12 example.
- Mishra-Senthilkumar rs-11496437 (via sibling check + Goel's citation): (b) computer-assisted proof.
- google-deepmind formal-papers-2023 (2305.13900): Lean, planar only.
- S2 citer lists of KV 1999, Gronchi 2005, ACS 2012, GBG 2023: no other work on the count.

## NOTES (statement drift, tractability)

- statement.md bundles two questions. (b) is now answered; the only live target is (a). If retained, re-scope the problem to
  "two confocal ellipses in R^3 with e1, e2 > 0 (noncoplanar), prove M <= 12", and drop the circle sub-question.
- Counting convention: Problem 8 counts real stationary points; Goel's theorems/conjecture use full complex local multiplicity
  (stronger). The 'infinitely many' cases (coinciding conics; concentric coplanar circles) are excluded and irrelevant when e>0.
- Scout's "proved bound 16" is correct (generic in 1999/2002; everywhere per Goel 2026).
- Competition/scoop risk is high: Goel explicitly announces attacking the 13.36% residual with his (w,z) polynomial Krawczyk
  certifier and argument-principle tests; his pipeline (196M boxes) is far beyond what a short Mitty run can replicate. Any
  Mitty result on (a) would either need a genuinely new algebraic idea (e.g. a real-root-counting obstruction forcing >=4 non-real
  roots of the degree-16 system) or a completion of the residual boxes near c=0, c=1, b=0 (degenerate faces where the
  certifiers lose speed: near-coplanar, near-perpendicular / equal-scale, near-parabolic).
- Both (b) proofs and the (a) partial are AI-heavy, unrefereed and <=1 month old. A cheap, useful verification task: audit
  Goel's computer-free Thm A (approx. 3 pages, elementary calculus/Rolle arguments) - its correctness alone settles (b).

## SCORES

- (a) ellipse-ellipse <= 12 in R^3: N = 3 (named, 27-year-old problem, still open; novelty reduced by Goel's large partial
  certification and announced continuation), T = 0.15 (6D, degree-16 system; closing residual needs massive certified computation;
  a conceptual proof needs a new idea).
- (b) circle-ellipse <= 10: N = 1 (already solved twice in 2026), T = 0.8 only as an audit/verification task of Goel Thm A, not as discovery.

---

# UPDATE 2026-12-22 (orchestrator, changes since the heavy pass of 2026-12-10)

No resolution of part (a) found. One extended web search and GitHub repository searches ("confocal stationary points", "Gronchi conjecture", "Keplerian stationary points", "MOID ellipses twelve") return only Goel's repository, last pushed 2026-12-12, and an archive copy of it. What the 12 December push changed was not inspected. Issues, pull requests and Zenodo not searched. Own search (compute/report.md): no pair above 12. Verdict unchanged: (a) OPEN, crowded.
