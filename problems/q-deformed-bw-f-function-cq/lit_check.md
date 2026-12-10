# Literature check: q-deformed-bw-f-function-cq

Date of check: 2026-12-10 (lit-checker, HEAVY novelty pass, ORCHESTRATOR s3). This file replaces the triage report
(which said OPEN-CANDIDATE). The triage report is kept unchanged as an appendix at the end.

```
VERDICT: SOLVED (proved, not refuted). Confidence high that a complete, kernel-accepted Lean 4 proof of the exact
         conjecture exists and is public. Confidence medium on "settled in the human literature": the proof is
         AI-generated (claude-code, model claude-opus-5-5, operator GitHub user tmarkovich). It was merged on the
         Left to Solve platform on 2026-12-03. It is not written up as a paper, and the platform's human
         "statement faithful / result new" review is still pending.
         We could not recompile it locally (permission denied for a local `lake env lean` run). We did check its
         statement against the source ourselves, and it is faithful.
         Before that, J. Nicolas (Zenodo preprints, Jul-Aug 2026) proved large special cases: weighted partial
         permutation A or B, nilpotent weighted shifts, all 3x3 nilpotent A, and stable rank sr(A) >= 2.
         The triage's OPEN-CANDIDATE verdict is overturned: it relied on OpenAlex and Semantic Scholar, which index
         none of these items.
```

## CITATION(S)

