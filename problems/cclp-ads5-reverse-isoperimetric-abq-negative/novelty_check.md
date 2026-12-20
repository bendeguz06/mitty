# Novelty re-check (ORCHESTRATOR 6.2, pass "recheck", METHOD mode): cclp-ads5-reverse-isoperimetric-abq-negative
Date: 2026-12-11. Checker: lit-checker subagent.

## Claims under test (from probe.md, "Argument / sketch")
(C1) Result: for the D = 5 CCLP black hole (minimal gauged sugra), R >= 1 for all signs of abq and all g >= 0, given
     only Xa = 1 - a^2 g^2 > 0, Xb > 0 and N = (r+^2+a^2)(r+^2+b^2) + abq > 0. Equality iff a = b = 0.
(C2) Method: write 2V/pi^2 = W/(3 Xa^2 Xb^2) with W = u + v + w,
     u = alpha beta Xa Xb, v = Xb [alpha^2 + (alpha b + a q)^2], w = Xa [beta^2 + (beta a + b q)^2]  (r+ = 1),
     then AM-GM (u+v+w)^3 >= 27uvw, then the identity
     alpha beta Xq Yq - N^4 = q^2 [(a^2+b^2) N^2 + a^2 b^2 q^2].

```
VERDICT: NOVEL (confidence med-high; reported as "med" on the high|med|low scale)
```
No published or posted source contains (C1) for abq < 0, the decomposition W = u + v + w, the identity in (C2), or
any written proof for CCLP with g > 0 (any sign of abq). The only prior item is CGKP's 2011 sentence that they
"have constructed an analytical proof that R >= 1 in the case that the product abq is non-negative". That proof
was never published. Their phrasing, which splits on the sign of abq, suggests their argument differs from (C2), which
does not use the sign. Credit CGKP for the abq >= 0 claim (and the g = 0 "explicit verification"), and present the
result as the first written proof covering all signs. Confidence is not "high" for two reasons: Google Scholar
could not be queried, and a short elementary argument like this one could sit unindexed in a thesis or a non-arXiv
journal. INSPIRE full-text search, which does cover theses, found nothing.

Sanity check I ran myself (sympy, exact, 2026-12-11): W - (u+v+w) = 0; alpha beta Xq Yq - N^4 - q^2[sN^2 + Pq^2] = 0;
(2V/pi^2)|_{r+=1} - W/(3Xa^2Xb^2) = 0, using the V printed in statement.md. All three are identically zero.
Script: /tmp/claude-1000/s/685325944797/scratchpad/check.py (scratch, not kept).

## CITATION(S)
- Cvetic, Gibbons, Kubiznak, Pope, arXiv:1012.2888 (PRD 84, 024037). Sec. 4.2.3 (re-read 2026-12-11): abq >= 0
  "analytical proof", not presented; abq < 0 numerical only; g = 0 "verified explicitly ... we shall not present
  them here". Sec. 4.2.1 (Kerr-AdS, odd D, eqs. 4.9-4.11) uses AM-GM on the AREA product prod (r+^2+a_i^2)/Xi_i,
  then a one-variable monotonicity F(z) >= F(0) = 1. That is a different grouping from (C2): (C2) applies AM-GM to
  a three-term split of the VOLUME numerator. At q = 0, (C2) gives a second, one-line proof of the Kerr-AdS5 case.
- Amo, Frassino, Hennigar, arXiv:2307.03011 (PRL 2023): CCLP is treated numerically only (about 1e5 random sets,
  Supplement E). Line 71: "no general mathematical proof ... except for a few specific cases".
- Goldstein, Jejjala, Nampuri, arXiv:2612.00142 (30 Nov 2026), Supplement "Comparison with five-dimensional
  solutions": "does not establish the RII in other regimes of the five-dimensional rotating solutions". Their
  leading term R^12 = 1 + 2 e5^2 eps^2 + O(eps^4) matches the (C2) lower bound at leading order.

## Question 2: is it an easy corollary of a known theorem?
No. Every general result found either excludes CCLP or is conditional:
- Kumar, arXiv:2508.13235 (v4): Einstein gravity only; the charged extension is static Einstein-Maxwell. It does not
  cover Maxwell-Chern-Simons or rotating charged solutions.
