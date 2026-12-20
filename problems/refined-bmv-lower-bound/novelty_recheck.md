# Novelty re-check (heavy): refined-bmv-lower-bound

Date: 2026-12-11 (lit-checker, novelty re-check mode). Inputs read: statement.md, lit_check.md (2026-12-05),
probe.md, github_search.md (2026-12-11 sweep).

```
VERDICT: PARTIALLY SOLVED. The general lower bound (L_{n,m}) is still OPEN (confidence med-high), but EVERY
         "smallest open target" in probe.md / statement.md is now SETTLED by merged, kernel-checked Lean proofs
         of the exact statement:
           (3,3) for d >= 4 (in fact all d), (4,3)/(3,4) for d >= 4, (4,4) for d = 3 (in fact all d),
           (5,3)/(3,5) for d = 3, and (n,3)/(3,n) for d = 3 and EVERY n.
         Probe strategy 1 (Schur-kernel certificate for E_{3,3}) is KNOWN: it is exactly the published Lean
         proof (Cauchy kernel + rank-one term + Schur product theorem).
         The lab's residual R1, R3 and the (4,4) part of R2 must be dropped. What survives is listed below.
```

## CITATION(S)

Primary (kernel-checked, exact statement, standard axioms only):
- the-omega-institute/trureturing (Lean 4.35 / Mathlib library; author GitHub AlyciaBHZ = Wenlin Zhang per the
  lean4human credit line), module `D5/S3/Quantum/Analysis/RefinedBMV*`. Key merged PRs: #32612 (2026-11-21,
  `RefinedBMV.L33_all`, (3,3) in every finite dimension), #32629 ((4,3) all d), #32753 ((5,3) all d), #32905
  ((p,3) all d, p = 8,9,10), #32830 ((p,3) for every p and every d when H has <= 3 distinct eigenvalues; gives
  d = 3, all p), #33891 (2026-11-24, (4,4) all d), #33910 ((5,4)), #33930 ((6,4),(7,4)), #33955 ((8,4)),
  #34023 ((9,4)), #34036 ((10,4)), #34433 ((13,4)), #34472 ((17,4)).
- Independent third-party re-verification with signed proof receipts (lean4human topic repos; each receipt =
  Lean kernel + nanoda, comparator against a frozen Target.lean, axioms exactly [propext, Classical.choice,
  Quot.sound]):
  - (3,3), d >= 4: lean4human/L4H-20261208-004816-C969-RefinedBMV33DimensionsAtLeastFour, PR #2 merged
    2026-12-08T01:44Z, merge commit f110ab7, trureturing rev 5946c21, theorem `RefinedBMV.L33_all`.
  - (4,3), d >= 4: lean4human/L4H-20261208-003842-C95F-HageleRefinedBMVFourThreeHigherDimension, PR #2 merged
    2026-12-08, merge 35a53b0, `RefinedBMV.L43_all`.
  - (4,4), all d: lean4human/L4H-20261208-003852-C960-RefinedBMV44AllDimensions, PR #2 merged 2026-12-08,
    merge b132964, `RefinedBMV.exponential_bound44`. Product form E_{4,4} all d:
    lean4human/L4H-20261210-093522-BC74-RefinedBMV44ProductAllDimensions, PR #2 merged 2026-12-11, merge 031f795.
  - (5,3), d = 3: lean4human/L4H-20261208-003924-C963-RefinedBMV53DimensionThree, PR #2 merged 2026-12-08,
    merge 318b12b, `RefinedBMV.DimThree.exponential_bound`.
  - (n,3), d = 3, every n >= 5: lean4human/L4H-20261208-055218-C99B-HageleRefinedBMVThreeLettersDimensionThree,
    PR #2 merged 2026-12-08T09:07Z, merge c458780, trureturing rev 6a75e45 (three-spectrum theorem; certificate
    checks by `decide +kernel`, not `native_decide`).
  - (5,4),(6,4),(7,4),(8,4),(9,4),(10,4), all d: lean4human repos ...C973-RefinedBMV54AllDimensions (2f84821),
    ...C96C-HageleRefinedBMV64AllDimensions (cc36b84), ...C972-RefinedBMV74AllDimensions (1e5c18a),
    ...C971-RefinedBMV84AllDimensions (b0524f5), ...C96F-HageleRefinedBMV94AllDimensions (afdfe52),
    ...C970-RefinedBMV104AllDimensions (c43dcef); all PR #2 merged 2026-12-08. Product E_{6,4}:
    ...2E08-HageleRefinedBMV64ProductAllDimensions (merged 2026-12-10).
