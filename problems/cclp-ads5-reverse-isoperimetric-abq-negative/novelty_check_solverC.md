# Novelty re-check (method mode): cclp-ads5-reverse-isoperimetric-abq-negative

Date: 2026-12-10 (lit-checker, ORCHESTRATOR §6.2, heavy tier)
Claim checked: attempts/solverC.md. It is a sign-independent proof of R >= 1 for D=5 CCLP. It uses the three-term
split W = T1 + T2 + T3, the product identity T1 T2 T3 = rp^2 Xa^2 Xb^2 (N^4 + D) with D >= 0, and AM-GM. The only
hypotheses are Xa, Xb >= 0.

```
VERDICT: NEW (confidence medium). The search found no publication, preprint, review or code that proves R >= 1
         for CCLP with abq < 0, or for all signs of abq. It also found no published three-term AM-GM
         decomposition of the CCLP (or the D=5 Kerr-AdS) volume numerator. CGKP's own abq >= 0 proof was never
         published, so I cannot rule out that their unpublished argument was this one. That is unlikely: if it
         were, the sign restriction would have been unnecessary, and they reported abq < 0 as numerical only.
         Their PUBLISHED Kerr-AdS argument (Sec. 4.2.1) is a different AM-GM, so the solver's result is not
         a direct corollary of anything printed.
```

## Key question 1: what was CGKP's abq >= 0 proof?

I read the full LaTeX source of arXiv:1012.2888 (e-print, file Enthalpy12.tex, dated 2011-04-20, final arXiv version).
- Sec. 4.2.3 ("Charged rotating black holes") gives only this sentence: "we have constructed an analytical proof that
  R >= 1 in the case that the product abq is non-negative. Numerical investigations indicate that R >= 1 also if abq
  is negative." There is no derivation, no sketch and no appendix for it. The only appendix (App. A) is Killing
  potentials for D=4,5 Kerr-AdS and has nothing on the inequality. **The abq >= 0 proof is unpublished and cannot
  be recovered from the paper.**
- The published Kerr-AdS proof (Sec. 4.2.1, odd D = 2N+1) works as follows. Set z = (1+g^2 r+^2)/r+^2 · sum_i a_i^2/Xi_i
  and write R^{D-1} = (1 + z/(D-2)) [prod_i (r+^2+a_i^2)/(r+^2 Xi_i)]^{-1/(D-2)}. Apply AM-GM to the N = (D-1)/2
  factors (r+^2+a_i^2)/(r+^2 Xi_i), which is a TWO-term AM-GM for D=5. This gives R^{D-1} >= F(z) =
  (1+z/(D-2))(1+2z/(D-1))^{-(D-1)/(2(D-2))}. Finally, F(0)=1 and F is monotone increasing.
  This is structurally different from solverC's argument. SolverC applies a THREE-term AM-GM directly to the volume
  numerator, with pieces (r+^2+a^2)Xb, (r+^2+b^2)Xa and r+^2 XaXb at q=0, and needs no monotonicity step.
  SolverC's remark "modelled on the CGKP Kerr-AdS AM-GM argument" is therefore loose. At q = 0 the three-term split is
  an alternative proof of Kerr-AdS5 RII, not CGKP's proof.
- Inference, not evidence: CGKP's unpublished argument probably used abq >= 0 in an essential way. One possibility is
  the term-by-term monotonicity that is visible in W: the abq term of W is +2abq[(r+^2+a^2)Xb + (r+^2+b^2)Xa], which is
  nonnegative only when abq >= 0. Had they found the completed-square identity I2, there would have been no reason
  to state a sign restriction and to call abq < 0 "numerical". This cannot be verified.

## Key question 2: has anyone proved abq < 0 or all signs since?

I found no such proof. Details:
- Semantic Scholar forward citations of 1012.2888: 723 records, retrieved 2026-12-10 (the API worked this time; on
  2026-12-05 it returned 429). I grepped the titles for isoperim/super-entropic/five/5D/AdS5/gauged/Chong/volume/inequal/
  bound/counterex/violat/minimal supergravity and read about 110 matching titles. None proves CCLP RII. New since the
  2026-12-05 check:
  2612.12275 (equal-rotating four-charge AdS5, STU-W^2U): PDF text has 0 occurrences of "isoperimetric".
  2611.13074 (four-charge rotating AdS, gauged STU): 0 occurrences.
