# Novelty re-check (lit-checker step 6): kerr-de-sitter-global-entropy-estimate

Date: 2026-12-21. Inputs read: `scripts/statement_view.py kerr-de-sitter-global-entropy-estimate --original` and
`writeup.tex`. I did not read the earlier novelty report (`novelty_check.md`) or the verification reports. The search was done from scratch.
Unrefereed draft. This report is a literature audit. It is not a review of the proof.

```
VERDICT: OPEN (confidence med)
```
OPEN here means that no prior statement of the theorem, of an equivalent or stronger inequality, or of the method was found.
The confidence is "med", not "high", for three reasons. Semantic Scholar keyword search was mostly rate-limited (429). The journal version of
2507.17812 (PRD 112, 084030), INSPIRE, Google Scholar, ADS, zbMATH, Zenodo and the GitHub issue/PR GraphQL path were NOT ACCESSED. The REST fallback did run.
Lastly, the result is a two-parameter algebraic inequality about an explicit family. An expert could reproduce it quickly, and a missed preprint stays possible.

## CITATION(S)
No paper or repository states the theorem. The closest sources:
- K.-P. Lu, H. Lü, *Black hole entropy bounded by the specific heat*, arXiv:2507.17812 (v1 is the only arXiv version: submitted 23 Jul 2025,
  "Latex, 25 pages, 2 figures in Appendix"). Journal: Phys. Rev. D, DOI 10.1103/3hqz-45z5 (Semantic Scholar record). Sec. 3.4 and App. C
  treat Kerr–dS. They reduce Y₂ = U − αS^{-3/2} ≤ 0 (α = 1/(2√(2π)), eqs. (3), (5), (20)) to the sign of Y₄(x,y) and **only plot Y₄ ≥ 0
  numerically** (their Fig. 3). They give no analytic proof, no T-term, no τ² term, no Λ-term and no sharp constants. Their B ≤ 1 for Kerr–dS is
  implied by the draft's theorem, because τ, u ≥ 0.
- K.-P. Lu, H. Lü, R.-Q. Yang, arXiv:2610.35264v1 (26 Oct 2026, only version). They propose the refinement U ≤ 1/(4√(πS³)) − 3T/(2S)
  (eq. (1.7), label asy-golden-4D) for **static** asymptotically flat solutions, with the static α. They discuss Schwarzschild-AdS branes as well. The conclusion says
  explicitly: "A fully general proof, particularly for χ≠0, rotating, and higher-derivative configurations, remains an open problem" and
  "extending this differential framework to stationary rotating black holes would also provide a more comprehensive understanding". The paper has no Kerr or
  Kerr–dS content. Semantic Scholar lists 0 citations.
- WSGMReallyAi/lean-small-problems, commit 7e538a9, `notes/rotating-heat.md` and `LeanSmallProblems/BlackHoles/RotatingHeat.lean`
  (unrefereed, Lean 4). Problem A gives the exact fixed-temperature range of the same quantity for **asymptotically flat** Kerr–Newman
  and Kerr–Sen: y ≤ H(z), with Kerr attaining the upper envelope (`newman_region`, `kerr_sharp`). In the draft's normalization
  y = √2(B + 3τ/2) and z = √2 τ, so this is the g = 0 curve of the draft. The README, `handoff.md` and `many-charge-heat.md` contain no
  de Sitter / Λ content (grep for "de Sitter", "cosmolog", "17/4" found nothing). The repo's own note says the Lean statements were not independently reviewed.
