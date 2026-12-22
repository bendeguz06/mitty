# kerr-de-sitter-global-entropy-estimate

**Slug:** `kerr-de-sitter-global-entropy-estimate`  
**Source:** Mitty draft examples/algebra/entropy/draft.tex Sec. 2, refining Lu-Lu arXiv:2507.17812 Appendix C and Lu-Lu-Yang arXiv:2610.35264 eq. (1.7)  
**Source type:** derived from `kerr-de-sitter-entropy-specific-heat-y4` (intended reading flagged by its probe)  
**Recorded:** 2026-12-21

## Original statement (verbatim from source)

Global entropy-derivative estimate for four-dimensional Kerr–de Sitter black holes at fixed angular momentum (candidate refinement of Lu–Lü, arXiv:2507.17812, eqs. (3)–(4), (19), Appendix C; static refinement R ≥ 0 proposed by Lu–Lü–Yang, arXiv:2610.35264, eq. (1.7)).

Setting. Four-dimensional Kerr–de Sitter with Λ = 3g² ≥ 0, horizon radius r = r₊ > 0 and rotation parameter a, with Ξ = 1 + a²g² (de Sitter sign), horizon equation Δ(r) = (r² + a²)(1 − g²r²) − 2mr = 0, entropy S = π(r² + a²)/Ξ, Hawking temperature T = [1 − a²/r² − (3 + a²/r²)g²r²]/(4π r (1 + a²/r²)), and angular momentum J = ma/Ξ² (Dolan–Kastor–Kubizňák–Mann–Traschen, arXiv:1301.5926, eq. (5.16)). Let U = (∂T/∂S)_{J,g}, α = 1/(2√(2π)), and define
  B = S^{3/2} U / α,   τ = √S · T / α,   u = g² S / π.

Claim. On the event-horizon branch with T > 0, and by continuity on its zero-temperature boundary at positive area,
  B + (3/2) τ + (3/8) τ² + (17/4) u ≤ 1,
with equality only at extremal flat Kerr (g = 0, T = 0). Moreover each of the coefficients 3/2, 3/8 and 17/4 is optimal with the other two held fixed, even when the tests are restricted to g > 0 and T > 0.

## Interpretation
(orchestrator: record any reading of ambiguous quantifiers or definitions here, explicitly)

<!-- Everything above this line is the problem. Everything below is context: known results,
     scores, residuals. `scripts/statement_view.py --original` prints only the part above. -->

## Known results
(none recorded yet; the lit-checker fills this in with citations: partial results, last known
status and its date, refutations, claims found on GitHub/Zenodo)

### Novelty re-check of the draft, 2026-12-21 (lit-checker step 6; full log in `novelty_recheck.md`)
Verdict: OPEN (confidence med). I found no prior statement of the coupled inequality, of its method (the intrinsic u, w, x, n coordinates and a positive certificate) or of its key lemmas.
- Lu–Lü, arXiv:2507.17812v1 (23 Jul 2025; only arXiv version; PRD, DOI 10.1103/3hqz-45z5, journal version NOT ACCESSED): B ≤ 1 for
  Kerr–dS (eqs. (3), (5), (20); Sec. 3.4, App. C) is supported only by a numerical plot of Y₄ ≥ 0. They give no analytic proof and no τ, τ² or u terms.
- Lu–Lü–Yang, arXiv:2610.35264v1 (26 Oct 2026): the refinement U ≤ 1/(4√(πS³)) − 3T/(2S), eq. (1.7), is for static solutions only. Their conclusion
  calls the rotating case an open problem. Semantic Scholar shows 0 citations as of 2026-12-21.
- WSGMReallyAi/lean-small-problems @7e538a9 (unrefereed, Lean 4), `notes/rotating-heat.md` and `RotatingHeat.lean`: exact fixed-temperature
  range of y = √2(B + 3τ/2) for flat Kerr–Newman and Kerr–Sen, with the Kerr envelope. This is the g = 0 slice. It has no de Sitter content.
- Mariani–Toldo, arXiv:2505.02674 (JHEP 02 (2026) 052), eqs. (3.5)–(3.7): U = M_gap/2 on the cold branch at fixed J. This gives the T = 0 slice
  and the slope 17/4 by one-variable algebra.
- Anninos–Anous, arXiv:1002.1717: explicit C_J(r₊,a) (App. B) and its sign regions (Sec. 3). No bound is stated.
- Forward citations of 2507.17812 (4), 2610.35264 (0), 2505.02674 (10) and 1002.1717 (62), via Semantic Scholar: none states a Kerr–dS
  specific-heat or entropy bound.
- Citation-number issues in the draft, checked against arXiv v1: LL "(55)" should be (57)/(58) (or (60) for dS directly); LL "(57)" should be (59) for the J check;
  LL "(3)–(4), (19)" should be (3), (5), (20); AA "App. A" should be App. B.
- Orchestrator check, 2026-12-21, against the TeX source of arXiv:2507.17812v1 (numbering every display equation without \nonumber): (3) is the inequality −T/(2S) ≤ U ≤ αS^{−3/2}, (4) gives the values of α, (19) is Y₂ ≤ 0, (55) is the Kerr–AdS Δ, Ξ definitions, (57) is the AdS Y₁, (58) is the Kerr–dS T and S, and (59) is the Kerr–dS Y₂. The draft's LL numbers (3)–(4), (19), (55), (58), (57) are therefore correct; the renumbering suggested in the line above is not adopted. The AA appendix reference was corrected to App. B, which holds the C_J expression.

## Notability evidence
(to be filled by lit-checker)

## Tractability notes
(orchestrator fills in after lit-check)

## Scores (orchestrator, initial)
N = 2, T = 0.1
