# Literature check: milne-steering-ellipsoid-chsh-bound

Date of check: 2026-12-10 (lit-checker, standard-tier triage, ORCHESTRATOR sections 3 and 7)

```
VERDICT: OPEN-CANDIDATE (needs heavy novelty pass); confidence med.
         No proof or counterexample found in INSPIRE forward citations (35 + 4), web search, or the
         accessible literature. Not promoted beyond candidate: Semantic Scholar/Google Scholar and the
         2016 thesis full text were not accessible.
```

## CITATION(S)
- A. Milne, D. Jennings, S. Jevtic, T. Rudolph, PRA 90, 024302 (2014), arXiv:1404.3951, Conjecture 1.
- Restated as hypothesis: "Locally inaccessible hidden quantum correlations", arXiv:2406.03945 (2024): "currently lacking an analytical proof", numerics 10^8 states.

## WHAT REMAINS OPEN
beta(rho) <= max[2 sqrt(2(1-c)), 2] for every two-qubit state with b<1 (non-canonical states); only canonical states are proved.

## BEST KNOWN BOUNDS / PARTIAL RESULTS
Theorem 1 of 1404.3951 (canonical states, tight at maximally obese states). Numerics only for general states. Own 3e5-sample random check: no violation (max excess -7e-4).

## QUERIES RUN (all 2026-12-10)
1. WebFetch arxiv.org/abs/2406.03945 (2026-12-10): abstract says result holds "modulo a conjecture on quantum steering ellipsoids"; conjecture "currently lacking an analytical proof", numerics only.
2. INSPIRE API /api/arxiv/1404.3951 -> recid 3013697; refersto:recid:3013697 (2026-12-10): 35 citing papers, all titles reviewed. Candidates examined: 2406.03945, 2007.00697, 1411.7449, 2307.16524, 2005.06339, 2605.29019, 2607.00346, 2602.09903, Xing-Yang Phys. Scr. 101 135103 (2026), Wollmann et al. (Maximisation of QC under local filtering). None claims a proof/disproof (abstracts of Xing-Yang and Wollmann read).
3. INSPIRE refersto:recid:2795448 (2406.03945) (2026-12-10): 4 citing (2506.19026, 2611.14173, Xing-Yang, one on hidden non-n-locality); none about the QSE conjecture.
4. WebSearch (2026-12-10): steering ellipsoid centre CHSH violation bound conjecture proof two-qubit Milne -> only 2406.03945 etc.; no proof.
5. WebSearch (2026-12-10): "fully entangled fraction" "steering ellipsoid" centre bound 1 - c/2 -> only 1404.3951.
6. WebSearch (2026-12-10): Milne thesis 2016 steering ellipsoid conjecture -> thesis found (Imperial SPIRAL, core.ac.uk); full text NOT accessible (download returned HTML), so thesis content unverified.
7. WebSearch (2026-12-10): AI proves/counterexample steering ellipsoid conjecture 2025 2026 -> nothing.
8. WebSearch (2026-12-10): Xing Yang bounding entanglement Bell nonlocality QSE -> paper not indexed by search; INSPIRE abstract read (volume-based bounds, no mention of the conjecture).
9. pdftotext of arXiv 1404.3951 PDF (2026-12-10): read Secs. I-VI, Conjectures 1-2, Theorems 1,3, Fig. 2 caption.
10. Local numerics (random states, ranks 1-4, 3e5 samples) (2026-12-10): no violation of either conjecture.
11. Semantic Scholar API citations of 1404.3951 (2026-12-10): FAILED HTTP 429, not used. Google Scholar not accessed. zbMATH not queried.

## SOURCES CHECKED
- https://arxiv.org/pdf/1404.3951 : conjectures verbatim; only canonical-state theorems proved; Fig. 2 10^5 states.
- https://arxiv.org/abs/2406.03945 : QSE conjecture still unproved (June 2024), numerics 10^8 states.
- INSPIRE citing lists (above): no resolution.
- Xing, Yang, Phys. Scr. 101 135103 (2026): volume-based bounds on entanglement/Bell nonlocality; abstract does not address the centre-based conjecture (full text not read).
- Milne PhD thesis 2016 (spiral.imperial.ac.uk bitstream 80dcfa88-4b33-403f-99d3-0acee73bbe72): NOT accessible; abstract/ToC suggest no such proof (ToC: maximal volume ellipsoids, obese states, monogamy).
- Semantic Scholar: inaccessible (429). Google Scholar: not directly accessible. MathOverflow/blogs: web searches surfaced nothing.

## NOTES
- No AI-assisted claim found.
- Statement-drift risks: (i) ellipsoid is Alice's, c=|(a-Tb)/(1-b^2)|, requires b<1; (ii) 2406.03945 uses normalised B=beta/2 and label c_B (possible side swap); (iii) "tightly" is true (maximally obese states, canonical case).
- Tractability: finite-dimensional (15 real params). Reduction: filtering by Bob maps rho to canonical rho~ with same c; rho = (1 x sqrt(2 rho_B)) rho~ (1 x sqrt(2 rho_B)) / norm, so beta(rho) is a function of canonical T~ and Bob's Bloch vector b (rho_B = (1+b.sigma)/2), with rho~ physical iff the Milne et al. conditions hold. The conjecture becomes a 2-block optimisation over (canonical state with given c, filter b), good for numerical global optimisation and possibly an analytic proof.
