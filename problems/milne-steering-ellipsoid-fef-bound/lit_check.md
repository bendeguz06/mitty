# Literature check: milne-steering-ellipsoid-fef-bound

Date of check: 2026-12-10 (lit-checker, standard-tier triage, ORCHESTRATOR sections 3 and 7)

```
VERDICT: OPEN-CANDIDATE (needs heavy novelty pass); confidence med.
         No proof or counterexample found. Not promoted: Semantic Scholar/Google Scholar and the
         2016 thesis full text were not accessible. 2406.03945 restates the CHSH and F3
         versions; whether it also mentions the FEF conjecture was not verified.
```

## CITATION(S)
- A. Milne, D. Jennings, S. Jevtic, T. Rudolph, PRA 90, 024302 (2014), arXiv:1404.3951, Conjecture 2 (f(rho) <= 1 - c/2) and Theorem 3.

## WHAT REMAINS OPEN
f(rho) <= 1 - c/2 for general two-qubit states. Only canonical states are proved, with the stronger bound (1+sqrt(1-c))^2/4.

## BEST KNOWN BOUNDS / PARTIAL RESULTS
Theorem 3 (canonical). Numerics: 10^5 random states (source); own 3e5 sample check, no violation (max excess -2.6e-4, occurring near c=0).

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
- STATEMENT DRIFT FLAG: the conjectured bound 1 - c/2 is strictly weaker than the proved canonical bound (1 - c/2 - c^2/16 - ...) for c>0; "tightly" in the source is only true at c=0. A tight general-state bound might be stronger (possibly the canonical one, if filtering never helps FEF at fixed c), so a counterexample to the canonical-sharp bound would not refute the conjecture. The scout record's claim that equality holds at maximally obese states is for Theorem 3's bound, not for 1-c/2.
- Because 1-c/2 is not tight, the conjecture may be easier than CHSH (slack for c>0); it is also worth testing the conjecture f <= (1+sqrt(1-c))^2/4 for general states numerically (if false, the true general-state sup lies between).
- Tractability: finite-dimensional, FEF closed form from singular values of T (f=(1/4)(1+sum |t_i| with sign by det T)). Same filtering reduction as the CHSH case: rho determined by canonical rho~ (physical ellipsoid with centre c) and Bob's Bloch vector b. Equality only at c=0 makes boundary analysis simple. Plausible numerical + SOS/real-algebraic proof.
- No AI-assisted claim found.
