TRIAGE (standard tier)

VERDICT: SURVIVES TRIAGE (would be OPEN; needs heavy novelty pass). Confidence is low-to-medium because forward citations could not be traced.

CITATION(S) (related, none solves 4xn below the Theorem A bound):
- Tran, arXiv:2611.01492 (source; only v1 seen, 2026-11-01). It proves the central spectrum is optimal for n >= 2m^2-4 (m even), which for m=4 means n >= 28. It states the m>=4 case below that bound is open.
- Tran, arXiv:2611.01306: qutrit-qudit (m=3), all n. This is ref [15] of the source.
- Tran, arXiv:2609.18568 (APPT purity upper bound ~4/(3mn)) and arXiv:2608.09832 (upper bound, not tight for m=3).
- Dung-Khoi, arXiv:2510.19508 (conjectures for m=2, 3, and APPT criteria for 4xn).
- Song-Chen (m=2).
- Xiong-Sze, arXiv:2408.11684 (necessary and sufficient absolute-separability conditions for 4xn).
- Ahiable-Kothakonda-Winter conjecture (disproved for m>=10 by Tran).

WHAT REMAINS OPEN: the exact APPT purity maximum on C^4 x C^n for 4 <= n <= 27, and the least n_0 for which the central spectrum is the unique maximizer.

BEST KNOWN BOUNDS/PARTIAL RESULTS: Theorem A covers n >= 28 for m=4. For n < 28, only the outer-polytope upper bound (~4/(3mn)) and inner-polytope lower bounds are known. A purely numerical or computer-algebra attack looks feasible, since the 4xn APPT criterion is explicit. The m=3 solution in 2611.01306 is a template.

QUERIES RUN (all 2026-12-10):
- WebSearch: "maximum purity absolutely PPT states 4 x n".
- WebSearch: "absolutely PPT" maximum purity C^4 / 4 x n / four-dimensional qudit 2026 Tran Song Chen.
- arXiv export API: all:"absolutely PPT" AND all:purity, and all:"absolutely separable" AND all:purity. Both returned empty, probably a query-format issue.
- arXiv export API: abs:APPT AND abs:purity. Empty.
- Semantic Scholar citations API for arXiv:2611.01492. Failed twice with HTTP 429, so forward citations were NOT traced.
- Not run: Google Scholar, zbMATH, GitHub/Zenodo AI-claim search.

SOURCES CHECKED:
- export.arxiv.org/abs/2611.01492: abstract confirmed; v1 only, 34 pages. Its scope matches the statement.
- Search snippets for 2510.19508, 2611.01306, 2609.18568, 2608.09832 and 2408.11684: no 4xn exact maximum reported.
- arxiv.org itself did not resolve through WebFetch (ENOTFOUND), so the full texts of these papers were not read.
- An Emergent Mind open-problems page for the qutrit-qudit case exists. Not relevant to m=4.

NOTES:
- No statement drift found. The abstract matches the quoted Theorem A, and the quoted bound for m=4 gives n >= 28. The smallest-instance range 4 <= n <= 27 is consistent.
- The field is very active, with about 6 papers in 3 months, mostly by one author. Scoop risk is high, and a 4xn follow-up could appear at any time.
- Caveats: forward citations were not traced because of the Semantic Scholar rate limit. No AI-claim check was done.

SUGGESTED: N = 3 (a concrete finite computation per n, but it requires the explicit 4xn criterion and optimization). T = 0.5 (tractable by computation for specific n; a full closed form for all n < 28, or for n_0, is harder).

---

NOVELTY (heavy tier), 2026-12-10

VERDICT: SOLVED (confidence high that the 4 <= n <= 27 range is settled as a mathematical fact; the solution is only a GitHub preprint, not on arXiv and not peer reviewed). The conjectured answer was also already known numerically (AKW 2026). This problem must NOT be marked OPEN.

