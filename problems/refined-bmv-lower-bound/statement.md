# refined-bmv-lower-bound

**Slug:** `refined-bmv-lower-bound`
**Source:** D. Hägele, 'On the lower bound of the refined Bessis–Moussa–Villani conjecture: proof of the cases S_{6,3} and S_{7,3} for 3x3 matrices', arXiv:2611.00129v1 (29 Oct 2026), https://arxiv.org/abs/2611.00129 . Original problem: Open Quantum Problems #40, 'Refinement of the Bessis–Moussa–Villani conjecture' (conjecture due to D. Hägele, communicated by R. F. Werner), https://oqp.iqoqi.oeaw.ac.at/refinement-of-the-bessis-moussa-villani-conjecture
**Source type:** arXiv paper (math.RA; math-ph, math.OA) listing open cases; Open Quantum Problems #40
**Recorded:** 2026-12-04 (scout, arXiv physics/quantum-info discovery round); statement file written 2026-12-05 (lit-checker)

## Exact statement (verbatim from source)

[Hägele 2026, Introduction] "With \(\mathcal A_{n,m}(A,B) := \binom{n+m}{m}^{-1} \operatorname{Tr} S_{n+m,m}(A,B)\) [where \(S_{p,m}(A,B)\) is the sum of all \(\binom{p}{m}\) words of length \(p\) with \(m\) letters \(B\) and \(p-m\) letters \(A\)] it reads, for Hermitian \(\alpha,\beta\) of any size \(d\),
\(\operatorname{Tr} e^{n\alpha+m\beta} \le \mathcal A_{n,m}(e^{\alpha},e^{\beta}) \le \operatorname{Tr}(e^{n\alpha}e^{m\beta})\). (1) ... The upper bound in (1) is false: Cha and Lee found 3x3 counterexamples for n = m = 5. The lower bound,
\(\mathcal A_{n,m}(e^{\alpha},e^{\beta}) \ge \operatorname{Tr} e^{n\alpha+m\beta}\)  \((L_{n,m})\)
is open as far as we know."

Theorem 1 (proved there): \((L_{n,m})\) holds if (a) \(\min(n,m)\le 2\), any \(d\); (b) \(d\le 2\), any \(n,m\); (c) \(d=3\) and \(n+m\le 7\).

Remark 7(iii) (paraphrase of source): the cases (3,3) and (4,3) remain open for \(d\ge 4\); for \(d=3\) the first cases not covered are (4,4), (5,3), (3,5).

OQP #40 form (equivalent, \(A=e^\alpha, B=e^\beta\) positive definite): with \(p_{nm}(A,B)\) = \(\binom{n+m}{n}^{-1}\) x coefficient of \(t^n s^m\) in \(\operatorname{tr}(tA+sB)^{n+m}\):
\(\operatorname{tr}(A^nB^m) \ge p_{nm}(A,B) \ge \operatorname{tr}\exp(n\log A + m\log B)\). Left inequality: FALSE (Cha–Lee, arXiv:2603.19927). Right inequality = this problem.

## Stronger sufficient statement used in the source (not itself conjectured)

\((E_{n,m})\): for PSD \(A,B\), \(\mathcal A_{n,m}(A,B) \ge \operatorname{Tr}(A^{n/m}B)^m\). \((E_{n,m})\Rightarrow(L_{n,m})\) via Araki–Lieb–Thirring + Lie–Trotter (source Lemma 2). Proved: \(m\le2\) any d; \(d\le2\); \(d=3, m=3, n\in\{3,4\}\).

## Interpretation
(orchestrator: to be fixed before the freeze)
Smallest open targets:
- (T1, dimension) \((L_{3,3})\) for \(d=4\) Hermitian \(\alpha,\beta\); sufficient: \((E_{3,3})\), i.e. \(\tfrac1{20}\operatorname{Tr}S_{6,3}(A,B)\ge\operatorname{Tr}(AB)^3\) for 4x4 PSD \(A,B\) (a pure polynomial trace inequality, degree (3,3)).
- (T2, length) \((L_{5,3})\) (equivalently \((L_{3,5})\)) and \((L_{4,4})\) for \(d=3\). Per Remark 7(ii), \((E_{5,3})\) for d=3 reduces to \(P_5\ge0\) on \(0\le x\le y<1\) (not checked in the source).

## Notability evidence
Problem 40 of the IQOQI Vienna Open Quantum Problems list; interpolates Golden–Thompson (n=m=1) and Stahl's BMV theorem (Acta Math 2013). Formal-conjectures issue google-deepmind/formal-conjectures#3457 (open, lower bound flagged unresolved). Active 2026 literature on the refined/corrected BMV (Cha–Lee 2603.19927; Dinh 2605.17782; Dinh–Le–Vuong 2610.31851; Dinh–Le–Ho 2612.04952).

## Known partial results
See Theorem 1 above. Upper half disproved (Cha–Lee, 3x3, n=m=5). Corrected pinching lower bound \(\mathcal A_{n,m}(A,B)\ge \operatorname{Tr}(A^nE_A(B)^m)\) proved (Dinh et al. 2026) -- a different inequality, does not imply \((L)\).

## Known results
(updated by lit-checker novelty re-check, 2026-12-11; details and audit in novelty_recheck.md)

