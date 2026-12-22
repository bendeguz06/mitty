# Literature check: bmp-rectilinear-crossing-number-k28 (heavy novelty pass, 2026-12-22)

```
VERDICT: AMBIGUOUS (confidence high that a complete resolution is publicly CLAIMED; confidence med that
  no refereed or independently replayed resolution exists). Open in every paper and tracker seen, but a public
  repository claims cr(K_28) = 7234 with a manuscript and a Lean development since 2026-11-27.
  It does not meet the role's test for SOLVED (kernel-checked, no extra axioms), so it is not marked SOLVED here.
CITATION(S): K. Nikula-Gill (with GPT 6.2 Astra), "A sweep certificate for the 28-point rectilinear crossing
  problem", manuscript dated 27 November 2026, github.com/KalleNikula-Gill/math-results,
  results/k28-rectilinear-crossing, commit 4daeca6232884856c6a72b61a3162b78dd3f4a50 (2026-11-27).
  Formal statement: K28.minimum_28 : K28.MinimumIs 7234 (lean/K28/Minimum.lean).
WHAT REMAINS OPEN (if the claim is correct): h(28) in {63, 64}; the pseudolinear crossing number of K_28
  in {7233, 7234} (the claim is about real point sets only); cr(K_29) in {8421, ..., 8423}.
WHAT REMAINS OPEN (if it is not): cr(K_28) in {7233, 7234}.
BEST KNOWN BOUNDS/PARTIAL RESULTS: refereed 7233 <= pseudolinear cr(K_28) <= cr(K_28) <= 7234; see below.
```

## The claimed resolution (read before any further attack)

- Statement claimed: the minimum over 28 points in general position is 7234. The repository README says its
  manuscripts "have not been externally refereed, and no priority claim is made".
- Static reading of the Lean source (nothing from the repository was executed here):
  - `MinimumIs v` says that some general-position map `Fin 28 -> R x R` has `v` crossings and every one has at
    least `v`. `GeneralPosition` is injectivity plus nonzero determinants on triples of distinct labels.
    A crossing is a common point of two relative interiors. On reading, this is the exact statement of the problem.
  - A text search found no `sorry`, `admit`, declared `axiom`, `unsafe` or `implemented_by`.
  - It is **not purely kernel-checked**: the finite exclusion and some enumerations use `native_decide`, so the
    theorem depends on `Lean.ofReduceBool` and `Lean.trustCompiler`. The authors say so (`lean/logs/axioms.txt`).
- Checked here: the 28 printed coordinates give 7234 crossings, h = 63 and (<=k)-vector
  3,9,18,30,45,63,84,108,135,167,205,249,315 (own exact integer script). That confirms only the upper bound,
  which was already known.
- **Not checked here:** the lower-bound proof, the Lean build, the C++ search. This report does not judge the proof.
- No review, citation or independent replay was found. Work dated after the claim still lists the problem as open and
  does not mention it: arXiv:2612.20719 (13 Dec 2026), leaps-in-bounds (21 Dec 2026), yuiseki (Dec 2026).
- Independence: the manuscript contains a full proof strategy. This report describes none of it. Anybody who
  should work or review independently must not open it.

## Facts for solvers

Notation: E_{<=k} as in arXiv:1102.5065v2; h = E_13 for n = 28. "Derived here" marks arithmetic of this check,
which is not a statement of any paper.

### 1. Identity and lower bounds

- **Identity.** arXiv:1102.5065v2, eq. (3) (credited to Lovasz et al. and Abrego-Fernandez-Merchant):
  cr(P) = 3 C(n,4) - sum_{k=0}^{floor(n/2)-1} k(n-k-2) E_k(P)
  = sum_{k=0}^{floor(n/2)-2} (n-2k-3) E_{<=k}(P) - (3/4) C(n,3) + (1+(-1)^{n+1}) (1/8) C(n,2).
  Valid for generalized configurations (Section 2). For n = 28: cr = sum_{k=0}^{12} (25-2k) E_{<=k} - 2457.
- **Bound A.** arXiv:math/0608610v2, Theorem 11, for 0 <= k < floor((n-2)/2):
  E_{<=k} >= 3 C(k+2,2) + sum_{j=floor(n/3)}^{k} (3j-n+3). Closed form: arXiv:1102.5065v2, ineq. (2):
  3C(k+2,2) + 3C(k+2-floor(n/3),2) - max{0,(k+1-floor(n/3))(n-3 floor(n/3))}. The latter paper states that it
  holds for allowable sequences, citing Abrego-Balogh-Fernandez-Merchant-Leanos-Salazar, JCTA 115 (2008) (NOT ACCESSED).
