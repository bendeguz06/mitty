# Literature check: refined-bmv-lower-bound

Date of check: 2026-12-05 (lit-checker, Mitty section 3)

```
VERDICT: PARTIALLY SOLVED; the stated target (general lower bound (L_{n,m})) is OPEN (confidence med).
         Upper half of the refined conjecture: SOLVED in the negative (Cha-Lee, arXiv:2603.19927).
         Lower half: proved for min(n,m)<=2 (any d), d<=2 (any n,m), d=3 & n+m<=7 (Hägele, arXiv:2611.00129v1,
         unrefereed, AI-written per its own comments). No counterexample and no further proof found.
```

## CITATION(S)

- D. Hägele, arXiv:2611.00129v1 (29 Oct 2026), "On the lower bound of the refined BMV conjecture: proof of the
  cases S_{6,3} and S_{7,3} for 3x3 matrices". States (L_{n,m}) "is open as far as we know"; Theorem 1 (a)-(c);
  Remark 7(iii): (3,3),(4,3) open for d>=4; (4,4),(5,3),(3,5) first open for d=3. Remark 7(ii): (E_{n,3}), d=3,
  reduces to P_n >= 0 on 0<=x<=y<1; "We have not treated n>=5". Comments: proof written by an AI (Claude),
  checked by another AI, author-guided. Not peer reviewed.
- Open Quantum Problems #40 (IQOQI Vienna), conjecture of D. Hägele communicated by R. F. Werner. Status "open";
  no dated updates.
- H. Cha, J. Lee, arXiv:2603.19927 (v6, 5 Sep 2026): disproves the UPPER bound (3x3, n=m=5). Mentions the lower
  bound only in the statement; no lower-bound tests.
- T. H. Dinh, arXiv:2605.17782; Dinh-Le-Vuong arXiv:2610.31851; Dinh-Le-Ho arXiv:2612.04952 (3 Dec 2026):
  corrected/pinching BMV A_{n,m}(A,B) >= Tr(A^n E_A(B)^m). Different inequality; no statement about
  Tr exp(n log A + m log B). Does not imply (L).
- google-deepmind/formal-conjectures issue #3457 (open). 13 Jul 2026 comment: upper bound refuted by Cha-Lee;
  "the lower bound is not addressed".

## WHAT REMAINS OPEN

(L_{n,m}): for all Hermitian d x d alpha, beta and integers n,m>=3:
  binom(n+m,m)^{-1} Tr S_{n+m,m}(e^alpha, e^beta) >= Tr e^{n alpha + m beta}.