CITATION(S):
- Max Ma (Univ. Toronto Mississauga), "Maximum Purity of Absolutely Separable and Absolutely PPT States in 4 (x) n Systems and Sharp Low-Dimensional Thresholds". GitHub https://github.com/giugame/appt-purity-4xn , 4 commits, all dated 2026-12-01. It contains manuscript/main.tex, Lean 4 (v4.19.0, Mathlib, 0 sorry, standard axioms only), and exact Python verifiers. The manuscript says LLM assistants were used to find the cut vectors and to draft the Lean code.
  Theorem 1 claims that for every n >= 4, max purity over APPT_{4,n} = max over ASEP_{4,n} = (4n+8)/(4n+2)^2 for 4<=n<=13 (unique maximizer (3,1^{[4n-1]})/(4n+2)), 4/(15n) for n>=14 even, and 4(15n+2)/(15n+1)^2 for n>=14 odd (unique maximizer: the central spectrum, t=ceil(3n/2)). This is exactly the Ahiable-Kothakonda-Winter (AKW) conjecture at m=4, with n*(4)=7+3*sqrt(5)~13.71.
  The proof is elementary. Four "vector cuts" come from the test vectors v=(1,1,0,0), (1,1,1,1), (9,9,2,0), (11,9,6,1): with x = sum_i v_i e_i(x)f_i, APPT requires min_U Tr(U rho U^* (xx^*)^Gamma) >= 0, which by von Neumann is linear in the ordered spectrum. These cuts define an outer polytope. In gap coordinates it compresses to a 16-dimensional cone with 225 extreme rays (26 of them with a movable middle gap). Lifted vertices are checked exactly for 4<=n<=15, and cubic Newton-difference certificates handle n>=16. Attainment comes from the inner polytope P_{4,n}, which is contained in APPT by Jivulescu-Lupa-Nechita-Reeb Thm 7.2, and in ASEP by Tran 2611.01492 Thm C.
- The same repo has Theorem 2 (5 (x) n: central maximizer for n >= 25, improving Tran's n >= 41) and Theorem 3 (Tran's p=1 boundary family gives no counterexample for 3<=m<=9).
- INDEPENDENT RE-CHECK (this pass). I wrote my own code at /tmp/claude-0/s/446822524599/scratchpad/chk/verify4xn_nosympy.py; it does not use the repo's code.
  - I re-derived the four gap-coefficient rows from the vector-cut formula. They match the manuscript's Table.
  - I enumerated the extreme rays of {y>=0, L_i y>=0} in R^16 by support/tight-set enumeration with exact Fractions. Result: exactly 225 rays, 26 with a middle gap. This matches the manuscript.
  - I lifted every ray to every middle placement for each n=4..27 and took the exact max purity. It equals P_conj(4,n) for every n in 4..27, with a unique maximizer each time: the single spike for n<=13, and the central spectrum at h=ceil(3n/2) for n>=14.
  - I also checked the vector-cut proposition by hand: the partial transpose of xx^* has spectrum {v_i^2} U {+-v_i v_j} U {0}, and pairing descending lambda with ascending eigenvalues is the von Neumann minimum. It is correct.
  - Conclusion: for the open range 4<=n<=27, the upper bound is fully re-verified here and attainment rests on a published inclusion. Ma's infinite-range certificates were not re-checked, and they are not needed, because Tran's Theorem A covers n>=28.
- Numerical precedent: Ahiable-Kothakonda-Winter, arXiv:2608.03390v2, Fig. 6 and Conj. 6.7. Multistart SLSQP for m=4, 4<=n<=20 found the APPT max equal to the polytope max, with the same branch switch at n*~13.71. So the answer was conjectured with numerical support before Ma.
- Source: Tran arXiv:2611.01492v1. I read the full TeX source. Theorem A is exactly as quoted (m=4 needs n>=28). Sec. 3.x "Sharpness for the outer polytope" shows the G_2/G_m polytope fails at n=27. The Conclusion states the m>=4 range below the bound, and n_0, as open. Ma's extra cuts are exactly the "APPT information beyond the two inequalities" that Tran said was needed.

