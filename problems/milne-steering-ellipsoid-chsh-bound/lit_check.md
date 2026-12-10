# Literature check: milne-steering-ellipsoid-chsh-bound

Date of check: 2026-12-10 (lit-checker, HEAVY novelty pass, ORCHESTRATOR sections 3 and 7).
This pass replaces the standard-tier triage verdict (OPEN-CANDIDATE, med). The triage report is kept
unchanged as an appendix at the end.

```
VERDICT: SOLVED (claimed, not peer reviewed). Confidence that the statement is true and has a correct
         short proof in public: high. Confidence that it should not be treated as OPEN: high.
         Resolver: an AI-agent pipeline ("trureturing", the-omega-institute on GitHub; Claude-family
         subagents plus a bot orchestrator). Machine-checked Lean 4 proof, merged 2026-10-14.
         It is not on arXiv and not in any journal. There are no human reviewers. INSPIRE,
         OpenAlex, Semantic Scholar and arXiv do not index it, which is why triage missed it.
         I did not build the Lean file (it needs the full repository; see NOTES). I checked every
         step of the mathematical argument by hand and numerically (below). The argument is
         elementary and correct.
```

## CITATION(S)

- Source: A. Milne, D. Jennings, S. Jevtic, T. Rudolph, PRA 90, 024302 (2014), arXiv:1404.3951, Conjecture 1.
  It is restated verbatim as Conjecture 6.4 of A. Milne, PhD thesis "Quantum steering ellipsoids",
  Imperial College London (deposited Aug/Dec 2016, awarded Jan 2017), doi:10.25560/44111. I read the thesis
  full text: Sec. 6.3 has no proof and the same 10^5-state figure.
- Restatement: A. F. Ducuara, C. E. Susa, P. Skrzypczyk, PRA 110, 022435 (2024), arXiv:2406.03945, "QSE conjecture"
  (CHSH part), "currently lacking an analytical proof".
