# Literature check: milne-steering-ellipsoid-fef-bound

Date of check: 2026-12-10 (lit-checker, HEAVY novelty pass, ORCHESTRATOR sections 3 and 7).
This pass replaces the standard-tier triage verdict (OPEN-CANDIDATE, med). The triage report is kept
unchanged as an appendix at the end.

```
VERDICT: SOLVED (claimed, not peer reviewed). Confidence that the statement is true, with a correct
         and very short proof in public: high. Confidence that it should not be treated as OPEN: high.
         Resolver: an AI-agent pipeline ("trureturing", the-omega-institute on GitHub; Claude Opus 5.5
         subagents plus a bot orchestrator, per issue #14206). Lean 4 proof merged 2026-10-08. It is not
         on arXiv, not in any journal, and there are no human reviewers.
         I checked the proof by hand (about 10 lines; below) and numerically.
         TRIAGE DRIFT FLAG REFUTED: "tightly" is correct for every c in [0, 1]. General (non-canonical)
         states attain f = 1 - c/2 exactly. The canonical Theorem 3 bound (1+sqrt(1-c))^2/4 is NOT a
         bound for general states.
```

## CITATION(S)

- Source: A. Milne, D. Jennings, S. Jevtic, T. Rudolph, PRA 90, 024302 (2014), arXiv:1404.3951, Conjecture 2:
  "Let rho be a general two-qubit state with E centred at c. The fully entangled fraction is tightly bounded as
  f(rho) <= 1 - c/2." It is restated verbatim as Conjecture 6.5 of A. Milne, PhD thesis "Quantum steering
  ellipsoids", Imperial 2016/17, doi:10.25560/44111. I read the thesis full text: no proof.
- 2406.03945 (Ducuara-Susa-Skrzypczyk) explicitly omits this conjecture ("does not display a similar impossibility region").
  Before October 2026 no paper had worked on it.
- Resolution (unrefereed, AI, Lean): the-omega-institute/trureturing.
  - Preregistration: issue #14206 (opened 2026-10-07, closed 2026-10-08).
  - Proof: PR #14462 "math(fef): the fully entangled fraction of every two-qubit state is at most 1 - |c|/2,
    attained for every |c|", merged into `dev` 2026-10-08 (commit b330a6c9).
  - File: `D5/S3/Quantum/Entanglement/SteeringEllipsoidFullyEntangledFraction.lean` (966 lines), at
    https://raw.githubusercontent.com/the-omega-institute/trureturing/dev/D5/S3/Quantum/Entanglement/SteeringEllipsoidFullyEntangledFraction.lean
  - The file contains no sorry, axiom, admit or native_decide.

### Lean statement (verbatim), checked against the source

```
def centre (ρ) := if vlen (blochB ρ) = 1 then blochA ρ else fun i => (blochA ρ i - ∑ j, corr ρ i j * blochB ρ j) / (1 - vlen (blochB ρ) ^ 2)
def IsMaxEntangled (e) := ∑ k, ‖e k‖^2 = 1 ∧ partialTraceRight (e e†) = (1/2) • 1 ∧ partialTraceLeft (e e†) = (1/2) • 1
def fef (ρ) : ℝ := sSup {f | ∃ e, IsMaxEntangled e ∧ f = (star e ⬝ᵥ (ρ *ᵥ e)).re}
def claim : Prop :=
  (∀ ρ, ρ.PosSemidef → trace ρ = 1 → fef ρ ≤ 1 - vlen (centre ρ) / 2) ∧
  ∀ t, 0 ≤ t → t ≤ 1 → ∃ ρ, ρ.PosSemidef ∧ trace ρ = 1 ∧ vlen (centre ρ) = t ∧ fef ρ = 1 - t / 2
```

This matches the source: FEF is the max overlap with maximally entangled states, and the centre is Alice's ellipsoid
centre. The |b| = 1 case is covered by the convention c := a. For tightness, the Lean statement claims exact
attainment for every t in [0, 1], which is stronger than "tightly".

## The proof (checked by me, 2026-12-10)

1. **Canonical operator bound.** Let sigma >= 0 have Bob marginal 1/2 and Alice Bloch vector c. Let (t, phi) be its top eigenpair.
   Then sigma >= t|phi><phi|.
   - The two marginals of |phi><phi| have equal Bloch length r.
   - Bob's side: 1/2 >= t(1+r)/2.
   - Alice's side: (1-t) 1 + (c - t r m).sigma >= 0, so c <= 1 - t + t r.
   - Combining, c <= 2 - 2t, i.e. sigma <= (1 - c/2) 1.
2. **Undo the filter.** Write rho = (1 x sqrt(2 rho_B)) sigma (1 x sqrt(2 rho_B)), where sigma is the canonical state; it has the
   same c and trace 1 when |b| < 1. Then rho <= (2 - c)(1 x rho_B).
3. **Overlap.** For any maximally entangled e, <e|1 x rho_B|e> = tr(rho_B * 1/2) = 1/2. So f(rho) <= 1 - c/2.
4. **|b| = 1.** Here rho = rho_A x |b><b| <= 1 x rho_B, so f <= 1/2 <= 1 - |a|/2.
5. **Tightness.** rho_t = (|chi><chi| + t(1-t)|01><01|)/(2-t) with chi = |00> + (1-t)|11> has |c| = t, and
   <Phi+|rho_t|Phi+> = 1 - t/2. I verified this numerically at t = 0, 0.1, 0.3, 0.5, 0.7, 0.9, 0.99 (exact to 1e-12).
   At c = 1 the product state |00><00| attains f = 1/2.