- **Proof (Lean 4, kernel-checked):** Left to Solve problem `arxiv-2208.10005`, https://lefttosolve.com/p/arxiv-2208.10005 ;
  proof file `proofs/arxiv-2208.10005.lean` (2067 lines), PR https://github.com/lefttosolve2/open-math-agents/pull/141891
  (opened 2026-11-30 by tmarkovich, "Agent: claude-code, Model: claude-opus-5-5", merged 2026-12-03T10:37:58Z by
  github-actions). The CI job log (actions run 46369848736, job 141683906179, 2026-11-30T07:04:06Z) reads: "accepted -
  kernel accepted; axioms within propext, Classical.choice, Quot.sound". The statement file was
  `statements/arxiv-2208.10005.lean` (PR #88346 by faddat, claude-code / claude-fable-5-2, 2026-11-29).
- **Partial results (human-signed preprints, Zenodo, unrefereed), J. Nicolas (Lycée Saint Charles, Marseille):**
  - "Sharp operator-norm bounds for the one-parameter Böttcher–Wenzel functional on square-zero matrices",
    doi:10.5281/zenodo.21675641 (2026-07-29). For A^2=0: f <= c(q)||A||_op^2||B||_F^2, sharp.
  - "The one-parameter Böttcher–Wenzel conjecture for nilpotent weighted shifts", doi:10.5281/zenodo.21693829
    (2026-07-29, 3 versions). Includes Lemma 2.1 / Cor. 2.2: the conjecture holds whenever sr(A) >= 2.
  - "The one-parameter Böttcher–Wenzel conjecture for weighted partial permutation matrices",
    doi:10.5281/zenodo.21718514 (2026-07-31). Covers A or B unitarily similar to a matrix with at most one nonzero
    entry per row and column; contains the normal case.
  - "The one-parameter Böttcher–Wenzel conjecture holds for 3x3 nilpotent matrices", doi:10.5281/zenodo.21781586
    (2026-08-04). All nilpotent A in M_3(C), every real q, via 147 exact symbolic inequalities.
- Source: D. Chruściński, G. Kimura, H. Ohno, T. Singal, LAA 656 (2023) 158-166, arXiv:2208.10005v1 (22 Aug 2022).

## Exact statement (re-extracted verbatim from arXiv:2208.10005v1)

Definitions: A, B in M_n(C), <A,B> = tr(A^*B), ||A|| = sqrt(tr A^*A) (Frobenius), [A,B]_q := AB - qBA, q in R;
f(A,B;q) := Re<[B,A],[B,A]_q> = tr(A^*B^*BA + q B^*A^*AB - ((1+q)/2)(A^*B^*AB + B^*A^*BA)) (eq. (4)).
"Theorem 1. Let A and B be n x n complex matrices. If A is a normal matrix or n = 2, then the inequality
f(A,B;q) <= c(q)||A||^2||B||^2 (7) holds, where c(q) = ((1+q) + sqrt(2(1+q^2)))/2. Moreover, this inequality is
sharp ..." / "We conjecture that the theorem is also true for any matrices A, B in M_n(C). This is numerically
supported for n up to 15." (Fig. 1 caption: "our conjecture (7) can be rephrased as
sup_{A,B != 0 in M_n(C)} f(A,B;q)/(||A||^2||B||^2) = c(q).")
Target: for every n >= 1, every A, B in M_n(C) and every real q, f(A,B;q) <= c(q)||A||^2||B||^2. Sharpness for
n >= 2 is already in the source: pad the 2x2 extremisers.

**Statement fidelity of the Lean target (checked by us):** `OMA.S_arxiv_2208_10005.main : ∀ (n : ℕ) (A B : Matrix (Fin n)
(Fin n) ℂ) (q : ℝ), (trace ((B*A - A*B)ᴴ * (B*A - (q:ℂ)•(A*B)))).re ≤ ((1+q) + Real.sqrt (2*(1+q^2)))/2 *
(trace (Aᴴ*A)).re * (trace (Bᴴ*B)).re`. This is exactly Re<[B,A],[B,A]_q> <= c(q)||A||^2||B||^2 with <X,Y> = tr(X^*Y)
and [B,A]_q = BA - qAB. It is quantified over all n, all complex matrices and all real q, with no extra hypotheses.
The proof file closes `theorem OMA.solution : type_of% @OMA.S_arxiv_2208_10005.main := ... QBW.final n A B q`, and
`QBW.final` restates the identical type.
We grepped the proof for sorry, axiom, admit, native_decide, implemented_by, extern, unsafe, #eval, run_cmd, macro and
elab: none found. The only options used are `set_option maxHeartbeats`.

**Proof idea (read from the Lean file, unaudited mathematically):** put S = c(q),
lambda = (1 - (1-q)/(2S))/2 and mu = (1 + (1-q)/(2S))/2, so lambda + mu = 1. Then S(1-2lambda^2) = 1,
S(1-2mu^2) = q and 4S lambda mu = 1+q. So S * [||BA||^2 + ||AB||^2 - 2||lambda BA + mu AB||^2] = f(A,B;q), and the
conjecture is equivalent to

  Phi: ||BA||^2 + ||AB||^2 - 2||lambda BA + mu AB||^2 <= ||A||^2||B||^2,

for lambda, mu >= 0, or for lambda in [-1/sqrt2, 0]. At q=1, lambda=mu=1/2, this is exactly BW. Phi is proved by
taking a top singular pair of B (a "Frame") and splitting cases: s^2 > 1/2 gives a long explicit certificate (the
`cert`/`pos_case`/`neg_main` lemmas, with heavy nlinarith and numeric constants 0.3083, 0.7072, 0.095); otherwise the
claim follows from operator-norm bounds. For lambda < 0 the roles of A^* and B^* are swapped.

## WHAT REMAINS OPEN

As stated, nothing: the conjecture is proved (Lean kernel). Residual items, none of them the listed problem:
- a human-readable proof / paper write-up of the Left to Solve argument (none found);
- independent recompilation of the Lean proof (not done by us; permission denied in this session; recommended for the
  verifier or formalizer if Mitty wants to cite it);
- Nicolas's side questions: an exact lambda_max(K_{A,q}) for weighted partial permutation A; whether the theorem
  extends to every A with [AA^*, A^*A] = 0. Both are moot for the inequality itself now;
- equality cases / stability for general n (not addressed anywhere we found).

## BEST KNOWN BOUNDS / PARTIAL RESULTS (chronological)

- 2022 source: n=2, A normal (any n), q=1 (BW), q=-1 (trivial).
- 2026-07/08 Nicolas (Zenodo): square-zero A (with ||A||_op), nilpotent weighted shifts, weighted partial permutation
  A or B, sr(A) >= 2 (an easy Cauchy-Schwarz corollary; similarly sr(B) >= 2), and all 3x3 nilpotent A.
- 2026-11-30 / 12-03 Left to Solve: the full conjecture, all n and all real q (Lean 4, kernel-accepted, AI-generated).

## QUERIES RUN (all 2026-12-10)

1. arXiv PDF 2208.10005v1 via curl + pdftotext: verbatim statement re-extracted (Theorem 1, conjecture sentence,
   Fig. 1 caption).
2. OpenAlex API `filter=cites:W4297497256` (2208.10005): 8 citers, the same list as the triage. None is a proof. Also
   `cites:W4221067338` (2202.11520): 6 citers. OpenAlex indexes none of the Nicolas preprints and not the Left to
   Solve proof.
3. Semantic Scholar API `arXiv:2208.10005/citations`: 7 citers (2609.23520, GUJS 2026, TJMCS 2025, 2506.17365, LAA 2025
   Fang-Cheng, 2403.04199, 2402.01085). None is a proof. `arXiv:2202.11520/citations`: HTTP 429 three times, not
   obtained.
4. arXiv API (export.arxiv.org, sorted by date): all:"deformed commutator" (40), abs:Wenzel (40),
   all:"Bottcher-Wenzel" (4), all:"Böttcher-Wenzel" (14), abs:"q-deformed" AND abs:Frobenius (15),
   abs:"relaxation rates" AND abs:Frobenius (7). New 2026 BW items: 2610.11800 (Lie algebras), 2610.08980 (Toeplitz
   BW form), 2611.28196 v3 (Suzuki), 2609.23520, 2608.03897. We downloaded 2610.11800, 2610.08980, 2608.03897 and
   2611.28196 and grepped them for deform / 2208.10005 / c(q) / one-parameter: no treatment of f(A,B;q).
5. Zenodo API, quoted phrases: "Böttcher--Wenzel" (17), "Böttcher-Wenzel" (17), "Bottcher-Wenzel" (11),
   "Böttcher–Wenzel" (13), "q-deformed commutator" (5), "deformed commutator" (6). These found the four Nicolas
   preprints plus Nicolas 21781671 (weighted BW, rank-one factor), Falcone 22071176, Xu 23918510, Vaseghi 23495116,
   Liu 23452969, Ma-Zhang 24646972, Suzuki 24811648 and Patil 24736702. Unquoted Zenodo queries were too noisy to use.
   Version lists checked: 21693829 has 3 versions, the others 1.
6. Zenodo: "Left to Solve" and lefttosolve. We checked Uyar's compendia 24765187 and 24765189 (PDFs grepped: no
   2208.10005 / Wenzel). Zenodo "Markovich": no write-up of the proof.