- Resolution (unrefereed, AI, Lean): the-omega-institute/trureturing.
  - Preregistration: issue #16558 (opened and closed 2026-10-14).
  - Proof: PR #16702 "freeze(math): CHSH nonlocality is tightly bounded by the steering-ellipsoid centre",
    merged into branch `dev` 2026-10-14 (commit 6d5b8c3, 49 CI checks reported passed).
  - File: `D5/S3/Quantum/Entanglement/SteeringEllipsoidCHSH.lean` (744 lines), at
    https://raw.githubusercontent.com/the-omega-institute/trureturing/dev/D5/S3/Quantum/Entanglement/SteeringEllipsoidCHSH.lean
  - It imports the companion FEF module, which resolves Conjecture 2 (issue #14206, PR #14462).
  - The file contains no `sorry`, `axiom`, `admit`, `native_decide` or `opaque`. The PR reports the axioms used as
    propext, Classical.choice and Quot.sound.
- A second public repository, lean4human/L4H-20261208-224949-C725-MilneEtAlSharpChshSteeringEllipsoidCentreBound
  (2026-12-08), registers the same statement as an undecided Lean target. It is a target only, with no
  solution, so it is not a competing claim.

### Lean statement (verbatim from the file), checked against the source

```
def bell (a a' b b' : Fin 3 → ℝ) : TwoQubit := spin a ⊗ₖ spin (b + b') + spin a' ⊗ₖ spin (b - b')
def chshValues (ρ) := {r | ∃ a a' b b', vlen a = 1 ∧ vlen a' = 1 ∧ vlen b = 1 ∧ vlen b' = 1 ∧ r = ‖trace (ρ * bell a a' b b')‖}
noncomputable def chsh (ρ) : ℝ := sSup (chshValues ρ)
def bound (t : ℝ) : ℝ := max (2 * Real.sqrt (2 * (1 - t))) 2
def claim : Prop :=
  (∀ ρ : TwoQubit, ρ.PosSemidef → trace ρ = 1 → chsh ρ ≤ bound (vlen (centre ρ))) ∧
  (∀ t, 0 ≤ t → t ≤ 1 → ∀ ε > 0, ∃ ρ, ρ.PosSemidef ∧ trace ρ = 1 ∧ vlen (centre ρ) = t ∧ bound t - ε < chsh ρ)
-- centre (from the FEF module): if |b| = 1 then a else (a - T b)/(1 - |b|^2), T_ij = Re tr(ρ σ_i⊗σ_j)
```

This matches the source's beta(rho) definition: the max over unit directions of |tr(rho B)|, B as in Sec. II of
1404.3951. It also matches Alice's ellipsoid with centre (a - T b)/(1 - b^2). The b = 1 convention (c := a) is
an extension. The source leaves c undefined there. The bound holds trivially in that case (beta = 2|a| <= 2).

## The proof (re-derived and checked by me, 2026-12-10)

Notation: rho = (1/4)(1 + a.sigma x 1 + 1 x b.sigma + sum T_ij sigma_i x sigma_j), singular values s1 >= s2 >= s3 of T,
and delta(X) := tr X^2 - tr X_A^2 with X_A = tr_B X.

1. **Flip positivity (L1).** For a unit n, let rho' = (sigma_y x (n.sigma)sigma_y) rho^T (.)^dagger. This is PSD and has Bloch data
   (-a, (I-2nn^T) b, -T(I-2nn^T)). So 0 <= 4 tr(rho rho') = 1 - a^2 + b^2 - 2(b.n)^2 - ||T||_F^2 + 2|Tn|^2.
   Take n to be the right singular vector for s3. This gives s1^2+s2^2-s3^2 <= 1+b^2-a^2, i.e.
   s1^2+s2^2 <= 1 + 2 delta(rho), since 1 + 2 delta = (1 + b^2 + ||T||^2 - a^2)/2.
2. **Filter covariance.** delta(X) = -sum_ij polardet(X_ij, X_ji) over the Alice blocks X_ij (2x2 Bob operators),
   and det(F A F^dagger) = |det F|^2 det A. So delta((1 x F) X (1 x F)^dagger) = |det F|^2 delta(X). With F = sqrt(2 rho_B)
   and canonical sigma = (1 x F^-1) rho (1 x F^-1), this gives delta(rho) = (1 - b^2) delta(sigma).
3. **Canonical operator bound.** If sigma >= 0, its Bob marginal is 1/2 and its Alice Bloch vector is c, then
   lambda_max(sigma) <= 1 - c/2. Proof: with top eigenpair (t, phi), sigma >= t|phi><phi|. Both marginals of phi
   have the same Bloch length r. Bob's side gives t(1+r) <= 1. Alice's side gives |c - t r m| <= 1 - t, so
   c <= 1 - t + t r <= 2 - 2t.
4. **Canonical delta bound (L3).** Step 3 and Schur-convexity give tr sigma^2 <= (1-c/2)^2 + (c/2)^2. Hence
   delta(sigma) <= 1 - c + c^2/2 - (1+c^2)/2 = 1/2 - c, i.e. ||T~||_F^2 <= (1-c)(3-c), with equality at the
   maximally obese state.
5. **Assembly.** beta^2/4 = s1^2+s2^2 <= 1 + 2(1-b^2)(1/2 - c) <= max(2(1-c), 1).
   For |b| = 1 the state is rho_A x |b><b| and beta = 2|a| <= 2.
6. **Tightness.** The Lean family is rho_{t,s} = (1/2)|v><v| + (t(1-s)/2)|01><01| with
   v = (sqrt(1+s), 0, 0, sqrt((1-t)(1-s))).
   - s = 0 is the maximally obese state, with beta = 2 sqrt(2(1-t)). This attains the bound for t <= 1/2.
   - As s -> 1, beta -> 2 with the centre held at t. This gives the supremum for t > 1/2.
   - For 1/2 < c < 1 the value 2 is never attained, because step 5 is strict when b < 1 and c > 1/2.

Numerical checks (mine, numpy, random rank 1-4 states, |b| < 1):
- L1 (s1^2+s2^2 - 1 - 2 delta), the bound delta <= (1-b^2)(1/2-c), L3, the covariance identity, the operator
  bound of step 3, and the conjecture itself: maxima over the sample are listed in the QUERIES RUN item "Local
  numerics". None is positive beyond round-off.
- Tightness family: exact agreement at t in {0, 0.25, 0.5} (s=0), and beta -> 2 at t in {0.6, 0.8, 0.95} as s -> 1.

## WHAT REMAINS OPEN

Nothing in the statement as posed. What remains:
- (a) Independent human or peer review and publication. The resolution is a bot-authored, bot-reviewed GitHub
  merge. The reviewers were three codex-cli seats, and the PR notes they share one model family.
- (b) Replaying the Lean build outside the omega repository. Not done here.
- (c) Possible follow-ups not posed in the source: the exact two-variable region {(c, beta)}, and a characterisation of
  equality cases (for c <= 1/2, is the maximally obese state, up to local unitaries and Bob filters keeping beta, the
  only maximiser?).

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- Full statement proved (above).
- Before October 2026 only Theorem 1 of 1404.3951 was known (the canonical case, via the Milne et al. NJP 2014
  physicality conditions). The general case had only numerics: 10^5 states (2014, thesis 2016) and 10^8 states (2406.03945).
- The intermediate inequality beta^2/4 <= 1 + (1 - b^2)(1 - 2c) is strictly stronger than the conjecture. It is
  in the omega PR description, and I re-derived it.
- The F3 analogue from 2406.03945 is also closed in the same repository (issues #26164 and #26256, closed 2026-11-03,
  "F3 <= max{sqrt(3(1-c)), 1}, sharp threshold 2/3"). I did not verify that one.

## QUERIES RUN (all 2026-12-10)

1. arXiv e-print source of 1404.3951 (curl /e-print), read paper4.tex in full and viewed both figure PNGs (chsh_graph, fidelity_graph).
2. arXiv e-print source of 2406.03945, read QC_LI.tex Secs. II-III (QSE definitions, conjecture, B normalisation).
3. INSPIRE API: arxiv lookups 1404.3951 (recid 3013697, 35 cites), 1403.0418 (recid 3016747, 95), 1303.4724
   (PRL 113 020402, recid 2792412, 189), 2406.03945 (recid 2795448, 4). Also t "quantum steering ellipsoids" (found
   Milne thesis recid 3192459, doi 10.25560/44111, 0 cites).
4. INSPIRE refersto:recid for 3013697, 3016747, 2792412, 2795448 (all titles). Abstracts read for every citer of
   3013697 and 2795448 with a relevant keyword or no arXiv id. Keyword filter (Bell|CHSH|nonlocal|teleport|
   entangled fraction|filter|SLOCC|centre|center|obes|bound|conjectur|hidden|fidelity) applied to 3016747 and 2792412.
   Abstracts read: "Visually capture quantum nonlocalities through QSE" (LPL 2023), 2605.21245, 2605.29019, 2611.14173.
5. OpenAlex: works doi:10.1103/PhysRevA.90.024302 (39 cites), NJP 16 083017 (114), PRL 113 020402 (229),
   PRA 110 022435 (4). Full cites lists for the first and last. New relative to INSPIRE: LPL 2024 "sudden
   transition of decoherence", Nowakowski JPA 49 385301 (2016), a Chinese review (2025). None relevant.
6. Semantic Scholar API, citations of arXiv:1404.3951 and arXiv:2406.03945: HTTP 200 this time. Lists consistent with INSPIRE.
7. IOP full-text HTML of Xing & Yang, Phys. Scr. 101 135103 (2026), doi 10.1088/1402-4896/ae5354: grep for
   conjecture/Milne/centre. It only says Milne et al. "provide the upper bound ... for general states by using a
   large number of random states". Its bounds are volume-based. No proof or disproof.
8. arXiv API (export.arxiv.org, sorted by date): abs:"steering ellipsoid"; abs:"steering ellipsoids"; abs:"maximally
   obese"; abs:"fully entangled fraction" AND abs:filter. Nothing after 2406.03945 addresses centre bounds.
   2605.18243 and 2608.29068 checked by title and abstract (not relevant).
9. Thesis: SPIRAL bitstream 80dcfa88-... through /server/api/core/bitstreams/.../content (PDF, 114 pp.). Read Sec. 6.3:
   Conjectures 6.4 and 6.5 verbatim as in the paper, no proof. core.ac.uk/download/77021634.pdf returned HTTP 403.
10. WebSearch (standard): Milne thesis "Quantum steering ellipsoids" Imperial College 2016 spiral.
11. WebSearch (extended): "steering ellipsoid" centre CHSH bound "2\sqrt{2(1-c)}" OR "1-c/2" general two-qubit
    states proof. This surfaced the omega-institute issue #16558, PR #16702 and the lean4human repository.
12. WebSearch (standard): "steering ellipsoid" "fully entangled fraction" bound centre general two-qubit state conjecture.
13. WebSearch (standard): "steering ellipsoid" Bell nonlocality centre bound general state 2025 OR 2026 arXiv.
14. WebSearch (standard): Milne Jennings Jevtic Rudolph conjecture proved CHSH "steering ellipsoid" AI Lean.
15. WebSearch (standard): "quantum obesity" OR "steering ellipsoid" teleportation fidelity bound "ellipsoid centre" OR "ellipsoid center".
16. WebSearch (standard): two-qubit CHSH maximal violation upper bound local Bloch vectors marginals purity inequality (Horodecki).
17. WebSearch (standard): Verstraete Verschelde "optimal teleportation with a mixed state of two qubits" FEF local filtering.
18. WebSearch (standard): "fully entangled fraction" upper bound Bloch vector marginal operator inequality.
19. WebSearch (standard): site:physics.stackexchange.com OR site:mathoverflow.net "steering ellipsoid" (no hits).
20. WebFetch: github.com/the-omega-institute/trureturing issues #16558 and #14206, PR #16702, and the lean4human repo page.
21. GitHub REST: repo metadata (default branch dev, created 2026-07-10). Commit history of the FEF module. raw
    file fetch of both Lean modules from dev (main has no such path: 404). Issue search repo:...
    "steering ellipsoid" / Milne / F3 (10 + 25 + 1 hits, listed in SOURCES).
22. Local numerics (2026-12-10, scratch scripts, not committed). 60,000 random states (ranks 1-4, 40% with
    strongly skewed spectra), |b| < 1. Maxima over the sample:
    - L1, s1^2+s2^2-(1+2 delta): 1.1e-15
    - delta-(1-b^2)(1/2-c): 1.1e-15
    - L3, ||T~||^2-(1-c)(3-c): 5e-12
    - lambda_max(sigma)-(1-c/2): 7e-13
    - beta - bound: -5.2e-4
    - f-(1-c/2): -1.8e-4
    The canonical-state construction is consistent: | |a(sigma)| - c | < 4e-13 and |tr sigma - 1| < 6e-13.
    The tightness families were checked separately (see the proof section).
    Two earlier, slower jobs (penalty optimisation; a 200k-sample loop) timed out before printing and are superseded.

Not accessible or not done: Google Scholar (no API; covered through Semantic Scholar and OpenAlex). zbMATH (physics
paper, not indexed). Building the omega Lean project (heavy dependency closure on its private library layout, so
I did not attempt it). core.ac.uk thesis copy (403; the SPIRAL copy was used instead).

## SOURCES CHECKED

- arXiv:1404.3951 (tex source + figures): Conjecture 1 verbatim, beta = 2 sqrt(s1^2+s2^2) of the given state. "Tightly" is backed only by Fig. 2.
- Milne thesis (SPIRAL PDF), Sec. 6.3: Conjecture 6.4 identical, open in Dec 2016, no extra evidence.
- arXiv:2406.03945 (tex source): QSE conjecture with B = beta/2 and Bob's ellipsoid centre c_B = (b - T^T a)/(1-a^2).
  This is equivalent to Conjecture 1 by party swap (see NOTES). The paper omits the FEF conjecture explicitly. Still open there (June 2024).
- Xing & Yang, Phys. Scr. 101 135103 (2026) (IOP HTML full text): volume-based bounds. Cites the centre bounds as numerical only.
- INSPIRE/OpenAlex/Semantic Scholar forward citations of 1404.3951, 1403.0418, 1303.4724 and 2406.03945: no
  publication proves or refutes Conjecture 1.
- github.com/the-omega-institute/trureturing PR #16702, issue #16558, Lean file SteeringEllipsoidCHSH.lean (read
  the definitions, the claim and the lemma statements: delta, flip_purity_identity, planeSum_le_purity,
  canonical_delta_le, delta_le_centre, universal_bound, tightState). This is the resolution.
- github.com/the-omega-institute/trureturing issues #26164/#26256 (F3 sibling, closed 2026-11-03): titles only.
- github.com/lean4human/L4H-20261208-...MilneEtAlSharpChshSteeringEllipsoidCentreBound: target registration only, no solution.
- Verstraete-Verschelde quant-ph/0303007 and quant-ph/0203073; Li-Fei-Wang 0810.0869; Horodecki 1995 formula: these
  give FEF/CHSH optimisation under SLOCC or bounds via T. None gives the centre bound as a corollary.

## NOTES

- **Equivalence with 2406.03945.** Their c_B is the centre of Bob's ellipsoid (Alice measures), i.e. Milne's ellipsoid with
  the parties swapped. beta (singular values of T vs T^T) is invariant under SWAP. So "for all rho, B(rho) <=
  max{sqrt(2(1-c_B)), 1}" is equivalent to Conjecture 1 for Alice's ellipsoid. B = beta/2 is the same quantity
  normalised. Their Fig. 1 caption says the c_A plots look the same. No drift.
- **"Tightly".** It holds as a supremum, not as an attained maximum, for 1/2 < c < 1, and as an attained maximum for
  c <= 1/2 and at c = 1 (product states). Any formal target should state tightness with an epsilon.
- **b = 1.** The source's centre formula divides by 1 - b^2. Use either the hypothesis |b| < 1 or the convention
  c := a when |b| = 1. Both give true statements.
- **Mitty consequence.** Do not run solvers on this as an open problem. If the lab wants value from it, the only
  honest options are:
  (i) a kernel replay of the omega Lean proof, or an independent Mitty formalisation, credited as a re-proof of a known
      (unrefereed) result;
  (ii) the follow-ups in WHAT REMAINS OPEN (c), each of which needs its own lit-check.
  Triage's OPEN-CANDIDATE was wrong because the resolution lives only on GitHub.

---

## APPENDIX: triage report (standard tier, 2026-12-10), kept verbatim

### (triage) Literature check: milne-steering-ellipsoid-chsh-bound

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
