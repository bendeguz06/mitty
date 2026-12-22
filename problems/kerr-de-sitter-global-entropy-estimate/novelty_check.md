# Novelty re-check: global three-coefficient Kerr–de Sitter estimate (2026-12-21)

Claim checked (draft `examples/algebra/entropy/draft.tex` §2, eqs. (kerr), (intrinsic), (cert)): for 4D Kerr–dS, Λ=3g²≥0, fixed J, event-horizon branch with T>0 (and its T=0 boundary at positive area),
B + (3/2)τ + (3/8)τ² + (17/4)u ≤ 1, equality only at extremal flat Kerr, each coefficient optimal with the others fixed; proof by the explicit positive decomposition (cert) in u, w.

```
VERDICT: OPEN (confidence med) — no prior statement of the global inequality (or an equivalent/stronger one, or a corollary of a published one) was found. Two one-parameter SLICES of it are elementary consequences of prior work (see below); the joint two-variable estimate and its decomposition were not found anywhere.

CITATION(S):
- K.-P. Lu, H. Lü, arXiv:2507.17812 (only v1 exists, 2025-07-23; v2–v4 return 404), Phys. Rev. D 112, 084030 (2025), DOI 10.1103/3hqz-45z5. §3.1 (α=1/(2√(2π)) fixed by extremal Kerr), §3.3 + App. C (Kerr-dS upper bound B≤1 only, numerically). No τ, τ² or u corrections in v1.
- K.-P. Lu, H. Lü, R.-Q. Yang, arXiv:2610.35264v1 (2026-10-26), eq. (1.7): refined bound R≥0 proposed for asymptotically flat STATIC cases; Conclusion explicitly lists "rotating" configurations as an open problem and Λ>0 is not treated.
- E. Mariani, C. Toldo, arXiv:2505.02674v1, eqs. (2.19), (2.21), (3.5)–(3.7): cold near-extremal Kerr-dS, S=S0+2T/M_gap, M_gap=−(ℓ²+3r0²)Δ(r0)/(4π²r0³(r0²+ℓ²)).
- D. Anninos, T. Anous, arXiv:1002.1717 (JHEP 08 (2010) 131), §3 and App. A: fixed-J specific heat of Kerr-dS and its sign regions.
- WSGMReallyAi/lean-small-problems, commit 7e538a9 (2026-12-20), notes/rotating-heat.md + RotatingHeat.lean: unrefereed, Lean-checked (self-reported) exact flat-Kerr curve of B+3τ/2 versus τ.

WHAT REMAINS OPEN: n/a (not a "solved" problem). What is NOT covered by any source found: the coupled estimate in (τ,u) on the g>0, T>0 interior, the identity (intrinsic) for 8x³(B+3τ/2) in u,w, the decomposition (cert), the equality characterisation, and joint optimality on g>0, T>0 paths.

BEST KNOWN BOUNDS/PARTIAL RESULTS (pieces of the claim):
1. Coefficient 3/2 at g=0 (flat Kerr): follows from Lu–Lü's flat-Kerr thermodynamics (§3.1) by one-variable algebra, and is a direct corollary of the exact flat-Kerr curve in lean-small-problems (H(√2τ)/√2 ≤ 1). LLY (1.7) proposes R≥0 only for static solutions with α=1/(4√π); for rotation with that α it fails (lean-small-problems shows y>1 for every J≠0 Kerr–Newman), so the rotating 3/2 statement needs the Kerr α. The 3/2 coefficient in a de Sitter (u>0) setting: not found.
2. Coefficient 3/8 at g=0: the u=0 slice B+3τ/2+3τ²/8≤1 is a one-variable corollary of the exact flat-Kerr curve. I checked numerically that R/τ² decreases from 2−√2≈0.586 (w=0) to 3/8 (w→1), matching the draft's u=0 formula. Nobody states the 3/8 coefficient explicitly in any source seen.
3. Coefficient 17/4 on the T=0 (cold) boundary: from Mariani–Toldo (3.6)–(3.7), U=M_gap/2 at T=0. I re-derived B_cold=(1−6h−3h²)/((1+h)√(1+3h)), h=g²r0², u=2h/(1+3h), so B_cold=1−17u/4+O(u²). Numerically 1−B_cold−17u/4 ≥ 0 on 0<h<1/3 (min ≈5×10⁻⁶ near h→0, as expected at second order). So the whole τ=0 slice (exact, not just the slope) is an elementary corollary of Mariani–Toldo. They do not state an entropy/specific-heat bound or a coefficient.
4. Fixed-J heat capacity of Kerr–dS: Anninos–Anous give the formula and phase diagram; Lu–Lü (58)–(59) give the same U. The earlier recheck found the original Appendix C sign (B≤1) to be an elementary corollary of Lu–Lü (43)–(46), (58)–(59). I agree with that narrow conclusion. It says nothing about the corrections.

QUERIES RUN (2026-12-21):
- arXiv abs pages 2507.17812 v1..v4 (HTTP 200, 404, 404, 404).
- export.arxiv.org API: id_list=2507.17812,2610.35264,2505.02674 (versions/comments); id_list=2512.09930,2512.24421 (abstracts).
- export.arxiv.org API search: all:"specific heat" AND all:"Kerr-de Sitter" AND all:entropy AND all:bound (0); abs:"specific heat bound" (0); abs:"entropy bounded" AND abs:"specific heat" (1, unrelated 1508.04951); abs:"Penrose-like" AND abs:"specific heat" (0); ti:"specific heat" AND ti:entropy AND ti:bound* (only 2507.17812).
- Semantic Scholar API: citations of arXiv:2507.17812 (4), of 2610.35264 (0), of 2505.02674 (10); paper record of 1002.1717.
- WebSearch (extended): "Kerr-de Sitter" "specific heat" entropy bound "fixed angular momentum" inequality optimal coefficient.
- WebSearch: "Black hole entropy bounded by the specific heat" Lu Phys. Rev. D 112 084030.
- WebSearch: Kerr de Sitter black hole inverse heat capacity upper bound entropy temperature cosmological constant correction "Lu" 2026 rotating specific heat bound.
- scripts/github_search.py with terms "Kerr-de Sitter specific heat entropy bound", "entropy bounded by the specific heat", "Kerr de Sitter heat capacity fixed angular momentum", "Penrose-like inequality specific heat", arXiv 2507.17812, name kerr-de-sitter-entropy-specific-heat-y4. Repo/code searches ran. Issue/PR searches were NOT SEARCHED (GraphQL 403). Zenodo was NOT SEARCHED (host blocked). Full log in github_search.md.
- Supplementary gh REST: search/issues (is:issue / is:pull-request) for "2507.17812", "2610.35264", "Kerr-de Sitter" entropy "specific heat", "entropy bounded by the specific heat", Kerr de Sitter heat capacity fixed angular momentum; search/code for "2610.35264" and "2505.02674" Kerr. See github_search.md.

SOURCES CHECKED:
- arxiv.org/pdf/2507.17812v1 (full text, pdftotext): §3.1, 3.3 and App. C give only B≤1 for Kerr-dS (Y4≥0 by plot). No refinement.
- arXiv 2507.17812 v2+: do not exist (404). The journal-version difference cannot be checked from arXiv.
- journals.aps.org/prd/abstract/10.1103/3hqz-45z5: NOT ACCESSED (proxy 403; WebFetch DNS refusal). doi.org: NOT ACCESSED (403). api.crossref.org, inspirehep.net: NOT ACCESSED (403). The only journal-version info seen is the abstract paraphrase in a web-search snippet. It matches v1 and mentions no Kerr-dS refinement, but this is NOT evidence about the full text.
- arxiv.org/pdf/2610.35264v1 (full text): (1.7) static only; Conclusion calls rotating configurations open; no Λ>0 treatment.
- arxiv.org/pdf/2505.02674v1 (full text): (2.19), (2.21), (3.4)–(3.7) read; cold-branch linear response confirmed and converted (above). No bound statements.
- arxiv.org/pdf/1002.1717 (full text grep): fixed-J specific heat, App. A explicit formula, sign regions; no entropy-bound inequality.
- S2 citing papers of 2507.17812: 2610.35264 (LLY, above); 2512.09930 Yang–Lu–Lü (EMMD thermodynamics without solutions, static, not Kerr-dS); 2512.24421 Li–Khodabakhshi–Lü (horizon-formation time, unrelated); Herrmann–Pohlig 2026 "Reversible evaporation and the entropy of black holes" (no arXiv id; title/abstract-level only, not read in full; no indication of Kerr-dS).
- S2 citing papers of 2610.35264: none indexed.
- S2 citing papers of 2505.02674 (10; titles checked): near-extremal quantum/one-loop/log corrections, Nariai, Dirac pair creation. None about entropy–specific-heat inequalities. I did not read their full texts (one-loop Kerr-(A)dS papers 2506.08959 and 2510.18035 refine near-extremal thermodynamics but not as global classical bounds).
- github.com/WSGMReallyAi/lean-small-problems (cloned, notes/rotating-heat.md read): flat Kerr–Newman/Sen/STU exact regions; no Λ. It is the closest prior art for the g=0 slice.
- Other GitHub hits: digest bots / RSS mirrors (ehijano/rss_fetch, FangruLinghu/PaperCode, refrain1539/arxiv-bot#103, etc.). No content.
- Web-search hits 1612.03248, 1907.05883, hep-th/0201128, 1301.5926: Kerr-dS thermodynamics (other ensembles, Schottky peaks, isoperimetric volumes). None states this inequality.

NOT ACCESSED: APS journal full text and abstract page; doi.org; Crossref; INSPIRE (literature search and citations); Google Scholar (no tool); zbMATH Open (not attempted, physics topic, low yield); Zenodo; GitHub issue/PR GraphQL search (partially replaced by REST); Lean Zulip (not searched). Forward citations therefore rely on Semantic Scholar alone, which indexes 4 citers of 2507.17812 and 0 of 2610.35264 (only ~2 months old).

NOTES:
- The verdict is "no prior statement found", not a priority claim. Confidence is med, not high, because the journal full text and INSPIRE/Google Scholar citation lists were inaccessible, and 2610.35264 is recent enough that follow-ups may be unindexed.
- Novelty should be framed as: the coupled (τ,u) estimate with the explicit certificate, and joint optimality on g>0, T>0 paths. The g=0 slice (3/2, 3/8) should be credited as following from the exact flat-Kerr curve (Lu–Lü thermodynamics; made explicit, unrefereed, in lean-small-problems, Dec 2026). The T=0 slice (17/4, and in fact the full τ=0 inequality) should be credited as an elementary consequence of Mariani–Toldo (3.6)–(3.7). The README's statement "U=M_gap/2" is correct; I re-derived the closed form.
- Optimality of 17/4 with τ=0 is immediate from Mariani–Toldo. Optimality of 3/8 at u=0 is immediate from the flat curve. The draft's g>0, T>0 sharpness paths add only the "even restricted to g>0, T>0" qualifier.
- Repo outside the known list worth adding to KNOWN_REPOS: WSGMReallyAi/lean-small-problems (black-hole thermodynamic inequalities in Lean, cites 2507.17812/2610.35264).
- Convention caveat stands: the draft uses J=ma/Ξ² (Dolan et al. 1301.5926 eq. 5.16). Lu–Lü's AdS text prints Ma/Ξ² with M=m/Ξ². With J=K the sign of U can flip (draft §3), so comparisons with any source must check the J convention.
```
