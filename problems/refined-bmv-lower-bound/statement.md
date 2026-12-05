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

## Last known status
Open per 2611.00129 (29 Oct 2026); no later paper on the lower bound found (lit check 2026-12-05).

## Tractability notes
Scout: Remark 7(ii) of the source says Prop 2, Lemma 5, Lemma 6 hold for every n, so \((E_{n,3})\) for d=3 follows from \(P_n\ge0\) on the triangle -- the (5,3) case may reduce to one 2-variable polynomial check (Bernstein/SOS), unless the lossy estimates make \(P_5\) negative. d>=4 needs new ideas (triangle pairing fails). Lit-checker: \((E_{3,3})\) is a dimension-free trace-polynomial inequality; a tracial sum-of-Hermitian-squares certificate (Klep–Schweighofer style, in variables \(X=A^{1/2}, Y=B^{1/2}\)) would settle \((L_{3,3})\) for ALL d at once. Note the source certifies 3x3 proofs by exact arithmetic; the source text was written by an AI system (stated in the arXiv comments) and has not been refereed.

## Lean formalizability notes
Statement: Matrix (Fin d) (Fin d) ℂ, IsHermitian, Matrix.exp, trace, word sums over Finset of B-positions. Proof via (E) needs Araki–Lieb–Thirring and Lie–Trotter (not in Mathlib) -- hard. The polynomial inequality \((E_{n,m})\) or \(P_5\ge0\) is a cleaner formal target.

## Scores (scout)
N = 3, T = 0.35