- Amo-Frassino-Hennigar 2307.03011 (main text + Supplement): for D = 5 CCLP "it is not possible to proceed analytically
  and we resort to numerical exploration". The Supplement proves Conjectures 2-1/2-2 only for Kerr-AdS. No CCLP proof.
- Kubiznak-Mann-Teo review 1608.06147: "The proof of this conjecture remains an interesting open question". It
  says nothing specific about CCLP abq.
- Altamirano-Kubiznak-Mann-Sherkatghanad 1401.2586 (review on rotating BH/black rings): no CCLP RII proof, and abq does
  not appear.
- Goldstein-Jejjala-Nampuri 2612.00142 (S6): "does not establish the RII in other regimes of the five-dimensional
  rotating solutions". Its only D=5 statement is the small-rotation expansion R^12 = 1 + 2 e5^2 eps^2 + O(eps^4).
- arXiv API (2026-12-10), all:"reverse isoperimetric" sorted by date: nothing new after 2612.00142 (30 Nov 2026).
  The other recent hits are convex-geometry papers. all:isoperimetric AND all:supergravity: nothing new.
- 2504.17941, 2209.09031, 1502.06755, 2402.15531, 2512.01916 (CCLP thermodynamics and volume papers): no RII proof
  (0 or 1 incidental "isoperimetric" hits).
- Kumar 2508.13235 / 2606.28427: Einstein gravity / conditional. They do not treat CCLP (unchanged from lit_check.md).
- GitHub code search: "reverse isoperimetric" and "abq isoperimetric". The hits were convex-geometry Lean
  (google-deepmind/formal-papers), Obsidian notes and kevin-goldstein/isoperimetric-counterexample (GJN's D=7 repo;
  contents NOT accessible, HTTP 403 in this session). Nothing on a CCLP proof was found.
- Web searches (below): no AI-assisted claims of a CCLP RII proof and no Lean formalization of it.

## Key question 3: is the three-term AM-GM known for Kerr-AdS5, making CCLP an easy corollary?

I found no evidence that it is known. CGKP's printed Kerr-AdS proof uses a different AM-GM (two factors plus monotone
F(z)). The AFH Supplement proves different (intermediate RRII) inequalities for Kerr-AdS. Even if the q=0 three-term
split were folklore, the CCLP extension is not immediate: it needs the completed-square pieces
x2 = rp^2(rp^2+a^2)^2 + (b(rp^2+a^2)+aq)^2 and y2, and above all the identity
(rp^2+a^2)(rp^2+b^2) x2 y2 = N^4 + q^2[rp^2(a^2+b^2)N^2 + rp^4 a^2 b^2 q^2]. That is a short but non-obvious step.
Honest assessment: the argument is elementary (one page). Novelty means "not in the literature", not "deep".

I re-checked the identities independently with sympy (scratch script, not committed). W - T1 - T2 - T3 = 0 and
(rp^2+a^2)(rp^2+b^2) x2 y2 - N^4 - D = 0 both expand to 0. With V = pi^2 W/(6 Xa^2 Xb^2 rp^2) and
A = 2 pi^2 N/(Xa Xb rp), (2V/pi^2)^3 >= (A/(2pi^2))^4 is equivalent to W^3 >= 27 rp^2 N^4 Xa^2 Xb^2, as the
solver states. The V formula's abq-term sign matches CGKP's Theta (source eq. after (3.37)): CGKP's bracket
[2r+^2 + a^2 + b^2 - g^2(r+^2(a^2+b^2) + 2a^2b^2)] is minus the statement's bracket.

## QUERIES RUN (all 2026-12-10)
1. arXiv e-print download: https://arxiv.org/e-print/1012.2888 (full LaTeX; read Sec. 3.3, 4.2, 4.2.1, 4.2.3, App. A list).
2. Semantic Scholar API: /paper/arXiv:1012.2888/citations?limit=1000 (723 records; title grep as above).
3. INSPIRE API refersto:recid:881245, recent: BLOCKED (proxy 403). Not accessed this time; lit_check.md used it on 12-05.
4. arXiv PDFs + pdftotext + grep "isoperimetric"/"abq"/"proof"/"analytic": 2612.12275, 2611.13074, 1401.2586, 1608.06147,
   2307.03011, 2402.15531, 2512.01916, 2504.17941, 2209.09031, 1502.06755, 1106.6260, 2612.00142.