Kernel-checked Lean, exact statement \(\operatorname{Tr}\exp(nH+mK)\le\) word mean for Hermitian H,K, standard axioms only, independently re-verified by lean4human proof receipts (Lean kernel + nanoda, comparator against frozen target):
- (3,3), every d (target d>=4): trureturing PR #32612 (2026-11-21) `RefinedBMV.L33_all`; lean4human L4H-20261208-004816-C969 PR #2 merged 2026-12-08 (f110ab7).
- (4,3)/(3,4), every d: trureturing #32629 `RefinedBMV.L43_all`; lean4human ...C95F PR #2, 2026-12-08.
- (4,4), every d (incl. d=3): trureturing #33891 (2026-11-24) `exponential_bound44`; lean4human ...C960 PR #2, 2026-12-08. Product form E_{4,4} all d: ...BC74 PR #2, 2026-12-11.
- (5,3), d=3: lean4human ...C963 PR #2, 2026-12-08.
- (n,3)/(3,n), d=3, every n>=5: lean4human ...C99B PR #2, 2026-12-08 (trureturing rev 6a75e45; three-spectral-values theorem, trureturing #32830).
- (n,4), every d, n = 5,6,7,8,9,10: lean4human ...C973, C96C, C972, C971, C96F, C970 (all PR #2, 2026-12-08).

Merged Lean in trureturing (authors report standard axioms; no third-party receipt; not rebuilt by the lab):
- (p,3), every d, p = 5..10 (#32753, #32905, 2026-11-21); (p,3) at d=4, p=5,6,7 (#32737).
- (13,4), (17,4), every d (#34433, #34472, 2026-11-26).
- (p,3), every p and d, when H has <= 3 distinct eigenvalues (#32830).
- (p,3) for every p and d conditional on the scalar kernel condition `UpperPSD p` (`ExtremeWalk.exponential_bound_all`).

Claimed, unrefereed:
- anshM123/OQP-40 (server dates 2026-10-09..11, before Hägele's arXiv): Lean E_{3,3} all d; prose/computer claims of (L) for min(n,m)<=3 all n all d, (4,4),(4,6),(6,4) all d, (n,4) for n=3..16,18,20,22 all d, A or B with <=2 eigenvalues, d=2.
- NiuVector/Refined-BMV-Conjecture (2026-11-27): Lean L(n,3) n<=6, L(n,4) n in {1..6,8} all d (self-reported build); all n for m=3 via interval arithmetic (Lean conditional).
- oolyb/oqp40-lower-bound-proofs (2026-11-27, Zenodo 10.5281/zenodo.24580292): (3,3) all d; d=3, n+m=8.
- lluiseriksson/hagele-bmv-trace-sos (2026-12-10): E_{3,4}, E_{4,4} all d (Lean over integer data only).
- legendcapital45/lean-proofs (2026-11-28..12-06): d=3, all n+m<=10 except (5,5) (native_decide certificates).
- Zenodo 24852963 (Yu Yi, 2026-12-05): E_{5,5}, hence (L_{5,5}), for d=3 and for any d when A or B has <=3 distinct eigenvalues (computer-assisted).
- Zenodo 24562123 (Su Chen, 2026-11-26): d=3, all (n,3). Zenodo 24980844/24989301 (H. C. Jung, 2026-12-09): d=3, (n,3) for n<=39 and multiples of 3 up to 72; Hägele's sextic P_68 < 0.
- jh005479-sudo (comment on open-math-agents PR #153926, 2026-11-30): all (n,m), all d, when H has <=2 levels.

Still open (no claim found): (5,5) for d>=4; min(n,m)>=5 in general; (n,4) for n = 19, 21, >=23. Not formalized: (n,3) for d>=4 and n>=11 (claimed only). General (L_{n,m}) open (formal-conjectures OQP 40 `refined_bmv.parts.lower` tagged research open, 2026-12-10).

## Last known status
Open per 2611.00129 (29 Oct 2026); no later paper on the lower bound found (lit check 2026-12-05).
Re-check 2026-12-11: general (L_{n,m}) still open, but all smallest open targets named in the source ((3,3) d>=4; (4,4), (5,3), (3,5) d=3) are settled by kernel-checked Lean (trureturing + lean4human receipts, 2026-11-21..12-08); see Known results.

## Tractability notes
Scout: Remark 7(ii) of the source says Prop 2, Lemma 5, Lemma 6 hold for every n, so \((E_{n,3})\) for d=3 follows from \(P_n\ge0\) on the triangle -- the (5,3) case may reduce to one 2-variable polynomial check (Bernstein/SOS), unless the lossy estimates make \(P_5\) negative. d>=4 needs new ideas (triangle pairing fails). Lit-checker: \((E_{3,3})\) is a dimension-free trace-polynomial inequality; a tracial sum-of-Hermitian-squares certificate (Klep–Schweighofer style, in variables \(X=A^{1/2}, Y=B^{1/2}\)) would settle \((L_{3,3})\) for ALL d at once. Note the source certifies 3x3 proofs by exact arithmetic; the source text was written by an AI system (stated in the arXiv comments) and has not been refereed.

## Lean formalizability notes
Statement: Matrix (Fin d) (Fin d) ℂ, IsHermitian, Matrix.exp, trace, word sums over Finset of B-positions. Proof via (E) needs Araki–Lieb–Thirring and Lie–Trotter (not in Mathlib) -- hard. The polynomial inequality \((E_{n,m})\) or \(P_5\ge0\) is a cleaner formal target.

## Scores (scout)
N = 3, T = 0.35