Smallest open cases: (3,3) with d=4 (dimension direction); (5,3)/(3,5) and (4,4) with d=3 (length direction).
Sufficient (author's route): (E_{3,3}) for 4x4 PSD: (1/20) Tr S_{6,3}(A,B) >= Tr (AB)^3.

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- n=m=1: Golden-Thompson. min(n,m)<=2, any d; d<=2; d=3 with n+m<=7 (2611.00129).
- (E_{n,m}) (stronger): m<=2 any d; d<=2; d=3, m=3, n in {3,4}.
- Checker's numerics (NOT literature, float, local random hill-climbing, pure Python, few hundred evals per start):
  min log[A_{n,m}(e^a,e^b)/Tr e^{na+mb}] stayed positive (~2e-4 to 1e-3, approaching 0 only toward commuting/
  degenerate pairs) for (d,n,m) = (3,5,3),(3,4,4),(4,3,3),(4,4,3). (E_{3,3}) ratio-1 stayed positive for d=3,4,5
  (min ~5e-6, 1e-4, 2e-4). No counterexample; weak evidence only.

## QUERIES RUN (all 2026-12-05)

1. WebFetch arXiv abs + html 2611.00129 (statement, Thm 1, Remark 7, references, ancillary files).
2. WebSearch (extended): refined Bessis-Moussa-Villani conjecture lower bound
3. WebFetch OQP #40 page.
4. WebFetch arXiv abs 2610.31851, 2605.17782, 2603.19927 (+ html v6), 2611.33774, 2612.04952 (+ html), 2611.12498,
   2610.23736, 0804.3665, 0811.0030.
5. WebFetch github formal-conjectures issue #3457.
6. Semantic Scholar API citations of 2611.00129 (HTTP 429, NOT accessible), 2603.19927 (4 citing), 2605.17782 (6 citing),
   2610.31851 (429, not accessible). All citing papers reviewed by abstract.
7. arXiv API listing search (sorted by date): all:Bessis; all:"Golden-Thompson"; abs:"Araki-Lieb-Thirring";
   all:BMV AND cat:math.FA. Abstracts reviewed for 2611.37945, 2611.23122, 2611.05879, 2611.03208, 2601.07286, 2605.02314.
8. WebSearch: Golden-Thompson symmetrized words average trace "e^{nA+mB}" lower bound
9. WebSearch: Hägele Werner conjecture trace exp(n log A + m log B) coefficient tr(tA+sB)^{n+m}
10. WebSearch: "BMV" refined lower bound counterexample OR proof 2026 ...
11. WebSearch: mathoverflow averaged trace of words ... Golden-Thompson generalization (no MO thread found)
12. WebSearch: AI solves Open Quantum Problem BMV refinement Claude/Gemini/GPT (nothing beyond 2611.00129 itself
    and 2611.33774, which is about a different (upper/binomial) inequality)
13. WebFetch MathWorld BMV page (mentions only the pinching refinement).
Not accessed: Google Scholar (no API), zbMATH (papers too recent to be indexed), Semantic Scholar citations of
2611.00129 (rate-limited); arXiv listing above covers papers through 2026-12-03.

## SOURCES CHECKED

- arxiv.org/abs/2611.00129 -- source; lower bound open; precise open cases.
- oqp.iqoqi.oeaw.ac.at/refinement-of-the-bessis-moussa-villani-conjecture -- listed open, no updates.
- arxiv.org/abs/2603.19927 -- upper bound counterexample; nothing on lower bound.
- arxiv.org/abs/2605.17782 -- pinching correction (upper-side replacement); nothing on (L).
- arxiv.org/abs/2610.31851, 2612.04952 -- corrected pinching BMV proved (vN algebras); nothing on (L).
- arxiv.org/abs/2611.33774 (Kumar-Meka, AI-assisted) -- Tr(A+B)^k <= sum binom Tr A^l B^{k-l}; upper-type, not (L).
- arxiv.org/abs/2611.12498, 2610.23736 -- unrelated trace inequalities.
- arxiv.org/abs/2611.37945, 2611.23122, 2611.05879, 2611.03208, 2601.07286, 2605.02314 -- BMV-adjacent; none on (L).
- arxiv.org/abs/0804.3665, 0811.0030 -- asymptotic positivity of Hurwitz traces; not (L).
- github.com/google-deepmind/formal-conjectures/issues/3457 -- open; lower bound noted unresolved.
- mathworld.wolfram.com/Bessis-Moussa-VillaniConjecture.html -- only pinching refinement.

## NOTES

- Stahl's BMV theorem gives positivity of A_{n,m}, far weaker than (L); not a solution.
- (L) is equivalent to a "Lie-Trotter monotonicity" A_{n,m}(e^a,e^b) >= lim_k A_{kn,km}(e^{a/k},e^{b/k}) = Tr e^{na+mb}
  (random-word law of large numbers); no literature proves this monotonicity.
- The only proof of the d=3 cases is an unrefereed AI-written preprint with exact-arithmetic certificates; any
  attack should independently re-verify the (3,3),(4,3) d=3 certificates before building on them.
- Tractability: (E_{3,3}) is a dimension-free trace polynomial inequality. A tracial-SOS (cyclic sum of Hermitian
  squares) certificate in X=A^{1/2}, Y=B^{1/2} -- or with a Lagrangian/Positivstellensatz on the PSD cone -- would
  prove (L_{3,3}) for all d. Klep-Schweighofer did exactly this kind of SDP for BMV coefficients (p<=13). Needs an SDP
  solver (numpy/scipy/cvxpy are NOT installed in the repo venv at check time). The d=3 (5,3) route: compute P_5
  from the source's explicit formula and Bernstein-certify on the triangle (exact rational arithmetic, cheap).