Earlier priority (unrefereed, partly formal):
- anshM123/OQP-40 (A. Mishra, A. Senthilkumar). GitHub server timestamps: created 2026-10-09, last push
  2026-10-11, i.e. BEFORE Hägele's arXiv:2611.00129 (2026-10-29). Lean (Mathlib, Lean 4.33.1, axioms log
  clean): E_{3,3} for PSD A,B of every size (`OpenQuantumProblem40.trace_mul_cube_le_wordAverage`); the
  ALT/Lie-Trotter step to (L_{3,3}) is not formalized there. Prose plus computer-assisted claims: (L) for
  min(n,m) <= 3 in every dimension, all n (n >= 37 computer-assisted); (4,4),(4,6),(6,4) all d; (n,4),(4,n)
  for n = 3..16, 18, 20, 22, all d; A or B with <= 2 distinct eigenvalues; d = 2.
Superseded/duplicate claims: oolyb/oqp40-lower-bound-proofs (2026-11-27, Zenodo 10.5281/zenodo.24580292;
prose (3,3) all d and d = 3, n+m = 8); NiuVector/Refined-BMV-Conjecture (2026-11-27; Lean, self-reported
build log, L(n,3) n <= 6 and L(n,4) n in {1..6,8} all d; all n for m = 3 only conditional on a scalar sign
condition); lluiseriksson/hagele-bmv-trace-sos (2026-12-10; E_{3,4}, E_{4,4}, L_{4,4} all d; Lean is
Init-only, over integer data, does not formalize the matrix statement); legendcapital45/lean-proofs (d = 3, all
n+m <= 10 except (5,5); certificate checks by native_decide, reduction not formalized); Asakitan/refined-bmv-
three-by-three (d = 3, (n,3) for n = 5..9, prose + Python); Zenodo 24562123 (Su Chen, 2026-11-26, d = 3, all
(n,3), PDF only); Zenodo 24980844 and 24989301 (H. C. Jung, 2026-12-09, d = 3 (n,3) for n <= 39 and
multiples of 3 up to 72; P_68 < 0 shows Hägele's sextic route fails at n = 68; conditional obstruction to
triangle-local proofs of E_{3,3} for d >= 4).

## WHAT REMAINS OPEN