WHAT REMAINS OPEN:
- 4 (x) n: nothing, as far as purity maximum, maximizer uniqueness and n_0 go (n_0(4)=14, since the single spike wins for n<=13). APPT = ASEP for 4 (x) n in general is still open, but that is a different problem.
- 5 (x) n (if Ma's Thm 2 is right): the exact maximum for 5<=n<=24. AKW predicts the single spike for n<=18 (n*(5)~18.18) and the central spectrum for n>=19, so n_0(5)=19 is conjectural. Ma's own 0/1 + LP-search-cut method is the obvious tool, so scoop risk is extreme.
- 6<=m<=9 below Tran's bound (2m^2-4 or 2m^2-m-4): open, and AKW predicts the answer. For m>=10 the true maximum is unknown, because AKW is false there (Tran Thm B).

BEST KNOWN BOUNDS/PARTIAL RESULTS: m=2 (Song-Chen), m=3 (Tran 2611.01306, all n), m=4 (Ma, GitHub, all n; re-verified here for n<=27), m=5 (Ma: n>=25; Tran: n>=41), general m (Tran Thm A), counterexamples for m>=10 at n in {4m-2, 4m} (Tran Thm B).

QUERIES RUN (all 2026-12-10):
- Fetched the arXiv e-print source of 2611.01492 (full TeX) and of 2608.03390 (AKW; full TeX and the Fig. 6 PNG).
- arXiv export API, author au:Tran_Anh_T sorted by date: no Tran paper after 2611.01492.
- arXiv export API, newest first: abs:"absolutely PPT", abs:"absolute PPT", abs:"absolutely separable", abs:"absolute separability", ti:purity AND abs:APPT, abs:"positive partial transpose from spectra". The newest hit is 2611.01492 (2026-11-01). There is no arXiv follow-up on 4xn.
- Semantic Scholar citations API:
  - 2611.01492: 0 citing papers.
  - 2611.01306: only 2611.01492.
  - 2609.18568: 2611.01492, 2611.01306, 2610.12000.
  - 2608.09832: none returned.
  - 2408.11684: 2411.16461.
  - 2608.03390: 2611.01492, 2611.01306, 2610.12000, 2610.10820, 2609.18568, 2604.13169.
  - 2510.19508: the Tran papers, AKW, 2610.10820, 2605.29197, 2604.13169.
  - None of these citing papers solves 4xn. Semantic Scholar does not index GitHub preprints.
- WebSearch (extended): maximum purity absolutely PPT states "4 \otimes n" OR "ququart" OR "4⊗n" 2026. This search found the Ma GitHub repo and the-omega-institute issue #19244.
- WebSearch: "Max Ma" absolutely PPT purity 4 ⊗ n arXiv. No arXiv version found.
- WebSearch: hexagonmath absolutely PPT purity. Nothing relevant.
- GitHub search through gh (code and repositories): "absolutely PPT purity", "APPT purity", "absolutely separable purity", "Hildebrand APPT", "absolute PPT maximum purity". Code search returned nothing, and repo search found only vtkhoi/Maximum-purity (Dung-Khoi MATLAB numerics for m=2,3). gh API access to giugame/appt-purity-4xn was refused (session restriction). Repo files were read through raw.githubusercontent.com (curl) and the GitHub web pages through WebFetch.
- Zenodo API and hexagonmath.org: BLOCKED by the session proxy (HTTP 403), so they were NOT checked.

SOURCES CHECKED:
- arXiv:2611.01492 (full TeX): Theorem A confirmed; the open statement in the Conclusion confirmed; it uses ChatGPT for symbolic computations.
- arXiv:2608.03390v2 AKW (full TeX + Fig. 6): numerics for m=4, n<=20 agree with the conjecture.
- github.com/giugame/appt-purity-4xn: README, manuscript/main.tex (read Secs. 1-3), repo/APPT.lean, repo/verify.py, repo/BUILD-REPORT.txt (Lean build passes; 225 rays, 34104 vertices, 448 certificates). The 4xn solution is described above. The Lean was not built here.
- github.com/the-omega-institute/trureturing/issues/19244 (opened 2026-10-19): an AI-agent research task targeting exactly 4xn for 7<=n<=13, bound (4n+8)/(4n+2)^2. It claims no proof. It shows independent AI-lab activity on this exact problem.
- github.com/vtkhoi/Maximum-purity: MATLAB numerics for m=2,3. Not relevant to m=4.
- Semantic Scholar citation lists: see above.
- 2610.12000 (Bell-diagonal APPT), 2610.10820, 2603.20717 (three-eigenvalue extreme points): titles and abstracts only; none addresses the 4xn purity maximum.

NOTES:
- Statement drift: none in the scout statement relative to Tran. The "smallest instance 4<=n<=27" is correct per Tran, but it is now closed by Ma's GitHub preprint, posted 2026-12-01, which is after the scout snapshot.
- The triage section's "no forward citations" was correct for arXiv and Semantic Scholar. The solution exists only on GitHub, which supports the sister-check lesson that GitHub search is mandatory.
- The narrowest clean target that might still be open: m=5, 5<=n<=24 (e.g. the single n=24, or n in 19..24, where AKW predicts the central spectrum), assuming Ma's Thm 2 holds. Running his method (vector cuts plus a 25-dimensional cone) on n<=24 is the obvious next step, and someone, including Ma, is likely to do it soon. I do not recommend pursuing m=4 at all.
- N = 1 (the 4xn problem is already solved; any novelty would be at most an independent arXiv write-up or a formal check). T = 0.95 for reproducing m=4 (this pass already re-verified it in minutes). For the fallback m=5, n<=24: N ~ 2, T ~ 0.5, with very high scoop risk.