- F. Mariani, C. Toldo, arXiv:2505.02674v1 (JHEP 02 (2026) 052). Cold Kerr–dS near extremality: eqs. (3.5)–(3.7) give
  M = M₀ + T²/M_gap and S = S₀ + 2T/M_gap at fixed J, so U = M_gap/2 on the cold branch, with M_gap from (3.6) and the cold data from (2.19), (2.21).
  The paper does not state an inequality in B, τ or u. (Aside: (2.21) in v1 prints a₀² = r₀²(3r₀²−ℓ²)/(ℓ²+r₀²), which has the wrong sign for dS on the
  cold branch. I did not chase this. The draft's cold-branch formula agrees with my independent computation: see NOTES.)
- D. Anninos, T. Anous, arXiv:1002.1717 (JHEP 08 (2010) 131). Sec. 3 ("Thermal Phase Structure") gives the sign regions of C_J. The
  explicit C_J(r₊,a) formula is in the appendix "Explicit Thermodynamic Expressions", which is **App. B** in the arXiv source (App. A is
  "Near and far expressions"). The paper states no bound on C_J.

## WHAT REMAINS OPEN (if partial)
Not partial. Relative to the literature found, the following are unpublished: (i) the global coupled inequality for g > 0, T > 0; (ii) any analytic
proof even of the weaker Lu–Lü bound B ≤ 1 for Kerr–dS; (iii) joint sharpness of 3/2, 3/8 and 17/4 along g > 0, T > 0 paths;
(iv) the intrinsic (u, w, x, n) coordinates, identity (intrinsic) and certificate (cert).

## BEST KNOWN BOUNDS/PARTIAL RESULTS
- B ≤ 1 for Kerr–dS: numerical plot only (Lu–Lü 2507.17812, App. C).
- g = 0 slice: exact flat curve and envelope in the unrefereed Lean repo above. The flat Kerr thermodynamics is in Lu–Lü Sec. 3.1
  (Z(x) monotone, extremal Kerr saturates B = 1).
- T = 0 slice: follows by one-variable algebra from Mariani–Toldo (3.5)–(3.7) (and from the C_J formula of Anninos–Anous App. B).

## QUERIES RUN (all 2026-12-21)
arXiv API (export.arxiv.org, abstract field):
1. `abs:"specific heat" AND abs:entropy AND abs:bound AND abs:"black hole"` 2025–2026 → 3 hits, only 2507.17812 relevant.
2. `abs:"Penrose-like"` → 30. Relevant: only 2610.35264 (others are geometric Penrose or tilings).
3. `abs:"Kerr-de Sitter" AND abs:"heat capacity"` → 2112.14545 (Lorentz-violating modified entropy), hep-th/0201128 (quasilocal). Neither relevant.
4. `abs:"Kerr-de Sitter" AND abs:"specific heat"` → 2112.14545 only.
5. `abs:"inverse specific heat"` → 2606.30798 (photon spheres, not relevant), 1611.06701.
6. `abs:"thermodynamic inequalit*" AND abs:Kerr` → 0.
7. `ti:"specific heat" AND ti:"black hole"` 2025–2026 → 2507.17812, 2502.02156 (BTZ). Not relevant.
8. `abs:"entropy bound" AND abs:"specific heat"` → 1508.04951. Not relevant.
9. `au:Lu_H AND (gr-qc OR hep-th)` Jul 2025–Dec 2026 → 29 papers. Titles checked: none on Kerr–dS specific-heat bounds.
10. `au:Lu_Kai_Peng` → 0 (name format). `au:Yang_Run_Qiu` 2025–26 → 0.
11. `abs:"Kerr-de Sitter" AND abs:thermodynamic` Jun 2025– → 2602.16767 (one-loop log corrections), 2512.05491 (Penrose process). Not relevant.
12. `abs:"Kerr-dS"` Jul 2025– → 4. None relevant.
13. `abs:"rotating de Sitter" AND abs:thermodynamic*` 2025– → 0.
14. `abs:"fixed angular momentum" AND abs:"heat capacity"` 2023– → 2612.08569 (Kerr–Bertotti–Robinson geometrothermodynamics), 2610.24978 (KN-AdS spinodals). Not relevant.
15. `abs:"rotating" AND abs:"specific heat" AND abs:bound` Jul 2025– → only 2507.17812.
16. `abs:"weak cosmic censorship" AND abs:"specific heat"` 2025– → 0.

Semantic Scholar API:
- Paper records: arXiv:2507.17812, 2610.35264, 2505.02674, 1002.1717 (title, venue, DOI, abstract; tldr null for all).
- Forward citations: 2507.17812 → 4 citing works (2610.35264; Herrmann–Pinkse *Entropy* 2026 "Reversible Evaporation…"; 2512.24421
  OS-collapse formation time; 2512.09930 thermodynamics without solutions). Abstracts read: none on Kerr–dS or rotating bounds.
  2610.35264 → 0 citations. 2505.02674 → 10 citing (2612.21276, 2609.01039, 2608.00363, 2606.27308, 2604.26662, 2512.04192, 2510.18035,
  2509.08046, 2507.03398, 2506.08959). Titles are all near-extremal quantum/near-horizon dynamics, none about thermodynamic inequalities.
  1002.1717 → 62 citing (listed titles checked: QNMs, Nariai, Schwinger, dS holography, Penrose process). None states a C_J or entropy bound.
- Keyword search "entropy bounded by specific heat black hole" (2024–26) → 133 hits. Only relevant: 2507.17812.
- Keyword searches "Kerr-de Sitter specific heat bound entropy", "specific heat bound rotating black hole", "Penrose-like inequalities
  specific heat", "Kerr de Sitter heat capacity fixed angular momentum", "inverse specific heat upper bound black hole entropy":
  **FAILED (HTTP 429 after retries)**. Not searched via S2. The arXiv/web searches above partly cover them.
- DOI:10.3390/e28010043 (Luongo et al., Entropy 2025): quasi-dS, static, negative specific heat. Not relevant.

Web search (WebSearch tool):
- `Kerr-de Sitter "specific heat" bound entropy fixed angular momentum inequality` (extended) → 1301.5926, 1002.1717, 1612.03248, PRD 72 064024
  (entropy/mass bounds of KdS, N-bound type: S_BH < S_dS, a different statement), 2610.35264. No fixed-J specific-heat bound found.
- `"Black hole entropy bounded by the specific heat" Lu Lü citations 2026` → only 2610.35264 as citing work.
- `"Penrose-like inequality" OR "specific heat bound" rotating black hole Kerr 2026 arXiv` → 2512.06918 (Da Xu, angular-momentum
  Penrose inequality, mass–area–J; not thermodynamic derivatives), 2512.07825 (Bakhtiarizadeh, 4πJ²/(3MV) < 1 for rotating AdS; algebraic, no C_J).
- `Kerr-de Sitter thermodynamics "heat capacity" positive polynomial certificate OR sum-of-squares` → nothing combining them.
- `rotating black hole entropy bound "S ≤ (αC/T)^{2/3}"…` → hep-th/0506233 (Cvetič–Gibbons–Kubizňák–Pope, T and area bounds), gr-qc/0003091
  (Wang–Abdalla). Neither has a specific-heat bound.
- `Mariani Toldo near-extreme Kerr de Sitter cold … "fixed J"` → 2505.02674, 2212.14356 (Castro–Mariani–Toldo, RNdS).
- `proof specific heat bound Kerr-dS black hole Lu Lü conjecture analytic proof 2026` (extended) → no proof found. Hits: 2605.02523
  (quantum KdS WCCC; abstract read, not relevant), 2312.17014, 2407.09610.
- `"2507.17812"` → no relevant hits.

GitHub: `scripts/github_search.py` log in `github_search.md`. Note: argparse kept only the last `--arxiv`, so the script searched 2610.35264 and not
2507.17812. The GraphQL issues/PR legs returned 403 ("GitHub GraphQL is not available from Claude Code sessions"): 24 legs **NOT SEARCHED**.
Zenodo: 8 legs **NOT SEARCHED** (zenodo.org blocked by the proxy). REST replacements (`gh api search/code`, `search/issues`):
- code `"2507.17812"` → 10. Relevant: WSGMReallyAi/lean-small-problems (notes/rotating-heat.md, RotatingHeat.lean, many-charge-heat.md),
  FangruLinghu/PaperCode (metadata JSON), RSS dumps.
- code `"entropy bounded by the specific heat"`, `"Kerr-de Sitter" specific heat entropy`, `"Penrose-like" specific heat`,
  `Kerr de Sitter "heat capacity" bound`, `KerrDeSitter heat`, `"Kerr-de Sitter" "17/4"` (0), `"Kerr–de Sitter" entropy specific heat`,
  `Kerr de Sitter "fixed J" entropy bound`, `Kerr_de_Sitter heat_capacity` (0): only arXiv digests, unrelated physics repos and
  xuda1979/papers (Kerr stability roadmap: opened, not relevant).
- issues/PRs (`is:issue`, `is:pr`) for `"2507.17812"` (0/0), `"specific heat" entropy bound black hole`, `"Kerr-de Sitter" entropy`,
  `"Penrose-like" inequality`: only arXiv-digest bots, unrelated PRs, and bendeguz06/mitty PR #9 (this project's own earlier novelty
  record, which I deliberately did not open).
