# Literature check: q-deformed-commutator-traceless-bound

Date of check: 2026-12-10 (lit-checker, TRIAGE pass, ORCHESTRATOR s3/s7)

```
VERDICT: SOLVED (refuted: ALREADY_SOLVED as a conjecture, answer = FALSE) -- confidence high on the mathematics
         (re-verified by exact integer arithmetic), medium on "published status" (the refutation is an
         unrefereed, AI-authored Zenodo preprint with a Lean file; no human referee, no arXiv posting found).
         Conjecture 1 (q>0, A or B traceless): FALSE for every q>0, q != 1 and every n>=3 (true for n=2).
         Conjecture 2 / "Case 2-1" (q<=0, traceless, max[g(n)(1-q)^2, 1+q^2]): FALSE at n=3 for all q<0
         (lit-checker's own extension of the same example; checked exactly at q=-2 and numerically at q=-0.5).
         Remains open only for n>=4 and the narrow window of q where g(n)(1-q)^2 is the max (the sharp bound there).
```

## CITATION(S)
- D. Patil, Gemini, Claude, "The q-deformed Boettcher-Wenzel inequality fails for traceless matrices (preprint and
  Lean 4 formalization)", Zenodo, v1.0.0, 2 Dec 2026, doi:10.5281/zenodo.24736702 (concept doi 10.5281/zenodo.24736601);
  code https://github.com/Volkopat/q-deformed-bw-counterexample. Self-declared: not human refereed, novelty not
  confirmed by a specialist. Main file: https://zenodo.org/records/24736702/files/main.pdf
- Source: arXiv:2202.11520 (Chruscinski-Kimura-Ohno-Singal, LAA 646 (2022) 95-106).

## WHAT REMAINS OPEN
- Conjecture 1: nothing as stated (disproved). Residual question (Patil Question 1.7): for BOTH A,B traceless, does (7)
  hold for n <= 2+q+1/q (n=3,4 all q)? Not the conjecture on the list.
- Conjecture 2 for n>=4: sharp constant in the q-window around the g(n) regime; and for n>=3 the true sharp constant
  for q<0 traceless is now strictly larger than max[g(n)(1-q)^2,1+q^2] at least at n=3. Optimal constants r_1(n,q) are
  not known in closed form (numerics only, excess <1% for n=3).

## BEST KNOWN BOUNDS / PARTIAL RESULTS
- n=2 proved (source). Normal A or B: (1+q^2) sharp (source).
- Counterexample family (Patil Thm 1.2): A_s=[[0,s,0],[0,-1,0],[0,0,1]] (tr 0), B_b=[[-q,0,0],[b,1,0],[0,0,0]].
  ||[A_s,B_b]_q||^2-(1+q^2)||A_s||^2||B_b||^2 = 2q(1-q) b s - (1+2q^2)b^2 - 2(1+q^2)^2 - (1-q)^2 (algebraic in q; the
  preprint states q>0, but the identity holds for all real q).
- Lit-checker exact checks (python integers, 2026-12-10):
  q=2: A=[[0,15,0],[0,-1,0],[0,0,1]], B=[[-2,0,0],[-1,1,0],[0,0,0]]: 6812 vs 6810 (matches preprint).
  q=2, n=5, both traceless (Thm 1.4): 16417164 vs 16416720 (matches preprint).
  q=-2 (Conj. 2, n=3, bound max[4.5,5]=5): A=[[0,5,0],[0,-1,0],[0,0,1]], B=[[2,0,0],[-1,1,0],[0,0,0]]:
  ||AB+2BA||^2=820 > 810 = 5||A||^2||B||^2 (s=5; ||A||^2=27, ||B||^2=6). Violation.
- Numerically the violations are tiny (<1% n=3), which explains why the authors' numerics (n<=10) missed them.

## QUERIES RUN (all 2026-12-10 unless noted)
1. WebSearch: q-deformed commutator Frobenius norm Bottcher-Wenzel conjecture proof Chruscinski Kimura Ohno Singal
2. WebSearch: "q-deformed commutator" Bottcher-Wenzel inequality proof conjecture 2026
3. WebSearch: Patil Gemini Claude "q-deformed" Bottcher-Wenzel counterexample traceless "Left to Solve" (no hit by search;
   found instead via OpenAlex, below)