- Kumar, arXiv:2606.28427 (v2): conditional on a boundary Hessian assumption; no CCLP computation.
- Feng-Lu, arXiv:1701.05204: RII follows from the NEC for STATIC AdS black holes only (abstract and Sec. 6).
- Bakhtiarizadeh, arXiv:2512.07825 (v4): proposes 4 pi J^2/(3MV) < 1, with RRII + RTI => RII. Treats D = 4 Kerr-AdS,
  C-metric and pairwise-equal-charge D = 4 sugra (its ref. [38] is the D = 4 Chong-Cvetic-Lu-Pope solution, not
  5D CCLP). Neither ingredient is proved for 5D CCLP.
- AFH RRII (2307.03011) would imply RII, but for CCLP it is numerical only.
- Structural obstruction: the RII is FALSE in D = 7 gauged sugra with compact horizons (2612.00142). So no general
  "all gauged-supergravity black holes" theorem can exist, and a CCLP proof has to be family-specific.

## WHAT REMAINS OPEN (if the claim verifies)
Nothing in the stated D = 5 CCLP target. Adjacent cases still open in the literature: U(1)^3 gauged sugra 5D
(Wu, PLB 707 (2012), cited as ref. [9] in 2612.00142), the D = 4 two-charge rotating sugra black hole with
g != 0 (CGKP: numerical only), the AFH RRII for CCLP, and the GJN-type question for the new four-charge 5D solutions
(2611.13074, 2612.12275). None of these have published RII proofs.

## BEST KNOWN BOUNDS/PARTIAL RESULTS (prior to the lab's claim)
- q = 0 (Kerr-AdS5): proved, CGKP 2011 Sec. 4.2.1.
- abq >= 0, g > 0: analytic proof claimed, unpublished (CGKP 2011).
- g = 0, all signs: "verified explicitly", unpublished (CGKP 2011).
- Static charged sugra black holes (all D <= 7 in CGKP): proved, CGKP Sec. 4.2.2 (AM-GM on 1/(r+ + q_i)).
- Numerics: CGKP; AFH 2023 (about 1e5 sets for RRII); earlier Mitty lit-check (5.6e5 points). No violations.
- Perturbative: GJN 2026, R^12 = 1 + 2 e5^2 eps^2 + O(eps^4).

## QUERIES RUN (all 2026-12-11)
1. INSPIRE API: refersto:recid:881245 (= 1012.2888), size 1000, sorted most recent. 791 records. Grepped titles for
   isoperim|super-entrop|entropy inequal/bound|reverse|five-dim|5D|AdS5|gauged|supergrav|CCLP|Chong|minimal.
   New since the 2026-12-05 check: 2612.14737, 2612.12275 (both irrelevant, see below).
2. INSPIRE full-text queries:
   a. refersto:recid:881245 and fulltext:"abq" (11 hits)
   b. refersto:recid:881245 and fulltext:"isoperimetric" and fulltext:"minimal gauged supergravity" (12 hits)
   c. fulltext:"reverse isoperimetric" and fulltext:"abq" (5 hits)
   d. refersto:recid:881245 and fulltext:"isoperimetric" and fulltext:"Chong" (24 hits)
   Every hit was triaged by title. Unfamiliar hits were opened (see SOURCES).
3. Semantic Scholar API: /paper/arXiv:1012.2888/citations (723 records returned). Grepped titles with the same regex.
   No new relevant hit beyond INSPIRE's.