(L_{n,m}) in general. Concretely, after the above:
- (5,5) for d >= 4: no claim of proof found anywhere. (d = 3 and "A or B with <= 3 distinct eigenvalues, any
  d" is CLAIMED: Zenodo 24852963, Yu Yi, 2026-12-05, computer-assisted E_{5,5} certificates, unrefereed.)
  anshM123 also names (5,5) as the open case with the fewest letters.
- m >= 5 with n >= 5 generally, any d >= 3 (except the (5,5), d = 3 claim).
- (n,3)/(3,n) for d >= 4 and n >= 11: no Lean proof. trureturing reduces it to the scalar kernel condition
  `ExtremeWalk.UpperPSD p` (conditional theorem `exponential_bound_all`); the "PositiveCenter" programme toward
  all p is in progress (open PR #35011). Unformalized claims of all n: anshM123 (computer-assisted),
  NiuVector (interval arithmetic). Status: CLAIMED-UNREVIEWED.
- (n,4)/(4,n), d >= 4: n = 11, 12, 14, 15, 16, 18, 20, 22 only claimed (anshM123); n = 19, 21 and n >= 23 have
  no claim. d = 3: same list (no d = 3-specific result beyond n <= 8 from legendcapital45 and the all-d
  results).

## BEST KNOWN BOUNDS/PARTIAL RESULTS

- Hägele 2611.00129 (preprint, unrefereed): min(n,m) <= 2 any d; d <= 2; d = 3, n+m <= 7.
- Lean, receipt-verified (exact statement, Tr exp(nH+mK) <= word mean, Hermitian H,K): (3,3) all d; (4,3)
  all d; (4,4) all d; (5,4),(6,4),(7,4),(8,4),(9,4),(10,4) all d; (5,3) d = 3; (n,3) d = 3 for all n >= 5.
- Lean, merged in trureturing `dev` (HEAD 9c49638, 2026-12-11), authors report standard axioms, no
  third-party receipt and NOT rebuilt by me: (p,3) all d for p = 5..10 (`RefinedBMV.Extreme.exponential_bound_
  five` ... `_ten`); (p,3) at d = 4 for p = 5,6,7 (`RefinedBMV.DimFour.exponential_bound`); (13,4) and (17,4)
  all d (`exponential_bound134`, `exponential_bound174`); E_{p,3} in tracial C*-algebras for 3 <= p <= 10
  (`compositionTrace_ge_all`); (p,3) all p, all d, when H has <= 3 distinct eigenvalues.
- Product forms E_{n,m} (stronger) are proved in Lean alongside each case above.
- Lab's own compute (statement.md, probe.md): no counterexample; no degree-6 tracial SOHS for E_{3,3}. This is
  consistent with the published Lean proof, which needs the Schur product theorem with a Cauchy kernel, i.e.
  something outside the low-degree tracial SOHS class.
- Indefinite B: lluiseriksson gives a 2x2 integer counterexample to E_{3,3}^{Herm} (B not PSD). This does not
  affect (L) or (E), where B is PSD.

## Case table

| Case (n,m), dimension | Status | Citation |
|---|---|---|
| min(n,m) <= 2, any d | PREPRINT (unrefereed prose) | Hägele arXiv:2611.00129v1 Thm 1(a) |
| d <= 2, all (n,m) | PREPRINT (unrefereed prose) | Hägele 2611.00129 Thm 1(b); anshM123 (d = 2) |
| (3,3), d = 3 | SETTLED (Lean, receipt) | covered by L33_all; lean4human C969 PR #2, f110ab7 (and Hägele 1(c)) |
| (3,3), d >= 4 (= probe target T1/R3) | SETTLED (Lean, receipt) | trureturing PR #32612 `RefinedBMV.L33_all`; lean4human C969 PR #2 merged 2026-12-08, f110ab7. Prior: anshM123/OQP-40 Lean E_{3,3} (2026-10-09) |
| (4,3)/(3,4), d >= 4 | SETTLED (Lean, receipt) | trureturing PR #32629 `RefinedBMV.L43_all`; lean4human C95F PR #2, 35a53b0 |
| (4,4), d = 3 (= probe target T2/R2) | SETTLED (Lean, receipt) | trureturing PR #33891 `exponential_bound44`; lean4human C960 PR #2, b132964 |
| (4,4), d >= 4 | SETTLED (Lean, receipt) | same theorem (quantified over all d) |
| (5,3)/(3,5), d = 3 (= probe target T2/R1) | SETTLED (Lean, receipt) | lean4human C963 PR #2, 318b12b (`DimThree.exponential_bound`, p = 5) |
| (n,3)/(3,n), d = 3, every n >= 5 (R1 in full) | SETTLED (Lean, receipt) | lean4human C99B PR #2 merged 2026-12-08, c458780; trureturing #32830 / rev 6a75e45 |
| (p,3)/(3,p), d >= 4, p = 5..10 | SETTLED in merged Lean (author-reported axioms; no third-party receipt; not rebuilt here) | trureturing #32753, #32905; `RefinedBMV.Extreme.exponential_bound_five`..`_ten` |
| (p,3)/(3,p), d >= 4, p >= 11 | CLAIMED-UNREVIEWED | anshM123/OQP-40 (computer-assisted, Oct 2026); NiuVector (interval certificate; Lean conditional on `MixedDensityNonneg`); trureturing reduction to `UpperPSD p` |
| (p,3), any d, H with <= 3 distinct eigenvalues | SETTLED in merged Lean (no receipt for d >= 4) | trureturing #32830 |
| (n,4)/(4,n), all d, n = 5,6,7,8,9,10 | SETTLED (Lean, receipt) | lean4human C973, C96C, C972, C971, C96F, C970 (all PR #2, 2026-12-08) |
| (n,4)/(4,n), all d, n = 13, 17 | SETTLED in merged Lean (no receipt) | trureturing #34433, #34472 |
| (n,4)/(4,n), all d, n = 11,12,14,15,16,18,20,22 | CLAIMED-UNREVIEWED | anshM123/OQP-40 (exact certificate rule + root counting) |
| (n,4)/(4,n), n = 19, 21, >= 23, d >= 3 | OPEN | none found |
| (5,5), d = 3 | CLAIMED-UNREVIEWED | Zenodo 10.5281/zenodo.24852963 (Yu Yi, 2026-12-05); partial: legendcapital45 research55 |
| (5,5), d >= 4 | OPEN | none found (only the <= 3-eigenvalue special case, Zenodo 24852963) |
| min(n,m) >= 5 otherwise | OPEN | none |
| (L_{n,m}) for all n,m,d | OPEN | formal-conjectures OpenQuantumProblems/40.lean `refined_bmv.parts.lower` is tagged `research open` (PR #9355 merged 2026-12-10); OQP #40 page still "open" |

## Lean statement audit (per claim)

For every lean4human target I compared Target.lean with source (1)/(L_{n,m}):
- Left side `(Matrix.trace (NormedSpace.exp ((n:ℝ) • H + (m:ℝ) • K))).re`, right side the average of
  `(trace w).re` over all C(n+m,n) ordered words in `exp H`, `exp K` (`balancedWords n m`, n letters exp H).
  Inequality direction `Tr exp <= mean`: correct (lower bound). Hermitian H,K arbitrary: same as positive
  definite A = e^H, B = e^K.
- Divisors checked: 20 = C(6,3), 35, 56, 70, 126, 210, 330, 495, 715, 1001. The (3,3) target uses cyclic
  classes of sizes 6,6,6,2; correct (AAABBB, AABABB, AABBAB, ABABAB necklaces); trureturing also proves
  `wordMean_eq_enumerated`.
- Dimension quantifiers: (3,3) and (4,3): `∀ d, 4 ≤ d → …` (L33_all/L43_all themselves hold for every d);
  (4,4),(n,4): `∀ d`; (8,4) adds `0 < d` (d = 0 is trivial, 0 <= 0); (5,3) and ThreeLetters: `Fin 3`;
  ThreeLetters quantifies `∀ n, 5 ≤ n`.
- Not trivial special cases; nonvacuous (noncommuting Hermitian pairs allowed).
- No sorry/admit/axiom/native_decide in any RefinedBMV*.lean file at trureturing dev HEAD 9c49638 (grep). In
  each receipt the solution's axioms are exactly propext, Classical.choice, Quot.sound; `lean_kernel: true`,
  `nanoda: true`. The Challenge.lean "declaration uses sorry" warning in kernel.log is the frozen stub that the
  comparator replaces, not the solution.
- (m,n) <-> (n,m) symmetry (swap H,K and A,B) is a trivial relabeling, so (3,n) follows from (n,3). It is
  not separately formalized.

## QUERIES RUN (all 2026-12-11)

1. gh: `gh repo view` / clone / `gh pr view 2` with statusCheckRollup for all 18 lean4human repos matching
   `org:lean4human BMV` (GitHub search API). `gh run download` of every "Paper target contribution" artifact
   for each merged proof PR, then I parsed receipt.json and kernel.log. Job log API for run 47962261464.
2. gh api: trureturing branches, default branch (`dev`), tree of `D5/S3/Quantum/Analysis` at dev HEAD
   9c4963838c43 and at 5946c21. Sparse blobless clone of that directory, then grep for theorem statements,
   `sorry|admit|axiom|native_decide|implemented_by|extern`, `#print axioms`, `UpperPSD`.
3. gh search prs --repo the-omega-institute/trureturing "refined BMV" (39 PRs, listed in SOURCES). gh pr view
   #32612, #32753, #32905, #33891, #32830 (bodies and checks), plus checks of #34433 and #34472.
4. Cloned and read lluiseriksson/hagele-bmv-trace-sos, NiuVector/Refined-BMV-Conjecture and anshM123/OQP-40
   (git log, server created_at/pushed_at, Lean statements, axiom logs). gh api readmes of oolyb/oqp40-lower-
   bound-proofs, legendcapital45/lean-proofs, Asakitan/refined-bmv-three-by-three, mxym/math
   research/refined-bmv-cyclic-cut, cole-dexter/novum-index entry.
5. gh pr view lefttosolve2/open-math-agents #153926 (with comments), #228465, #235199, #217870, #223340,
   #238511, #246629, #249031, #257992.
6. gh api formal-conjectures FormalConjectures/OpenQuantumProblems/40.lean.
7. Zenodo API: records 24562123, 24980844, 24989301, 24731813, 24852963, 24580292.
8. arXiv API (sorted by date, results through 2026-12-07): all:Bessis; abs:"Golden-Thompson"; all:"refined BMV";
   abs:"Moussa". arXiv API id_list=2611.00129 (still v1 only).
9. WebSearch (extended): refined Bessis-Moussa-Villani lower bound every dimension proof 2026.
10. WebSearch: leanprover zulip refined BMV Hägele lower bound Lean (no Zulip thread found).
11. WebFetch: OQP #40 page (still lists the problem as open; no update notes).
12. scripts/github_search.py runs (log appended to github_search.md under "Re-check sweep"):
    - `--terms "refined BMV" --arxiv 2611.00129 --no-zenodo`
    - `--terms "Hagele BMV" --terms "RefinedBMV" --terms "Open Quantum Problem 40" --terms "Bessis Moussa Villani
      lower bound" --names "OpenQuantumProblem40"` (GitHub + Zenodo)
    - The first attempt (`… --suggest-repos --out <scratch>`) produced NO output and NO file, with exit 0.
      Either `--suggest-repos` suppresses the sweep or `--out` fails silently; that run counts as NOT SEARCHED,
      and the sweep was redone without those flags.
Not accessed: Google Scholar (no API); Semantic Scholar citation lists (rate-limited on the earlier check, not
retried); zbMATH (too recent). I did not compile any Lean locally: tools/manifest.json says lean=false, and
the trureturing + Mathlib 4.35 build was out of scope. For the receipt-backed cases I rely on the lean4human
receipts; the trureturing-only cases rest on their PR reports plus my source grep.

## SOURCES CHECKED

- github.com/lean4human/L4H-20261208-004816-C969-RefinedBMV33DimensionsAtLeastFour: target = (L_{3,3}),
  d >= 4; receipt proved, standard axioms.
- …-C95F-HageleRefinedBMVFourThreeHigherDimension: (L_{4,3}), d >= 4; proved.
- …-C960-RefinedBMV44AllDimensions: (L_{4,4}), all d; proved.
- …-C963-RefinedBMV53DimensionThree: (L_{5,3}), d = 3; proved.
- …-C99B-HageleRefinedBMVThreeLettersDimensionThree: (L_{n,3}), d = 3, all n >= 5; proved.
- …-C973 (5,4), -C96C (6,4), -C972 (7,4), -C971 (8,4), -C96F (9,4), -C970 (10,4), all d: proved.
- …-BC74 (E_{4,4} product, all d) and -2E08 (E_{6,4} product, all d): proved (2026-12-10/11).
- …-2E09 (5,4 product), -A859 (7,4 product), -BC76 (8,4 product), -BC7A (9,4 Hermitian-B product),
  -A875 (10,4 PSD product, PR #2 open): targets admitted, no merged proof yet (all stronger E-forms of cases
  that are already settled in L-form).
- github.com/the-omega-institute/trureturing (dev 9c49638): source of every Lean proof above; general (p,3)
  only conditional on UpperPSD p.
- github.com/anshM123/OQP-40: earliest claims (Oct 9-11, 2026); Lean E_{3,3} all d; broad unformalized claims.
- github.com/NiuVector/Refined-BMV-Conjecture: Lean L(n,3) n <= 6, L(n,4) n in {1..6,8}; all-n m = 3 is
  conditional/interval.
- github.com/lluiseriksson/hagele-bmv-trace-sos: E_{3,4}, E_{4,4} all d via weighted trace SOS; Lean over
  integer data only; later than trureturing.
- github.com/oolyb/oqp40-lower-bound-proofs: prose (3,3) all d (same Cauchy + rank-one Schur kernel) and d = 3,
  n+m = 8.
- github.com/legendcapital45/lean-proofs: d = 3, n+m <= 10 except (5,5); native_decide certificates;
  reduction not formalized.
- github.com/Asakitan/refined-bmv-three-by-three: d = 3, (n,3) for n = 5..9.
- github.com/mxym/math research/refined-bmv-cyclic-cut: UPPER bound only (clustered criterion
  1/n + 1/m >= 1/2); says the lower bound is not decided. Irrelevant to (L).
- github.com/google-deepmind/formal-conjectures OpenQuantumProblems/40.lean: lower bound `research open`
  (sorry), upper bound `research solved`.
- lefttosolve2/open-math-agents PRs: all "result" PRs (#217870, #223340, #228465, #235199, #238511, #246629,
  #249031, #257992) are statement-only (body sorry). #153926 proposal; a comment by jh005479-sudo reports a proof
  for H with <= 2 levels, all (n,m), all d (partial Lean).
- zenodo 24852963 (Yu Yi): E_{5,5} for d = 3, and for any d when A or B has <= 3 eigenvalues; computer-assisted.
- zenodo 24562123 (Su Chen): d = 3, all (n,3), PDF only, not read in detail.
- zenodo 24980844, 24989301 (H. C. Jung): d = 3 (n,3) for n <= 39 and multiples of 3 up to 72; P_68 < 0.
- zenodo 24731813 (L. Eriksson): strong-BMV commutator stability; not about (L).
- arXiv 2611.00129 (still v1), 2612.04952, 2611.37945, 2611.23122, 2611.03208, 2611.33774, 2612.13034: no new
  arXiv paper on (L) found through 2026-12-07.
- oqp.iqoqi.oeaw.ac.at/refinement-of-the-bessis-moussa-villani-conjecture: still listed as open, no updates.

## NOTES

- **"Already known" check, for the lab:** the probe residual is obsolete. R3 (d >= 4, (3,3)) is settled. R1
  (d = 3, (n,3) all n) is settled. The (4,4) part of R2 is settled. Probe strategy 1 (Schur-kernel M(x,y,z)
  with a Cauchy kernel) is the published proof: anshM123 2026-10-09, trureturing #32612 (whose coefficient
  2(xy+yz+zx)/((x+y)(y+z)(z+x)) came from "an independent GPT Pro pass"), and oolyb 2026-11-27. Probe
  strategy 4 ((4,4) at d = 3) is settled for all d. Any lab "result" on these cases would be KNOWN_RESULT.
- **Candidate re-scoped targets** (only if the orchestrator wants to keep the problem):
  - (a) (5,5) in d >= 4, the smallest case with no claim anywhere. The upper bound fails at (5,5) in d = 3,
    so it is likely hard.
  - (b) Formalizing or independently verifying the (n,3), d >= 4, n >= 11 family. Claimed by anshM123 and
    NiuVector; trureturing reduces it to the scalar condition `UpperPSD p`. Any work here must cite these
    and could at best be a verification or formalization contribution.
  - (c) (19,4), (21,4), (n,4) for n >= 23. Unclaimed, but the existing per-n certificate machinery
    (trureturing Gram certificates) makes these look incremental rather than novel.
- The CLAIMED cases have unrefereed prose and computer-assisted proofs. I did not re-run their verifiers.
- Priority caveat: commit dates can be set by the author, but GitHub's server-side created_at/pushed_at for
  anshM123/OQP-40 (2026-10-09 / 2026-10-11) put its claims before Hägele's arXiv posting.
- Statement drift check: none. The Lean targets use exp of Hermitian matrices, as in source (1). OQP #40 states
  PSD; formal-conjectures uses PosDef with cfc log, which is equivalent.
- Repos to add to the github_search.py known list: the `lean4human` org (topic repos `L4H-*`, each carrying
  proof receipts), and `anshM123/OQP-40`. Script bug: `--suggest-repos` together with `--out` produced no
  output and no file (exit 0).
