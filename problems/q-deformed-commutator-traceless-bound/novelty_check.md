# Novelty check (ORCHESTRATOR s6.2): q-deformed-commutator-traceless-bound, Conjecture 2 (q <= 0)

Date of check: 2026-12-10 (lit-checker, HEAVY novelty re-check). Question: is the refutation of Conjecture 2 of
arXiv:2202.11520 via the family A_s=[[0,s,0],[0,-1,0],[0,0,1]], B_b=[[-q,0,0],[b,1,0],[0,0,0]] already in the
literature, or an immediate corollary of something published? (Correctness was not the question. We nonetheless
re-derived the identity and the q=-2 instance; see below.)

```
VERDICT: EASY COROLLARY (in fact elementary). Not KNOWN in the strict sense: no source we found states that
         Conjecture 2 (or any q<0 traceless bound) is false. But the refutation carries no novelty credit.
         (a) Read literally ("if A OR B is traceless"), Conjecture 2 is false for EVERY n >= 3, by a diagonal
             pair that needs no Patil: A = diag(n-1,-1,...,-1) (traceless), B = E_11. The ratio is
             ||[A,B]_q||^2/(||A||^2||B||^2) = (1-1/n)(1-q)^2. This is > max[g(n)(1-q)^2, 1+q^2] whenever
             (1-1/n)(1-q)^2 > 1+q^2 (n=3: q in (-2-sqrt3, -2+sqrt3); n=4, q=-1: 36 > 28).
             For the remaining q<0 at n=3, Patil's identity (2) with b = -1 does it. That identity is proved
             for ALL real q (text, README, Lean `excess_identity` with no hypothesis on q). Patil never
             mentions q<0 or Conjecture 2, and their sign choice b = sgn(1-q) fails for q<0.
         (b) STATEMENT DRIFT IN THE SOURCE: the literal statement contradicts the authors' own Figs. 3-4 (a 33%
             gap at n=3, q=-1: 8/3 vs 2). Our numerics with BOTH A and B traceless reproduce
             max[g(n)(1-q)^2, 1+q^2] exactly for n=3,4,5 and q in {-0.25,-0.5,-1,-2,-4}, including inside the
             g(n)-window at n=4,5. So the authors evidently computed, and probably meant, the both-traceless
             version. That version is NOT refuted by anything: Patil's B_b has tr B = 1-q != 0, and Patil's
             both-traceless Thm 1.4 does not transfer to q<0 (its t-coefficient 2(q-1)^2(mq-q^2-1)/m is < 0 for
             all q<0). As far as we can find, it is OPEN and untouched.
         Confidence: high (literature coverage below; exact rational checks; BFGS numerics are lower bounds
         only).
```

## Conjecture 2, verbatim (arXiv:2202.11520v2, Sect. 3, eq. (26); re-extracted from the PDF today)

Setting (abstract and eq. (2)): "For two n x n complex matrices A and B, we define the q-deformed commutator as
[A,B]_q := AB - qBA for a real parameter q." Frobenius norm ||A||_F = sqrt(tr AA^dagger).
g(n) is eq. (24): g(n) = (n^2 - 3n + 3)/(n(n-1)).

> "Conjecture 2. For any q <= 0, if A or B is traceless, the sharp bound is
>  ||[A,B]_q||_F^2 <= max[g(n)(1-q)^2, 1+q^2] ||A||_F^2 ||B||_F^2,   (26)
>  where g(n) is given by (24)."

Followed by: "As is already mentioned above, g(2) = g(3) = 1/2, and (1-q)^2/2 <= 1+q^2 for negative q, hence for
n = 2, 3, the bound is the same as the one for general case. However, for n >= 4, there is the range [q_min, q_max]
with (25), where the bound is given by g(n)(1-q)^2 ||A||_F^2 ||B||_F^2." Numerical support: "we conducted numerical
optimization for n = 2, 3, 4" (Figs. 3, 4).
Intro version ([Case 2-1]): "For q <= 0, we conjecture that the sharp bound depends on n the following way: ...".

Quantifiers, as read: for every n >= 2 (n is the matrix size; implicitly for each n), for every real q <= 0, for all
A, B in M_n(C) with tr A = 0 or tr B = 0, the inequality (26) holds. "Sharp" means the constant
max[g(n)(1-q)^2, 1+q^2] is the supremum of ||[A,B]_q||^2/(||A||^2||B||^2) over that class, i.e. it is attained or
approached. So the conjecture is simultaneously an upper bound and an optimality claim. It is false as soon as the
upper bound fails for one n, one q <= 0 and one pair. (The "for n = 2, 3, the bound is the same as the one for
general case" sentence is internally loose: the general-case q<=0 bound is (1-q)^2, not 1+q^2. It does not affect
the statement.)