- **Bound B (central).** arXiv:1102.5065v2, Theorem 1. For an allowable sequence Pi on [n], any halfperiod pi,
  1 <= k < n/2 and s = s(k,pi): E_{>=k} <= (n-2k-1) E_{k-1} - (s/2)(E_{k-1} - n + 1).
  Here s(k,pi) is the least number of elements of the initial k-center (middle n-2k positions) present in the
  k-center of a permutation of pi. Corollary 1: E_{>=k} <= (n-2k-1) E_{k-1} + C(s,2). At n = 28, k = 13: h <= E_12.
- **Bound C (recursive).** arXiv:1102.5065v2, Theorem 2, for m-1 <= k <= (n-3)/2 with m = ceil((4n-11)/9):
  E_{<=k}(n) >= u_k, u_{m-1} = value of (2) at m-1,
  u_k = ceil[(C(n,2) + (n-2k-3) u_{k-1})/(n-2k-2)]. Proved for allowable sequences. For n = 28, m = 12, so it
  acts only at k = 12: u_12 = ceil((378+249)/2) = 314.
- **Tightness of A.** Known for k < ceil((4n-11)/9) (arXiv:1102.5065v2, Section 7; the explicit construction is for
  n = 9r, r >= 3).
- **Later improvements at n = 28: none found, 2012-2026.** arXiv:2601.09689v1 (Jan 2026) still cites these as the best.
  Stronger bounds exist only under extra hypotheses (item 2). The Dec 2026 repository brian-egra/rectilinear-crossing-lower-2026
  claims an asymptotic constant above 277/729 (unrefereed); it states nothing for n = 28.

### 2. Structure forced by equality

**The vector is correct and unique (derived here, exact arithmetic).** (2) for k <= 11 and Theorem 2 at k = 12 give
3,9,18,30,45,63,84,108,135,167,205,249,314 and the sum is exactly 7233. (Bound (2) alone gives 299 at k = 12.) All
weights 25-2k are positive, so no other combination gives 7233. Raising E_{<=k} by one costs 25-2k.

- 7233 iff all twelve bounds for k <= 11 are tight **and** h = 64. E_k = 3,6,9,12,15,18,21,24,27,32,38,44,65,64.
- 7234 iff the same for k <= 11 and h = 63.
- h = 64 alone is not known to give 7233: the cited bounds then still allow E_{<=11} in {249, 250}. The README of
  rhyschappell/rcn-records states an "iff", justified there only for the configurations its search found.

| Result | Exact hypotheses | Applies to a 7233 set? |
|---|---|---|
| Triangular hull: math/0608610v2, Thm 4 | point set attaining cr(K_n), n >= 3 | yes, if 7233 is the minimum |
| Triangular hull: 0801.1036v2, Thm 6 | E_{<=k} = 3C(k+2,2) for one fixed k <= floor(n/3)-1 | yes, k <= 8 |
| Outermost ceil(k/2) layers are triangles: 0801.1036v2, Cor. 7 | same | yes, 4 layers from k = 8 |
| Equality at k gives equality for all j <= k, and e_j = 3(j+1): 0801.1036v2, Thm 8, Cor. 9 | same | yes, j <= 8 |
| 3-decomposable (three equal parts): 1009.4736v2, Thm 1 | **n a multiple of 3**, E_{<=k} = 3C(k+2,2) for all 0 <= k < n/3 | **no**, 28 is not a multiple of 3 |
| "Perfect" halfperiods and liberation sequences: 1009.4736v2, Props 7-9 | general k < n/2, m = n-2k, no confined transpositions, equality | k = 9, m = 10 fits the setup; no paper seen states a 28-point conclusion |
| Bound B(k,n) with extra binomial terms: 0805.0016v3, Thm 2 | 3-decomposable, n a multiple of 3 | no |
| Inequality (14) of 1102.5065v2 | 3-regular sets (3 points in each depth layer j <= n/3), n a multiple of 18 | no |
| 3-symmetry | only conjectured: 0805.0016v3, Conj. 2, n a multiple of 3 | no |

- Conjecture 1 of 0805.0016v3 (all optimal sets are 3-decomposable) is also for n a multiple of 3.
- **Allowable sequence (derived here from Theorem 1).** For the 7233 vector every halfperiod has s(13,pi) = 0 and
  s(12,pi) = 0, and s(11,pi) <= 3, s(10,pi) <= 5. The slack of Theorem 1 at s = 0 is 1 for k = 13 and 3 for k = 12.