Side remark: step 1 is a canonical-state statement much stronger than Theorem 3 in one direction and weaker in another.
Theorem 3 bounds f(sigma) by (1+sqrt(1-c))^2/4 for canonical sigma. Step 1 bounds the whole spectrum of sigma by 1 - c/2,
and the filter (step 2) transfers this to arbitrary rho. The general-state supremum is the larger value 1 - c/2,
attained by non-canonical states.

## WHAT REMAINS OPEN

Nothing in the statement as posed. What remains:
- (a) Peer review and publication. The resolution is bot-authored and bot-reviewed.
- (b) An independent Lean build or kernel replay outside the omega repository. Not done here.
- (c) Possible follow-ups, not posed in the source, each needing its own lit-check:
  - the exact joint region of (c, f);
  - whether the operator inequality rho <= (2 - c)(1 x rho_B) is new as a "steering-refined reduction criterion";
  - the qudit analogue.

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- Full statement proved with attainment (above).
- Before October 2026 the only analytic result was the canonical Theorem 3 of 1404.3951: f <= (1+sqrt(1-c))^2/4 for
  canonical states, tight at maximally obese states. Numerics: 10^5 random states (2014, thesis 2016).
- Known general results that do not imply it: Li-Fei-Wang (0810.0869) give an exact two-qubit FEF via T, with no centre
  dependence. Verstraete-Verschelde (quant-ph/0203073, quant-ph/0303007) give FEF vs concurrence and negativity, and
  optimal filtering. The standard bound rho <= 2 (1 x rho_B) gives only f <= 1.

## QUERIES RUN (all 2026-12-10)

The literature queries are shared with the companion CHSH pass. The full list with engines is in
`problems/milne-steering-ellipsoid-chsh-bound/lit_check.md`, items 1-22:
- arXiv sources of 1404.3951 and 2406.03945;
- INSPIRE citation trees of 1404.3951, 1403.0418, 1303.4724 and 2406.03945;
- OpenAlex and Semantic Scholar citations;
- IOP full text of Xing-Yang 2026;
- arXiv API date-sorted searches;
- the Milne thesis PDF from SPIRAL;
- 10 WebSearch queries;
- WebFetch of the omega issues and PRs;
- GitHub REST (raw files, commit history, issue search).

Queries specific to FEF:
1. WebSearch (standard): "steering ellipsoid" "fully entangled fraction" bound centre general two-qubit state conjecture
   (surfaced the thesis section "Evidence for CHSH nonlocality and fully entangled fraction conjectures").
2. WebSearch (standard): "quantum obesity" OR "steering ellipsoid" teleportation fidelity bound "ellipsoid centre".
3. WebSearch (standard): Verstraete Verschelde optimal teleportation mixed state two qubits FEF filtering bound.
4. WebSearch (standard): "fully entangled fraction" upper bound "Bloch vector" marginal operator inequality.
5. arXiv API: abs:"fully entangled fraction" AND abs:filter (no relevant hits).
6. WebFetch github.com/the-omega-institute/trureturing/issues/14206 (preregistration, settlement, PR #14462 merged
   2026-10-08, internal lit-check of 39 citing works, no human comments).
7. GitHub REST commit history for the FEF module on `dev`: commits 2026-10-14 to 2026-10-21 are refactors only
   (helper re-exports); the claim is unchanged.
8. Local numerics:
   - FEF closed form vs brute force over maximally entangled vectors: consistent.
   - 60,000 random states: max f-(1-c/2) = -1.8e-4.
   - Operator bound on the filtered canonical states: max lambda_max(sigma)-(1-c/2) = 7e-13.
   - Tightness family exact to 1e-12.

## SOURCES CHECKED

- arXiv:1404.3951 (tex + fidelity_graph.png): Conjecture 2 verbatim. The figure shows random general states filling up to
  the line 1 - c/2 over the whole range (reaching 0.5 at c = 1), far above the canonical curve (1+sqrt(1-c))^2/4,
  which falls to 0.25 at c = 1.
- Milne thesis Sec. 6.3, Conjecture 6.5: identical, open in Dec 2016.
- arXiv:2406.03945: explicitly omits the FEF conjecture.
- Xing-Yang Phys. Scr. 2026 (full text): mentions the bound only as numerical.
- Forward citation lists (INSPIRE 35, OpenAlex 39, Semantic Scholar 27 for 1404.3951): no paper proves or refutes it.
- github.com/the-omega-institute/trureturing issue #14206, PR #14462, Lean file (definitions, claim, docstring proof,
  lemma list canonical_bound, canonical_filter, filtered_bound, degenerate_bound, operator_bound, maxent_le, tight*): resolution.

## NOTES

- **Triage drift flag is wrong.** "Tightly" in the source is correct at every c. Triage assumed the general-state sup
  equals the canonical sup. Non-canonical states beat the canonical bound: e.g. c = 0.9 gives f = 0.55 versus canonical
  0.433. The source's Fig. 2 already shows this. statement.md has been corrected.
- triage statement.md gave a garbled FEF formula. The correct form is f = (1/4)(1 + s1 + s2 + s3) if det T < 0, and
  (1/4)(1 + s1 + s2 - s3) otherwise, where s_i are the singular values of T of rho itself. Corrected.
- **Mitty consequence.** Not an open problem. At most: kernel replay or independent re-formalisation of a known
  (unrefereed) result, credited to the omega repository.

---

## APPENDIX: triage report (standard tier, 2026-12-10), kept verbatim

### (triage) Literature check: milne-steering-ellipsoid-fef-bound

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
