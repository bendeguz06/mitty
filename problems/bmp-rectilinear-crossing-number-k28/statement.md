# bmp-rectilinear-crossing-number-k28

**Slug:** `bmp-rectilinear-crossing-number-k28`  
**Source:** Brass–Moser–Pach, Research Problems in Discrete Geometry, ch. on crossing numbers / convex quadrilaterals; Ábrego et al. survey 'The rectilinear crossing number of K_n: closing in (or are we?)'; OEIS A014540; MathWorld 'Rectilinear Crossing Number'  
**Source type:** BMP (rectilinear crossing number) / OEIS A014540

## Original statement (verbatim from source, as recorded by scout)

Determine $\overline{\mathrm{cr}}(K_{28})$, the rectilinear crossing number of the complete graph on 28 vertices (minimum number of crossings in a straight-line drawing; equivalently the minimum number of convex quadrilaterals among 28 points in general position). Known: $\overline{\mathrm{cr}}(K_{28}) \in \{7233, 7234\}$.

<!-- Everything above this line is the problem. Everything below is context: known results,
     scores, residuals. `scripts/statement_view.py --original` prints only the part above. -->

## Known results (per scout; the lit-checker extends this with citations)
Exact values known for n <= 27 and n=30; for n=28 value is 7233 or 7234 (Ábrego, Fernández, Aichholzer et al.).

Added by the lit-checker, 2026-12-22 (details, access gaps and exact citations in `lit_check.md`):

- **Claimed resolution, unrefereed and not replayed here: 7234.** K. Nikula-Gill with GPT 6.2 Astra, 2026-11-27, github.com/KalleNikula-Gill/math-results, `results/k28-rectilinear-crossing`, commit 4daeca6. Manuscript and Lean theorem `K28.minimum_28`; the Lean proof uses `native_decide`, so it also trusts the compiler. It contains a full proof, so independent solvers and reviewers should not open it first.
- Lower bound 7233, also for pseudolinear drawings: Ábrego, Cetina, Fernández-Merchant, Leaños, Salazar, arXiv:1102.5065v2 (2011), Section 6. Same paper, Table 1: exact values for n <= 27; Table 2: 63 <= h(28) <= 64.
- Upper bound 7234: Aichholzer's point set (page not accessed). Sets from rcn-records and rcn-search, and the coordinates in the claim above, were recounted here: 7234 crossings, 63 halving lines.
- cr(K_30) = 9726: Cetina, Hernández-Vélez, Leaños, Villalobos, arXiv:1009.4736v2 (2011), Theorem 2. Its 3-decomposability theorem needs n divisible by 3.
- 7233 holds iff the (<=k)-edge vector is 3,9,18,30,45,63,84,108,135,167,205,249,314 (so h = 64). 7234 holds iff the vector is the same through k = 11 and h = 63. Arithmetic from 1102.5065v2, eq. (3), ineq. (2) and Theorem 2.
- Structure for equality up to k = 8: triangular hull, four outer triangular layers, e_j = 3(j+1). Aichholzer, García, Orden, Ramos, arXiv:0801.1036v2 (2008), Theorems 6 and 8, Corollaries 7 and 9.
- No improvement from AI search: Choi, Lidický, Kim, Joo, arXiv:2612.20719v1 (2026-12-13), table row n = 28; rhyschappell/rcn-records (2026-08-04).
- No source was found that determines h(28) or the pseudolinear crossing number of K_28.

Last known status (per scout, 2026-12-22T08:15:00+00:00): Open as of 2026 (MathWorld/OEIS; no 2025–2026 resolution found).

## Notability evidence
Classical Erdős–Guy problem; Rectilinear Crossing Number Project (Aichholzer); OEIS A014540.

## Tractability notes (per scout)
Binary choice. Lower bounds come from <=k-edge inequalities (Ábrego et al., Aichholzer et al.); upper bounds from heuristic point-set search. Either improved <=k-edge lower bound reasoning for n=28 (possibly an LP/IP over k-edge vectors with extra combinatorial constraints) or a better 28-point set (local search from known 27/29/30-point optima) would settle it. Good computational target.

## Scores (orchestrator, initial)
N = 3, T = 0.1