- **Known 7234 sets do not separate the cases (computed here).** The sets in rcn-records and pinetail-a/rcn-search have
  the tight vector through k = 11, h = 63, s(k,pi) = 0 for k = 10..13 in every halfperiod, and layers
  3,3,3,3,3,3,4,5,1. A property shared by these sets cannot by itself exclude 7233.

### 3. How n <= 27 and n = 30 were settled, and what fails at 28

- **n = 19, 21:** math/0608610v2, Observation 3: known sets meet Theorem 11 for every k needed (1318, 2055).
- **n = 18:** 1029 was known earlier for the rectilinear case (1102.5065v2, Table 1, starred). OEIS credits distributed
  computing (search extract only).
- **n = 20, 22-27:** 1102.5065v2, Section 4, Table 1. Corollary 2 bounds h(n), (2) bounds the other terms, and
  Aichholzer's sets attain both. cr = 1657, 2528, 3077, 3699, 4430, 5250, 6180; h = 38, 44, 75, 51, 85, 57, 96.
  The values hold for the pseudolinear versions too.
- **n = 30:** 1009.4736v2, Theorem 2: 9726, also pseudolinear. The generic bound is only 9723 (h <= 72). Any set
  below 9727 has (2) tight for k = 0..12, so Theorem 1 gives 3-decomposability. Lemmas 12-23, written for three groups of
  10, then remove the last values.
- **n = 28:** the counting method still works and gives 7233 with h <= 64. The step that fails is **attainment**: the
  best sets have h = 63 and 7234 crossings (Table 2: 63 <= h(28) <= 64). The n = 30 repair does not transfer as
  published, because its Theorem 1 needs n divisible by 3 and its lemmas are specific to 10+10+10.
- **Statements since then.** Refereed or preprint: none resolves cr(K_28), its pseudolinear version or h(28).
  arXiv:2612.20719v1 lists 7233/7234; OpenEvolve refound 7234 and AlphaEvolve did not improve it. The only claimed
  resolution is the one above. It does not address h(28).
- **Related claim.** dgne58/halving-lines-counterexample (30 Nov 2026) gives 30 points with 70 halving lines and 9734
  crossings, against 69 for the published 9726 set. Both counts were recomputed here. So minimal crossings do not imply
  maximal halving lines, and cr(K_28) and h(28) must be kept apart.

### 4. SAT and exhaustive approaches

| Approach | Reach | Source and access |
|---|---|---|
| Order type database, abstract order type extension (Aichholzer-Krasser) | all order types to n = 11; cr(K_n) to n = 17 | publisher abstract via search; n = 17 also in math/0608610v2, Section 1 |
| Halving lines by enumeration (Beygelzimer-Radziszowski) | even n <= 14 known before 2012 | 1102.5065v2, Section 4; paper NOT ACCESSED |
| Hand and structural proof with allowable sequences | n = 30; with 3-symmetry K_33 = 14634 and K_36 = 21174 | 1009.4736v2; 2601.09689v1 (K_36 as cited there) |
| x-monotone drawings, 3-signotopes (Balko-Fulek-Kyncl) | theory; concerns Hill's bound, not this value | 1312.3679 |
| SAT over abstract order types ("PointSAT") | holes and convex polygons to 23 points; not crossing numbers | 2607.02958v1, abstract |
| SAT for simple drawings, signotopes (Scheucher et al.) | no k-edge or crossing-number result found | search extracts only |
| yuiseki, SAT plan for the 7233 allowable sequence | planned; no result published | missions/M1, commit 4b6f848 |
| Nikula-Gill | claims n = 28 by a finite exclusion | above; not replayed |

No published SAT computation of a rectilinear or pseudolinear crossing number was found. For Dumitrescu no relevant
exhaustive result was found.

## Forward citations

Semantic Scholar returned 429 on each of three tries, and OpenAlex, Crossref, OpenCitations, zbMATH and dblp are blocked.
**The trace is therefore incomplete.** It was replaced by the arXiv API listing for "rectilinear crossing" (41 papers, all
titles read), web search and GitHub code search. Relevant hits: 2612.20719, 2601.09689 and 1907.07796 (upper-bound
constants). Citing the paper but not dealing with n = 28, or not confirmed: 2504.07770, 2505.18014. The K_36 paper
(Discrete Math. 2024) was seen only through search and 2601.09689.

## QUERIES RUN (all 2026-12-22)

- arXiv API: all:"rectilinear crossing" (41 hits); "halving lines"; "k-edges" AND crossing; pseudolinear AND crossing;
  "allowable sequences"; "order type(s)" AND SAT; "crossing number" AND SAT; "k-sets" AND planar.
  The first attempts at some of these returned nothing and were repeated.