5. arXiv API: all:"reverse isoperimetric" sorted by submittedDate desc (15).
6. arXiv API: all:isoperimetric AND all:supergravity sorted by date (15).
7. arXiv API: id_list=1712.01764 (area-J-Q inequalities in 5D minimal sugra; MOTS bounds, not RII).
8. WebSearch (extended): reverse isoperimetric inequality proof five-dimensional gauged supergravity charged rotating black
   hole Chong Cvetic Lu Pope analytic.
9. WebSearch: "reverse isoperimetric" "abq" negative five-dimensional gauged supergravity proof.
10. WebSearch: reverse isoperimetric inequality CCLP black hole AI proof Lean github 2026.
11. WebSearch: "reverse isoperimetric inequality" proof "minimal gauged supergravity" rotating charged arbitrary charge sign.
12. WebSearch: Kerr-AdS five dimensions thermodynamic volume reverse isoperimetric inequality arithmetic-geometric mean proof
    charged rotating generalization.
13. gh search code "reverse isoperimetric"; gh search repos "reverse isoperimetric black hole"; gh search code "abq" "isoperimetric".
14. gh api kevin-goldstein/isoperimetric-counterexample: BLOCKED (403, repo not enabled for session).
Not done: Google Scholar (no API access), zbMATH (physics topic poorly indexed; lit_check.md found nothing there on
12-05), the PRD published version (not fetched; arXiv v-final of Apr 2011 assumed equal for Sec. 4.2.3).

## SOURCES CHECKED
- arXiv:1012.2888 (CGKP), full source: abq >= 0 proof stated, not given. Kerr-AdS proof = 2-factor AM-GM + monotone F(z).
- arXiv:2307.03011 (AFH): CCLP analytically intractable for them; numerics only; Kerr-AdS-only proofs in Supplement.
- arXiv:1608.06147 (KMT review): RII proof open in general; no CCLP proof.
- arXiv:1401.2586 (AKMS review): no CCLP RII proof.
- arXiv:2612.00142 (GJN): D=5 rotating regimes explicitly not settled.
- arXiv:2612.12275, 2611.13074: newest AdS5 multi-charge thermodynamics; no RII content.
- arXiv:2504.17941, 2209.09031, 1502.06755, 2402.15531, 2512.01916, 1106.6260: no RII proof for CCLP.
- arXiv:1712.01764: MOTS area inequalities in 5D minimal sugra; unrelated to thermodynamic volume.
- arXiv:2508.13235, 2606.28427 (Kumar): Einstein gravity / conditional; not CCLP.
- Semantic Scholar citation list of 1012.2888 (723): no title indicating a CCLP RII proof.
- GitHub code search: nothing relevant. GJN repo inaccessible.

## NOTES
- Scope of the solver's claim: it proves the polynomial inequality W^3 >= 27 rp^2 N^4 Xa^2 Xb^2 for all real parameters
  with Xa, Xb >= 0. That is strictly more than the frozen target, and it also covers CGKP's unpublished abq >= 0 case
  and g = 0. A side consequence is W >= 0, i.e. V >= 0, automatically.
- To claim the physical RII you need N > 0 (A > 0) for R to be defined. That is a hypothesis, not something the
  identity provides. For the frozen polynomial target this does not matter.
- Write-up caution: present it as "first published proof for abq < 0 (and a uniform proof for all signs)". Do not
  claim it supersedes a known abq >= 0 proof, because that proof was never published. Also state clearly that the
  q = 0 specialisation is a different, three-term AM-GM proof of CGKP's Kerr-AdS5 result.
- The remaining risk to novelty is the unpublished CGKP argument and non-indexed sources (theses, talks). The
  confidence is medium, not high, for that reason only. The forward-citation trace (Semantic Scholar, 723) was done.
