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