- WebSearch, mode standard:
  1. rectilinear crossing number K_28 7233 7234
  2. maximum number of halving lines 28 points h(28) 63 64
  3. pseudolinear crossing number (<=k)-edges lower bound improved 2023-2026
  4. Aichholzer Garcia Orden Ramos (<=k)-facets structure
  5. 3-symmetric and 3-decomposable drawings
  6. SAT, abstract order types, signotopes, crossing number
  7. "K_{28}" OR "28 points" exact value 2026
  8. "halving lines" 28 points SAT 2024-2026
  9. Aichholzer Krasser abstract order type extension
  10. "closing in (or are we?)" survey
  11. Aichholzer web page table n=28
  12. K28 lower bound 7234 with AI systems (GPT, Claude, Gemini, AlphaProof)
  13. papers citing 1102.5065
  14. Beygelzimer Radziszowski halving line arrangements
  15. SAT/MaxSAT signotopes halving lines crossing number
  16. K_36 3-symmetric
  17. Rodrigo Lopez halving lines 28 <= n <= 32
  18. Kalle Nikula-Gill K28 (web search did not find the claim)
- GitHub: `scripts/github_search.py` as instructed (log in github_search.md). Its issue and PR parts and Zenodo failed.
  REST `gh api -X GET search/issues` (is:issue and is:pull-request) replaced the global issue and PR part;
  known-repo and known-org PRs were not searched separately. REST code search "pseudolinear crossing 7233" found the claim.
- Not done: Google Scholar, Lean Zulip, MathOverflow and blog searches as separate queries. The general web queries
  returned nothing from them.

## SOURCES CHECKED

Opened (PDF text or clone):
- arXiv 1102.5065v2, 1009.4736v2, math/0608610v2, 0801.1036v2: the relevant sections read, as cited.
- arXiv 0805.0016v3, 0712.4255v1: statements only. 2601.09689v1: Sections 1-3. 2612.20719v1: Sections 3-4 and the table.
- arXiv 1907.07796, 1403.1288, 1404.7332, 1312.3679, 2607.02958: searched for relevant statements only.
- KalleNikula-Gill/math-results @ 4daeca6: the claim.
- yuiseki/LeanYuisekinLeftToSolve @ 4b6f848 and LeanGeometricGraphTheory @ 71ecdc6: open; upper bound 7234 formalized.
- daniel-munro/leaps-in-bounds @ 85d3393: 7233-7234, searches at 28 fail to beat 7234.
- rhyschappell/rcn-records @ c711665: more than 10^8 evaluations, h never above 63. pinetail-a/rcn-search @ 8db26fe: 7234.
- beatarxiv @ b847233: K_33 only. ZJUVAI/SyzygyProject tasks/t025: open as of 2026-11-06.
- openai/math halving-lines preprint (Sept 2026) and fireflyprotector/planar-halving-lines-lean: asymptotic only.

NOT ACCESSED:
- Aichholzer's page (ist.tugraz.at, both paths) and its web.archive.org copy; publications.ist.tugraz.at.
- oeis.org and mathworld.wolfram.com: blocked; search extracts say 7233 or 7234, and h(28) 63 or 64.
- zenodo.org, zbmath.org, dblp.org, OpenAlex, Crossref, OpenCitations, core.ac.uk, csun.edu, repositorio.comillas.edu.
- Semantic Scholar (429). The survey "closing in (or are we?)", the JCTA 2008 paper, the ENDM 2008 papers, the K_36 paper.
- AyushAg1002/halving-line-pruning ("Improved Upper Bounds for Halving Lines via Low-Degree Pruning", 2026): README only.
  Running its script was refused by the permission system and not retried. **Whether its finite table covers h(28) is unknown.**
- arXiv 2005.12568 (partial allowable sequences) and 2503.02336 (NumPSLA): in the same refused command, not opened.
- jiangshengdev/halving-lines-28 on cnb.cool: a private-looking project named after this case; content unknown.

## NOTES

- The first step should now be an independent audit and replay of the claim, not a new attack. If it holds, a proof of 7234
  is not new; possible new contributions are a kernel-only check, h(28), or the pseudolinear case.
- The triage lead's vector and halving count are confirmed. Its status line missed the November claim.
- The quoted statement matches the literature.
- For the known-repository list: KalleNikula-Gill/math-results, yuiseki/LeanYuisekinLeftToSolve,
  daniel-munro/leaps-in-bounds, rhyschappell/rcn-records.
