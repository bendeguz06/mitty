# Literature check: cqc-conjecture-2x3

Date of check: 2026-12-10 (lit-checker, standard-tier TRIAGE)

```
VERDICT: OPEN-CANDIDATE (needs heavy novelty pass). Confidence: med.
         No source found settling qubit-qutrit CQC as of 2026-12-10. Every 2026 source calls it open
         (latest arXiv version of 2608.14806, 2026-12-05, still says 2x3 open; Zenodo 23933731 Nov 2026 lists
         "the full qubit-qutrit CQC question" as open). A very active AI-agent community watches it.
```

## CITATIONS
- Source: arXiv:2608.14806 (Zhang, Qian). Original: Schneeloch-Broadbent-Howell PRA 90 062119 (2014).
- Related 2026: Wang-Wang-Chen arXiv:2608.04916 (2x2 holds); arXiv:2608.03828 (counterexamples d>=3, CC rank two, no 2x3); Zenodo 21636995 "Exact qutrit counterexample to the CQC conjecture" (2026-07-28); Zenodo 10.5281/zenodo.23933731 "Sharp qutrit discrimination and unavoidable correlation overcounting for complementary measurements" (2026-11-04, anonymous, computer-assisted exact SOS; answers Sec. 11(4); proves every pair fails for qubit x n>=4 d; says full qubit-qutrit open); Iqbal arXiv:2509.08286.
- GitHub: the-omega-institute/trureturing PR 33850 (closed 2026-11-24): qubit-qutrit product-anchor convexity, "full qubit-qutrit CQC inequality remains open"; Okidoki9903/unsolved-science issue 3930 (2026-12-02, open): the 2x3 problem posed as a Lean target; lean4human repo (2026-12-10) disproves pure-state ECQC in d=5 (different statement).

## WHAT REMAINS OPEN
Whether CQC holds for all states and all MUB pairs on C^2 (x) C^3 (and C^3 (x) C^2).

## BEST KNOWN
Holds: qubit with unbiased readout (any Bob POVM); two-ray equal mixtures (gap >= 0.1005 nat per Zenodo, > 1/32 per source); faithful product-anchor Hessian. Fails: every other dimension pair.

## QUERIES RUN (all 2026-12-10)
1. WebSearch: complementary quantum correlations conjecture 2x3 counterexample qubit qutrit
2. WebSearch: github CQC conjecture Schneeloch Broadbent Howell Lean counterexample (no relevant hit)
3. arXiv API id_list 2608.14806 (abstract of latest version, updated 2026-12-05; 2x3 still open)
4. INSPIRE API arxiv:2608.14806 -> 0 citations.
5. GitHub issue search: "complementary quantum correlations", "qubit qutrit complementary quantum correlations", "ECQC", "Qian complementary quantum correlations", "CQC 2x3", "qubit-qutrit CQC repo:trureturing", "Schneeloch ..." 
6. Zenodo API: "complementary quantum correlations", "qubit qutrit complementary mutual information"
7. WebFetch arxiv abs 2608.04916, 2608.03828.
8. GitHub PR 33850, issue 3930 bodies read.
Not done: Semantic Scholar / Google Scholar cited-by of Schneeloch 2014 (only web-search level), github code search (needs auth), reading the full v4 body.

## SOURCES CHECKED
- arxiv.org/abs/2608.14806 (API): open as of 2026-12-05.
- arxiv.org/abs/2608.04916: qubit-qubit only.
- arxiv.org/abs/2608.03828: d>=3 classical states; no 2x3.
- zenodo 23933731: partial, 2x3 explicitly open.
- github trureturing PR 33850: partial, open.
- github Okidoki9903/unsolved-science 3930: open problem listing.

## NOTES
- Caution: Zenodo 23933731 shows reviews by AI with exact SOS; the authors say the full problem is open.
- Authors' remark that random searches miss qutrit counterexamples is consistent with the tiny violation margins (e.g. ~1e-7 nats in other dims). A 2x3 counterexample, if any, would be of the same structural-tiny type, so a naive search is unlikely to succeed. The reverse-direction sign evidence: all 2x3 families found obey CQC with margin 0.1.
- Statement drift: the Okidoki issue phrase "Does the inequality hold for every state and every choice" matches source. Open problem 4 as quoted asks about "smallest counterexample", consistent.
