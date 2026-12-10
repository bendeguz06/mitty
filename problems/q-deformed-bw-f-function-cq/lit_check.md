# Literature check: q-deformed-bw-f-function-cq

Date of check: 2026-12-10 (lit-checker, TRIAGE pass, ORCHESTRATOR s3/s7)

```
VERDICT: OPEN-CANDIDATE (needs heavy novelty pass). Confidence med. Nothing found that settles the conjecture
         f(A,B;q) <= c(q)||A||^2||B||^2 for general A,B; no counterexample; Suzuki arXiv:2611.28196 does NOT
         cover it (no q-deformation, no mention of 2208.10005). Honest caveat: a 2 Dec 2026 AI-assisted
         refutation of the SISTER conjecture (traceless ||AB-qBA||^2 <= (1+q^2)...) shows these q-deformed
         numerics-only conjectures can fail by <1% margins invisible to n<=10 numerics, so a hidden counterexample
         for f at larger n is a real possibility (our own n=3 search found none).
```

## CITATION(S)
- Source: arXiv:2208.10005 (Chruscinski-Kimura-Ohno-Singal, LAA 656 (2023) 158-166).
- Related, same group: arXiv:2202.11520 (traceless conj. now refuted: Patil-Gemini-Claude, Zenodo 10.5281/zenodo.24736702).
- Not applicable: Suzuki arXiv:2611.28196 (weighted BW, Ky Fan form; proves Mayumi et al. conjectures, no q).

## WHAT REMAINS OPEN
General A,B in M_n(C), n>=3, every q in R except q=1 (BW) and q=-1: is sup f/(||A||^2||B||^2) = c(q)?

## BEST KNOWN BOUNDS / PARTIAL RESULTS
Proved for n=2 and for A normal (source). Numerics n<=15 (authors); lit-checker n=3 BFGS (7 values of q): max ratio
0.999999998, i.e. the bound is attained and not exceeded. The extremisers in the source are the n=2 ones (embedded).

## QUERIES RUN (all 2026-12-10)
1. WebSearch: Re tr "q-deformed" Bottcher-Wenzel "c(q)" (1+q)+sqrt(2(1+q^2)) conjecture general matrices proof (no proof found)
2-4. Same web searches as in the sister slug (q-deformed commutator + BW; Patil/Gemini/Claude; Shikunov).
5. Semantic Scholar citations of arXiv:2208.10005: HTTP 429 (not used). OpenAlex works citing W4297497256: 8 citers:
   2403.04199 (weighted BW), LAA 2025 "On some conjectures concerning BW for weighted Frobenius norms", LAA 2025
   "generalization of BW for three rectangular matrices" (Nobori), 2402.01085 DDVV survey, Cauchy-Hankel commutator
   (TJMCS 2025), exponential-matrices commutators (GUJS 2026), arXiv:2609.23520 (Shi-Zhang), Zenodo refutation of the
   traceless conjecture. None treats f(A,B;q).
6. pdftotext of 2208.10005: conjecture statement verified (line "We conjecture that the theorem is also true for any
   matrices"). pdftotext of 2611.28196: grep for q/deform/2208.10005: no hit. 2609.23520: only a bibliography entry.
7. Local numerics (scipy BFGS) as described in statement.md.
8. arXiv API (export.arxiv.org) all:"q-deformed commutator": empty response, inconclusive.
Not done: Google Scholar, zbMATH, MathOverflow, blogs; Shikunov's preprint (Sep 2026, ResearchGate only) not accessed;
Z. Liu Zenodo preprint not accessed.

## SOURCES CHECKED
arXiv:2208.10005 (source), 2202.11520, 2608.03897 (Nobori, does not mention f), 2611.28196, 2609.23520, Zenodo
24736702 (refutes sister conjecture; does not mention f beyond citing 2208.10005 as related), OpenAlex/S2 citer lists.

## NOTES
- Techniques: Suzuki/Shikunov reduce to PSD of a 4x4 Hermitian matrix via Audenaert's variance identity; f(A,B;q) is
  the real part of <[B,A],[B,A]_q>, so Audenaert-type reduction is plausible but not done in any found paper.
- Risk of being solved or refuted soon: HIGH (active area, AI-assisted attacks on this very family within 2 weeks).
- Statement is as in the source (A,B complex, q real, Frobenius); scout record matches.