## How much of Patil transfers to q < 0 (exactly)

1. **Identity (2) holds verbatim for all real q.** Patil's Theorem 1.2 states "Let q > 0 and s, b in R", but the
   proof is a pure polynomial computation with no use of q > 0. Their README table says "The exact formula above, for
   all real q, s, b: Proved, checked by the Lean kernel". The Lean theorem is
   `excess_identity (q s b : ℝ) : frobSqR (qCommR q (A3 s) (B3 q b)) - (1 + q ^ 2) * frobSqR (A3 s) * frobSqR (B3 q b)
   = 2*q*(1-q)*b*s - (1+2*q^2)*b^2 - (2*(1+q^2)^2 - (1-q)^2)`, with no hypothesis on q. (Correct grouping: the constant
   is -(2(1+q^2)^2 - (1-q)^2). The triage lit_check.md dropped those parentheses and wrote "- (1-q)^2"; that is a
   transcription sign slip, not a mathematical issue.)
   We re-derived it with sympy for symbolic real q, s, b: it matches (see "Checks" below).
2. **What must change for q < 0:** only the sign choice. Patil uses b = sgn(1-q), which for q < 0 equals +1 and makes
   the linear term 2q(1-q)s < 0, so it gives nothing. One must take b = sgn(q(1-q)) = -1 for q < 0. The excess is then
   2|q|(1-q)s - (2q^4 + 5q^2 + 2q + 2) > 0 for s > s0(q) = (2q^4+5q^2+2q+2)/(2|q|(1-q)). The constant polynomial is
   the same as Patil's, evaluated at q < 0; it is positive for all real q.
   Example: q = -2 gives s0 = 50/12 ≈ 4.17. With s = 5: ||AB + 2BA||^2 = 820 > 810 = 5·27·6.
3. **Bound matching:** at n = 3, g(3) = 1/2 and (1-q)^2/2 <= 1+q^2 for all real q. So max[g(3)(1-q)^2, 1+q^2] = 1+q^2,
   and Conjecture 2 at n = 3 is literally Patil's inequality (1) at q < 0. Hence Conjecture 2 fails at n = 3 for
   every q < 0 (q = 0 is excluded: there the q-term vanishes, and Conjecture 2 at q = 0 is true trivially,
   ||AB|| <= ||A|| ||B|| with bound max[g(n), 1] = 1).
4. **n >= 4:** padding with zeros (Patil's own remark after Thm 1.2) shows Conjecture 2 fails for every n >= 3 and
   every q < 0 with 1+q^2 >= g(n)(1-q)^2. Inside the g(n)-window, Patil's family is not enough, but the elementary
   diagonal pair A = diag(n-1,-1,...,-1), B = E_11 (ratio (1-1/n)(1-q)^2 > g(n)(1-q)^2) refutes it there. So, read
   literally, Conjecture 2 is false at every n >= 3 for every q < 0. (Patil's both-traceless Thm 1.4 does NOT
   transfer: for q < 0 its t-coefficient 2(q-1)^2(mq-q^2-1)/m is negative.)
5. **Does Patil remark on q < 0 or Conjecture 2?** No. We grepped paper/main.tex, main.pdf, README.md,
   QCommutatorCounterexample.lean, numerics/qbw_numeric.py and numerics/results.txt for negative / q<0 / q<=0 /
   Conjecture 2 / g(n) / anti: zero hits. The numerics table covers only q in {0.25, 0.5, 0.8, 1, 1.25, 2, 3, 4}. Their
   symmetry remark (rho_q(A,B) = rho_{1/q}(B,A)) maps q < 0 to 1/q < 0, so q < 0 is never reached from q > 0. The
   Lean `counterexample_real` and `conjecture_fails` theorems assume 0 < q. A one-line edit (b := -1, same nlinarith)
   would cover q < 0.

## CITATION(S)

- D. Patil, Gemini, Claude, "The q-deformed Böttcher-Wenzel inequality fails for traceless matrices (preprint and Lean 4
  formalization)", Zenodo v1.0.0, 2026-12-02, doi:10.5281/zenodo.24736702 (concept 10.5281/zenodo.24736601);
  https://github.com/Volkopat/q-deformed-bw-counterexample (3 commits, all 2026-12-02; 0 issues; 1 Zenodo version).