- `gh api repos/WSGMReallyAi/lean-small-problems/...` → 403 (repo not enabled for the session). The files were read instead via
  raw.githubusercontent.com (HEAD, which code search shows at commit 7e538a9).

## SOURCES CHECKED
- arxiv.org/abs/2507.17812: v1 only. TeX source read (Sec. 3.4 Kerr-(A)dS, App. C). arxiv.org/html/2507.17812v1 used for equation numbers.
- export.arxiv.org API record of 2507.17812: v1 only.
- arxiv.org/src/2610.35264 (v1 only): read abstract, intro, conclusion. Static only. Rotating case declared open.
- arxiv.org/src/2505.02674v1 and html v1: eqs. (2.19), (2.21), (3.5)–(3.7) confirmed as described above.
- arxiv.org/src/1002.1717: Sec. 3 C_J sign regions. Explicit C_J in App. B (not A).
- arxiv.org/src/1301.5926v2: eqs. (5.15)–(5.16) are M = m/Ξ² and J = am/Ξ² (KN-dS section). Confirmed.
- raw.githubusercontent.com/WSGMReallyAi/lean-small-problems: rotating-heat.md, RotatingHeat.lean (theorem list), many-charge-heat.md,
  handoff.md, README.md. Flat-space only.
- Semantic Scholar records and citation lists as above.
- arXiv abstracts: 2512.07825, 2512.06918, 2605.02523, 2602.16767, 2606.30798. None relevant.
- NOT ACCESSED (proxy-blocked): doi.org, journals.aps.org (so the PRD journal version of 2507.17812 was **not inspected**; whether it adds Kerr–dS
  content beyond v1 is unknown; the S2 record gives the same abstract as v1 and no tldr), api.crossref.org, inspirehep.net, scholar.google.com,
  ui.adsabs.harvard.edu, api.zbmath.org, zenodo.org, www.mdpi.com, www.ncbi.nlm.nih.gov. GitHub GraphQL (issues/PR legs of the script) was unavailable.
  Semantic Scholar keyword search was mostly rate-limited.