4. arXiv API: all:isoperimetric AND (cat:hep-th OR cat:gr-qc), by date, 25 newest (through 2026-12-10).
5. arXiv API: abs:"thermodynamic volume" AND abs:supergravity, by date (8 hits).
6. arXiv API: abs:"super-entropic" OR abs:superentropic, by date (15 newest).
7. zbMATH Open API: "reverse isoperimetric black hole" (10 hits, all known; nothing on CCLP).
8. WebSearch (extended): reverse isoperimetric inequality charged rotating AdS5 black hole gauged supergravity proof analytic.
9. WebSearch (standard): "reverse isoperimetric" "minimal gauged supergravity" five-dimensional rotating charged black hole proof abq.
10. WebSearch (standard): "thermodynamic volume" Chong Cvetic Lu Pope black hole "isoperimetric" sum of squares OR "AM-GM" OR "arithmetic-geometric" 2025 OR 2026.
11. WebSearch (extended): arXiv 2026 proof reverse isoperimetric inequality rotating charged AdS black holes supergravity all parameters.
12. WebSearch (standard): Amo "reverse isoperimetric inequality" review introduction proof rotating charged five-dimensional supergravity.
13. WebSearch (standard): Hennigar thesis "reverse isoperimetric" "five-dimensional" "gauged supergravity" charged rotating numerical abq negative.
14. WebSearch (standard): Lean Zulip OR "AI" solves "reverse isoperimetric" black hole conjecture 2026. No relevant hit.
    The Zulip hit is a GPT-5.2 physics thread about a different problem.
15. PDF download + pdftotext + grep (isoperim|abq|AM-GM|arithmetic|proof|Chong|CCLP): 1012.2888, 2307.03011, 1608.06147,
    1701.05204, 2612.00142, 2612.12275, 2611.41150, 2611.13074, 2612.14737, 1502.06755, 2209.09031, 1604.05705,
    2402.15531, 2504.17941, 1809.03471, 2606.30507, 2606.28427, 2609.14108, 1301.5926, 2512.07825, 2508.13235,
    2407.04002, 1605.00764, 2508.01830, 1912.07637, 1710.10011, 1512.07597, 1201.2340, 2611.20328, 2608.21518.
16. INSPIRE embedded full text: Hennigar PhD thesis (Waterloo 2018) and Sinamuli Musema PhD thesis (Waterloo 2018),
    grepped for abq near isoperim|R>=|negative|super.
17. gh api: kevin-goldstein/isoperimetric-counterexample, contents, commit log and README grep for AdS5/D=5/CCLP.
18. GitHub + Zenodo sweep (script output below).

### github_search.py log (2026-12-11)
Command: `.venv/bin/python scripts/github_search.py --terms "reverse isoperimetric CCLP" --terms "thermodynamic volume AdS5 charged rotating" --terms "reverse isoperimetric supergravity" --terms "isoperimetric ratio black hole" --terms "Chong Cvetic Lu Pope" --arxiv 1012.2888 --names "reverse isoperimetric inequality"`
```
## GitHub sweep (2026-12-11, engine: gh search, limit 10 per query)
- repos/code/issues+PRs/known-repo code/known-repo PRs: reverse isoperimetric CCLP: 0/0/0 (+1 from this lab's own repo, excluded)/0/0
- thermodynamic volume AdS5 charged rotating: 0/0/0/0/0
- reverse isoperimetric supergravity: 0/0/0/0/0
- isoperimetric ratio black hole: 0/0/1/0/0
    refrain1539/arxiv-bot issue #125 (paper-recommendation bot; lists 2612.00142), irrelevant
- Chong Cvetic Lu Pope: 0/0/0/0/0
- "1012.2888": 0/0/0/0/0
- reverse isoperimetric inequality: 1/10/2/0/0
    kevin-goldstein/isoperimetric-counterexample (AdS7 certificates for 2612.00142; nothing on AdS5)
    google-deepmind/formal-papers ReverseIsoperimetric.lean (convex geometry, unrelated)
    others: arXiv-title dumps / unrelated convex-geometry items
Known repos searched: google-deepmind/formal-conjectures, teorth/erdosproblems, lefttosolve2/open-math-agents,
leanprover-community/mathlib4, the-omega-institute/trureturing, Volkopat/math
## Zenodo sweep (2026-12-11)
- all seven queries: 0 relevant hits (only "reverse isoperimetric inequality" -> 1 unrelated Newton-problem record)
```
Nothing was reported NOT SEARCHED.