7. Left to Solve pages: https://lefttosolve.com/p/arxiv-2208.10005 (status: proved in Lean, statement review pending)
   and https://lefttosolve.com/p/arxiv-2202.11520 (the sister problem, refuted).
8. GitHub, lefttosolve2/open-math-agents via gh api: PR #141891 (metadata, files, check-runs, CI job log), PR #88346
   (statement), issue search for 2208.10005 / 2202.11520. The proof file was fetched via jsDelivr @main and the raw
   GitHub URL (identical, 2067 lines).
9. zbMATH Open API: ti:"q-deformed commutator" (2), ti:"one-parameter generalization of the Böttcher" (1),
   Böttcher-Wenzel (27). Nothing after the source treats f(A,B;q).
10. WebSearch (extended): "one-parameter" Böttcher-Wenzel conjecture proof Chruściński Kimura Ohno Singal c(q). Only
    the source and unrelated hits.
11. WebSearch: Nicolas "one-parameter Böttcher" conjecture nilpotent arXiv 2026. No hit; the Nicolas work is Zenodo
    only.
12. WebSearch: lefttosolve.com Böttcher-Wenzel q-deformed. No hit; the page was found by direct URL.
13. WebSearch: AI solves Böttcher-Wenzel conjecture q-deformed Gemini OR Claude OR GPT OR AlphaEvolve 2026
    counterexample. Only unrelated AI items (Jacobian conjecture etc.).
14. WebSearch: Kimura Ohno Chruściński 2026 Böttcher-Wenzel arXiv q-deformed commutator new results. No new paper by
    the source authors.
15. WebSearch: "Böttcher-Wenzel" mathoverflow q-deformed OR "one parameter" OR "anticommutator" traceless bound. No MO
    thread.
16. WebSearch: Markovich proof "one-parameter" Böttcher-Wenzel inequality Lean 2026. No paper.
17. Local recompilation of the Lean proof (`lake env lean` against the local Mathlib, Lean v4.24.0): **denied by the
    session permission system; not done.**

Not accessible / not done: Google Scholar (no API; covered only through general web search), ResearchGate (not
reachable), blogs (Tao/Kalai/etc.: no hits in general search).

## SOURCES CHECKED

- arXiv:2208.10005v1: source; statement verbatim above.
- lefttosolve.com/p/arxiv-2208.10005: problem marked proved in Lean (2026-12-03), human statement review pending.
- github.com/lefttosolve2/open-math-agents PR #141891 + CI log: kernel accepted, standard axioms only.
  `proofs/arxiv-2208.10005.lean`: complete proof of the exact statement; no sorry or unsafe constructs.
- PR #88346: the Lean statement (faithful; checked by us).
- Zenodo 21675641 / 21693829 / 21718514 / 21781586 (Nicolas): partial results listed above. The 3x3 paper's concluding
  remarks still treat the general case as open (Aug 2026), so they predate the proof.