## NOTES
1. Easy-corollary check. The theorem does not follow from any published statement found. Lu–Lü's Kerr–dS result is numerical and weaker.
   The two one-parameter slices (g = 0 and T = 0) are indeed one-variable consequences of published or repo formulas, and the draft correctly does not
   claim them. Anyone holding Anninos–Anous's explicit C_J could check the full inequality numerically. That is evidence that the
   statement is checkable, not that it was published.
2. Independent numerical sanity check (mine, floating point, not a proof): with J = ma/Ξ², S, T as in the draft and U by the Jacobian at
   fixed J, 2×10⁵ random points on 0 ≤ h ≤ 1/3, 0 ≤ z ≤ (1−3h)/(1+h) gave max LHS = 0.9999983 (near h → 0, z → 1, i.e. extremal flat
   Kerr). The cold-branch B = (1−6h−3h²)/((1+h)√(1+3h)) matched at h = 0.01…0.3 to 1e-15.
3. Accuracy of the draft's "Relation to earlier work" and citations:
   - Substance: accurate. The B ≤ 1 Kerr–dS case is credited to Lu–Lü as numerical (correct). The static R ≥ 0 proposal is credited to LLY eq. (1.7)
     (correct; asy-golden-4D is the seventh numbered equation of Sec. 1 under JHEP section numbering, i.e. (1.7)). The g = 0 slice is credited to LL and the LSP repo, and the T = 0 slice to MT (correct).
     The fixed-J heat capacity is credited to AA (correct). The J = ma/Ξ² remark is correct: I checked that LL's printed AdS Y₁ (their eq. (59))
     is reproduced exactly with J = ma/Ξ² and not with J = Ma/Ξ² = ma/Ξ⁴.
   - Equation/section numbers (against arXiv v1, which the draft cites explicitly). **"[LL, eqs. (55), (58)]"** is wrong for (55): in v1,
     (55) is the Kerr–Sen Y₄. The Kerr–AdS Δ, Ξ are (57), AdS T, S are (58), and the Kerr–dS T, S are directly (60). **"its eq. (57) is consistent
     with J = ma/Ξ²"**: (57) holds only the metric functions. The equation that encodes J is Y₁, eq. (59). **"[LL, eqs. (3)–(4), (19)]"**: in v1, (4) is the
     *static* α and the rotating α is (5); the upper bound Y₂ ≤ 0 is (20), while (19) is the lower bound. It should read (3), (5), (20). The same
     numbering appears in the problem statement. **"[AA, Sec. 3, App. A]"** should be App. B. The journal version might renumber, but I could not check it.
     The bibitem for MT has no title or journal (JHEP 02 (2026) 052). The LL bibitem "Phys. Rev. D 112, 084030 (2025)" is consistent with the DOI venue, but the
     volume and article number were not verified (APS blocked).
   - Completeness: I found no missing prior work that states any part of the coupled inequality. Optional context the draft could cite: Lu–Lü
     Sec. 3.1 (flat Kerr: Z(x) monotone, extremal Kerr saturates). The LSP repo's fixed-z region theorems (`newman_region`, `kerr_sharp`) are the
     closest formal precedent for the τ-dependence and could be named precisely. LLY's conclusion explicitly lists the rotating case as open, which supports the novelty claim.
4. Process gap: `github_search.py` accepts only one `--arxiv` (the last wins). Consider making it repeatable.
5. The earlier repo-level findings in the Lean repo are unrefereed and flat-space only. They do not affect the verdict.