## SOURCES CHECKED
- arXiv:1012.2888 (CGKP): abq >= 0 proof claimed, not presented. Kerr-AdS proof is AM-GM on area factors (different grouping).
- arXiv:2307.03011 (AFH): CCLP numerical only. "No general mathematical proof".
- arXiv:2612.00142 (GJN): D = 5 left open explicitly. The GitHub repo kevin-goldstein/isoperimetric-counterexample (commits
  2026-11-26..12-02) is AdS7 only.
- arXiv:1608.06147 (Kubiznak-Mann-Teo review): restates the CGKP Kerr-AdS AM-GM proof. "For more complicated black holes
  (3.7) has been confirmed numerically". Nothing on CCLP.
- arXiv:2508.01830 (Mann, "Black hole chemistry: the first 15 years", 2025): no RII proof discussion for CCLP.
- arXiv:2606.30507 (thesis, "The Role of the Volume in BH Thermodynamics", v3 Nov 2026): mentions CCLP only as future
  work and says the isoperimetric inequality is "something I would like to examine further".
- arXiv:2508.13235, 2606.28427 (Kumar): Einstein / conditional. Do not cover CCLP.
- arXiv:1701.05204 (Feng-Lu): static-only NEC proof.
- arXiv:2512.07825 (Bakhtiarizadeh): D = 4 cases only. RTI not proved for 5D CCLP.
- arXiv:2407.04002 (Tavlayan-Tekin): Kerr-AdS / EGB only.
- arXiv:2609.14108 (Mann et al.): ultraspinning (noncompact) 5D sugra superentropic. Not the compact family.
- arXiv:1301.5926 (Dolan et al., de Sitter): CCLP-dS analytic only for single rotation. Says "not able to analytically
  complete" the general case (dS, not AdS).
- arXiv:2612.12275 (8 Dec 2026, four-charge equal-rotating 5D STU-W^2U), 2611.13074, 2611.41150 (four- and eight-charge STU),
  2612.14737, 2611.20328, 2608.21518: no isoperimetric content.
- arXiv:1502.06755, 2209.09031, 2504.17941, 2402.15531 (CCLP thermodynamics papers): no RII proof. 2504.17941 cites
  1301.5926 only.
- arXiv:1809.03471: states "conjecture is not proven" (static dilatonic). 1604.05705: unrelated D = 4 hairy solution.
- arXiv:1512.07597, 1912.07637, 1710.10011, 1201.2340: CCLP or RII mentioned, no proof for CCLP.
- arXiv:1605.00764, INSPIRE 1370602 ("Entropy bound of horizons ...", PLB 2015): entropy product/sum bounds, not the RII.
- Hennigar PhD thesis (Waterloo 2018) and Sinamuli Musema PhD thesis (Waterloo 2018), INSPIRE full text: CCLP appears
  only in superentropic/Kerr-CFT contexts. No RII proof.
- zbMATH Open: 10 RII records, none on CCLP.
- Not accessible: Google Scholar (no API; not queried directly). Semantic Scholar worked this time (723 citations).

## NOTES
- Credit and framing: the abq >= 0 and g = 0 parts of (C1) were CLAIMED by CGKP 2011 without proof. Write "first
  written proof, uniform in the sign of abq", not "new result for abq >= 0". The abq < 0, g > 0 part was only
  numerical before this claim, so it is new.
- Method novelty: AM-GM is the standard tool in this literature (CGKP Kerr-AdS and static multi-charge proofs; KMT
  review). The novel ingredients are (i) the regrouping of the CCLP volume numerator into three manifestly
  nonnegative pieces, with the q-terms completed into squares (alpha b + a q)^2 and (beta a + b q)^2, and (ii) the
  quartic defect identity. Neither appears anywhere I could find. Expect referees to call it elementary. That is no
  objection to novelty.
- Possible extension (from the probe) to U(1)^3 5D sugra: no published proof exists there either (CGKP and later work
  give only numerics), so it is an open adjacent target.
- No new repository outside the known list carried a relevant result. kevin-goldstein/isoperimetric-counterexample is
  relevant to this RII thread (AdS7) and could be added to KNOWN_REPOS for physics-RII problems.