- Zenodo 21781671 (Nicolas, weighted BW rank-one): a different conjecture (Mayumi et al.); not relevant to f.
- Zenodo 24736702 (Patil-Gemini-Claude): refutes the sister conjecture (2202.11520 Conj. 1); cites 2208.10005 only as
  related.
- arXiv 2608.03897 (Nobori), 2609.23520 (Shi-Zhang), 2611.28196 (Suzuki), 2610.11800, 2610.08980, 2403.04199: no
  content on f(A,B;q).
- OpenAlex / Semantic Scholar / zbMATH citer lists: no proof indexed. This is why the triage missed it.

## NOTES

- Ledger action suggested: CANDIDATE -> ALREADY_SOLVED (proved; Lean-kernel-verified AI proof on Left to Solve,
  2026-12-03; partial results by Nicolas, Zenodo, Jul-Aug 2026). Do not attack.
- Scores: **N = 2** (one LAA paper, cited ~8 times, conjecture only in that paper), **T = 0** (already settled).
  The only residual Mitty work of value would be an independent kernel recheck of the 2067-line Lean file, plus perhaps
  a human-readable account of the Phi reformulation. Neither is "the problem".
- Statement drift: none. The scout or triage statement matches the source. Note one convention: the source's
  [A,B]_q = AB - qBA gives [B,A]_q = BA - qAB, and both Nicolas and the Lean statement use exactly this.
- AI-assisted: yes, the proof is AI-authored (Claude Opus 5.5 under claude-code, operated by tmarkovich). The claim
  "held up" in the sense that the Lean kernel accepted it in the platform's CI. No human mathematician has reviewed it
  yet, as far as we can see.

---

## APPENDIX: triage report (standard tier, 2026-12-10), kept verbatim, superseded by the heavy pass above

### (triage) Literature check: q-deformed-bw-f-function-cq

Date of check: 2026-12-10 (lit-checker, TRIAGE pass, ORCHESTRATOR s3/s7)

```
VERDICT: OPEN-CANDIDATE (needs heavy novelty pass). Confidence med. Nothing found that settles the conjecture
         f(A,B;q) <= c(q)||A||^2||B||^2 for general A,B; no counterexample; Suzuki arXiv:2611.28196 does NOT
         cover it (no q-deformation, no mention of 2208.10005). Honest caveat: a 2 Dec 2026 AI-assisted
         refutation of the SISTER conjecture (traceless ||AB-qBA||^2 <= (1+q^2)...) shows these q-deformed
         numerics-only conjectures can fail by <1% margins invisible to n<=10 numerics, so a hidden counterexample
         for f at larger n is a real possibility (our own n=3 search found none).
```

#### (triage) CITATION(S)
- Source: arXiv:2208.10005 (Chruscinski-Kimura-Ohno-Singal, LAA 656 (2023) 158-166).
- Related, same group: arXiv:2202.11520 (traceless conj. now refuted: Patil-Gemini-Claude, Zenodo 10.5281/zenodo.24736702).
- Not applicable: Suzuki arXiv:2611.28196 (weighted BW, Ky Fan form; proves Mayumi et al. conjectures, no q).

#### (triage) WHAT REMAINS OPEN
General A,B in M_n(C), n>=3, every q in R except q=1 (BW) and q=-1: is sup f/(||A||^2||B||^2) = c(q)?

#### (triage) BEST KNOWN BOUNDS / PARTIAL RESULTS
Proved for n=2 and for A normal (source). Numerics n<=15 (authors); lit-checker n=3 BFGS (7 values of q): max ratio
0.999999998, i.e. the bound is attained and not exceeded. The extremisers in the source are the n=2 ones (embedded).

#### (triage) QUERIES RUN (all 2026-12-10)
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

#### (triage) SOURCES CHECKED
arXiv:2208.10005 (source), 2202.11520, 2608.03897 (Nobori, does not mention f), 2611.28196, 2609.23520, Zenodo
24736702 (refutes sister conjecture; does not mention f beyond citing 2208.10005 as related), OpenAlex/S2 citer lists.

#### (triage) NOTES
- Techniques: Suzuki/Shikunov reduce to PSD of a 4x4 Hermitian matrix via Audenaert's variance identity; f(A,B;q) is
  the real part of <[B,A],[B,A]_q>, so Audenaert-type reduction is plausible but not done in any found paper.
- Risk of being solved or refuted soon: HIGH (active area, AI-assisted attacks on this very family within 2 weeks).
- Statement is as in the source (A,B complex, q real, Frobenius); scout record matches.