4. WebSearch: Shikunov Bottcher-Wenzel weighted Frobenius norm proof 2026 arXiv
5. Semantic Scholar API: citations of arXiv:2202.11520 (5 citers: 2608.03897, LAA 2025 weighted-BW conjectures, 2403.04199,
   2402.01085 survey, 2208.10005). Second request (2208.10005) hit HTTP 429.
6. OpenAlex API: works citing W4221067338 (2202.11520): 6 citers incl. the Zenodo refutation (2026-12-02).
   Same for W4297497256 (2208.10005): 8 citers.
7. WebFetch arxiv.org/abs/2611.28196 (Suzuki) and pdftotext of full PDF: grep "deform|2202.11520|2208.10005|Singal|q-":
   zero hits. Suzuki does NOT treat q-deformed commutators.
8. pdftotext of arXiv:2609.23520 (Shi-Zhang, Nobori's 3-matrix conjecture): only cites 2208.10005 in reference list.
9. pdftotext of arXiv:2608.03897 (Nobori v2, 23 Nov 2026): states Conj. 1 as open background ("reported in [10] that (3) fails for
   non-normal matrices"), proves bounds with Ky Fan (2),2 and sigma_n only.
10. Zenodo record 24736601/24736702 fetched; PDF downloaded and read in full; counterexamples recomputed in exact integers.
11. arXiv API (export.arxiv.org) all:"q-deformed commutator" and Bottcher+Wenzel sorted by date: returned nothing (API empty
    response; not conclusive).
Not done: Google Scholar (no API), zbMATH, MathOverflow, blogs (Tao etc.) not searched in depth; no refereeing evidence found.

## SOURCES CHECKED
- arXiv:2202.11520: source; statement quoted verbatim (Conjecture 1 Sect. 3; Conjecture 2 eq. (26)).
- Zenodo 10.5281/zenodo.24736702 (+GitHub repo existence confirmed by API): refutation; verified.
- arXiv:2608.03897 (Nobori): no resolution. arXiv:2611.28196 (Suzuki): no q-deformed content. arXiv:2609.23520: unrelated.
- OpenAlex/Semantic Scholar citer lists: no other paper touches the traceless conjecture.

## NOTES
- The refutation is AI-produced (Gemini + Claude, operated by D. Patil); AI-assisted claim held up under our independent
  integer check of the n=3 and n=5 examples. Lean file not rebuilt by us.
- Ledger action suggested: CANDIDATE -> ALREADY_SOLVED (conjecture false); do not attack. A possible residual target is
  the sharp constant for n>=4/q<0 or Patil's Question 1.7 (both traceless, n=3,4), but novelty risk is high (the
  active BW community will follow up) and the objects are no longer "the listed conjecture".
- Statement drift: the scout's "Case 2-1" = Conjecture 2 (Sect. 3) / [Case 2-1] (Sect. 1); the scout wrote "Conjecture 1 in Sect. 3" correctly.

## ERRATUM (orchestrator, 2026-12-10, from formalizer and heavy novelty reports)
The family identity displayed above is mis-transcribed (it gives 0 instead of 2 at Patil's q=2 example). For
A_s=[[0,s,0],[0,-1,0],[0,0,1]], B_b=[[-q,0,0],[b,1,0],[0,0,0]]:
||AB - qBA||^2 - (1+q^2)||A||^2||B||^2 = 2q(1-q)bs - (1+2q^2)b^2 - (2q^4+3q^2+2q+1).
The q=-2, s=5, b=-1 instance (820 > 810) was recomputed exactly by the formalizer and the novelty checker.
The claim "Conjecture 2 remains open for n>=4 in the g(n)-window" is WRONG: A=diag(n-1,-1,...,-1), B=E_11
refutes it there too (see novelty_check.md). Status: KNOWN_RESULT.