- Left to Solve problem arxiv-2202.11520 (https://lefttosolve.com/p/arxiv-2202.11520): only Conjecture 1 (q > 0) is
  formalised and refuted (Volkopat/Gemini, PR #35899, 2026-11-28; shorter proofs PR #38320 and #225863; review issue
  #144136). None mentions q < 0.
- Source: D. Chruściński, G. Kimura, H. Ohno, T. Singal, LAA 646 (2022) 95-106, arXiv:2202.11520v2.

## QUERIES RUN (all 2026-12-10)

1. curl arXiv PDF 2202.11520v2 + pdftotext: Conjecture 1, Conjecture 2 and [Case 2-1] re-extracted verbatim.
2. curl Zenodo 24736702 main.pdf + pdftotext: read in full.
3. GitHub API: repo metadata, contents, issues (none), commits (3). Raw files: README.md, QCommutatorCounterexample.lean,
   paper/main.tex, numerics/qbw_numeric.py, numerics/results.txt, LeftToSolve/statement.lean, .zenodo.json. All
   grepped for negative-q / Conjecture 2 content: none.
4. Zenodo API: versions of concept 24736601 (only v1.0.0 with the PDF record 24736702); quoted-phrase searches
   "q-deformed commutator" (5 hits), "deformed commutator" (6), "Böttcher-Wenzel" (17), "Böttcher--Wenzel" (17),
   "Bottcher-Wenzel" (11), "Böttcher–Wenzel" (13). Every hit was triaged. None treats q < 0 traceless.
5. OpenAlex `filter=cites:W4221067338` (2202.11520): 6 citers (Zenodo Patil, Nobori LAA 2026, Fang-Cheng LAA 2025,
   Mayumi et al. LAA 2024, DDVV survey 2402.01085, 2208.10005).
6. Semantic Scholar `arXiv:2202.11520/citations`: HTTP 429 on three attempts (not obtained). We used OpenAlex instead.
   For 2208.10005 it succeeded (7 citers).
7. arXiv API: all:"deformed commutator", abs:Wenzel, all:"Böttcher-Wenzel", abs:"q-deformed" AND abs:Frobenius
   (sorted by date). The only q-deformed-BW paper after the source is Nobori 2608.03897 (v2).
8. pdftotext + grep of Nobori 2608.03897 (q >= 0 only; recalls the general q <= 0 bound (1-q)^2; no traceless
   discussion), Mayumi et al. 2403.04199 (cites only), Nicolas Zenodo 21675641/21693829/21718514/21781586 (cite
   2202.11520 only as "a different question"), Suzuki 24811648 and 2611.28196 (no q-deformation).
9. Left to Solve: pages arxiv-2202.11520 and arxiv-2208.10005. gh api: PR/issue search for "2202.11520" in
   lefttosolve2/open-math-agents (PRs #31055, #35899, #38320, #225863, issue #144136): all q > 0.
10. zbMATH Open API: ti:"q-deformed commutator" (source + Nobori only); "Böttcher-Wenzel" (27 docs): nothing on q < 0
    traceless.
11. WebSearch: "Böttcher-Wenzel" q-deformed negative q traceless counterexample "g(n)" conjecture. Only the source
    and Nobori.
12. WebSearch: "q-deformed" commutator Frobenius traceless "negative q" OR "q<0" OR "q ≤ 0" bound counterexample 2026
    Patil. Nothing.
13. WebSearch: AI solves Böttcher-Wenzel conjecture q-deformed Gemini OR Claude OR GPT OR AlphaEvolve 2026
    counterexample. Unrelated AI items only.
14. WebSearch: "Böttcher-Wenzel" mathoverflow q-deformed OR "one parameter" OR "anticommutator" traceless bound. No MO
    thread.
15. WebSearch: Kimura Ohno Chruściński 2026 Böttcher-Wenzel arXiv q-deformed commutator new results. No erratum or
    follow-up by the source authors on the traceless conjectures.
16. curl + pdftotext of arXiv:2106.08016v2 (Chruściński-Fujii-Kimura-Ohno, same group, 2021): Thm 2 gives the
    (1-1/n) traceless-A constants for the r-function. It does not discuss [A,B]_q, but shows the authors knew the
    traceless-diagonal mechanism.
Not accessible: Google Scholar (no API; general web search only), ResearchGate.

## Checks (independent, 2026-12-10; sympy + numpy, scratch script)

- Symbolic: ||[A_s,B_b]_q||^2 - (1+q^2)||A_s||^2||B_b||^2 = 2q(1-q)bs - (1+2q^2)b^2 - (2(1+q^2)^2 - (1-q)^2)
  identically in real q, s, b (sympy simplify of the difference = 0).
- q = -2, s = 5, b = -1 (B = [[2,0,0],[-1,1,0],[0,0,0]]): 820 vs 810 (exact integers).
- **Elementary diagonal refutation (exact rationals):** A = diag(n-1,-1,...,-1), B = diag(1,0,...,0):
  n=3: q=-1 gives 16 > 12, q=-1/2 gives 9 > 15/2, q=-2 gives 36 > 30.
  n=4: q=-1 gives 36 > 28, q=-1/2 gives 81/4 > 63/4, q=-2 gives 81 > 63.
  n=5: q=-1 gives 64 > 52, q=-1/2 gives 36 > 117/4, q=-2 gives 144 > 117.
  In general the ratio is (1-1/n)(1-q)^2, and (1-1/n) - g(n) = (n-2)/(n(n-1)) > 0 for n >= 3. Equivalently,
  A = P - I/n and B = P for a rank-one projector P. The source's own g(n) example is A = B = diag(n-1,-1,...,-1);
  replacing B by E_11 is the whole trick. The same group's 2021 paper (arXiv:2106.08016, Thm 2) already has the
  (1-1/n) traceless-A phenomenon for the r-function, so the mechanism was known to the authors.
- **Patil family at n=3, max over (s,b) of ratio/(1+q^2) (BFGS):** q=-0.1: 1.00321; q=-0.5: 1.0721; q=-1: 1.0883;
  q=-2: 1.0400; q=-5: 1.0065. It exceeds 1 for every tested q<0.
- **Numeric sup, A traceless only, B free (BFGS, 12 starts, complex; sigma_max of I(x)A - q A^T(x)I):** it equals
  (1-1/n)(1-q)^2 to 5 digits for n=3,4,5 and q in {-0.5,-1,-1.5,-2}. Ratio to the Conj. 2 bound: n=3: 1.20-1.33;
  n=4: 1.2857; n=5: 1.2308.
- **Numeric sup, A AND B traceless (B restricted to the traceless subspace; 10 starts):** it equals
  max[g(n)(1-q)^2, 1+q^2] to 5 digits for n=3,4,5 and q in {-0.25,-0.5,-1,-2,-4}. Examples: n=4, q=-1: 2.33333 =
  4·g(4); n=5, q=-0.5: 1.46250 = 2.25·g(5). These are lower bounds, not proofs.
Scripts (scratch, not committed): conj2.py and conj2b.py in the session scratchpad.

## NOTES

- Recommended ledger reading for Conjecture 2, AS WRITTEN ("A or B traceless"): false for every n >= 3, by an
  elementary diagonal example (q in the middle range) plus Patil's identity with b = -1 (the rest of q<0 at n=3).
  Record it as an observation inside the existing ALREADY_SOLVED refutation, e.g. "Conj. 2 of 2202.11520 as literally
  stated is false: A = diag(n-1,-1,...,-1), B = E_11 gives (1-1/n)(1-q)^2". Do not claim it as a theorem.
- The triage's statement "Conjecture 2 remains open only for n >= 4 inside the g(n)-window" is WRONG under the literal
  reading: the diagonal pair refutes it inside the window too (n=4, q=-1: 36 > 28).
- **Possible residual target (new slug candidate, not this slug):** Conjecture 2' (both traceless). For every n >= 2,
  every q <= 0, and all A, B in M_n(C) with tr A = tr B = 0:
  ||AB - qBA||_F^2 <= max[g(n)(1-q)^2, 1+q^2] ||A||_F^2 ||B||_F^2, with g(n) = (n^2-3n+3)/(n(n-1)), sharp
  (sharpness: A = B = diag(n-1,-1,...,-1), and the 2x2 example padded).
  Status: numerically consistent (n = 3, 4, 5), proved for n = 2 (source Remark 1, via su(2), for all q), and
  addressed by no paper we found. Patil's Question 1.7 is the q > 0 analogue (open for n = 3, 4).
  Suggested scores if promoted: N = 2, T ~ 0.3 (n = 3 may yield to an su(3)/Gram-matrix or SOS argument; general n is
  unclear). It would need its own triage and novelty pass. Be careful: this is our reading of the authors' intent,
  not their literal statement.
- AI-assisted provenance: Patil's mathematics is AI-produced (Gemini via Antigravity; Claude "Fable 5.2"). It is
  unrefereed, but the identity is Lean-checked and our sympy re-derivation agrees.
- Not done: local recompilation of any Lean file (not needed here; the identity was re-derived symbolically).
