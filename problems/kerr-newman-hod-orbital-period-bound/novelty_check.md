# Novelty check (ORCHESTRATOR 6.2): kerr-newman-hod-orbital-period-bound

Date: 2026-12-05 (lit-checker, novelty mode). Builds on lit_check.md (2026-12-04); queries from that check are not repeated here.

Claims checked (from attempts/solverB.md; theorem statements and method summary only, the proof was not verified here):
- (A) For KN, a^2+Q^2 <= M^2, r > r_+ (the proof uses only r > M), every positive root T of Peng eq. (4) satisfies T >= 2 pi (r+M) > 4 pi M. Equality in the first inequality holds iff a = M, Q = 0.
  Method: write x = T/2pi and P(x) = r^2(x^2 - r^2 - a^2) - g(x-a)^2 with g = 2Mr - Q^2. Then P = P_e - e(x-a)^2, where e = M^2 - a^2 - Q^2. This reduces to extremal charge. Next, P_e(r+M) = -b^2(...) <= 0 with b = M - a, combined with a sign/convexity case split.
- (B) T_min/M is strictly decreasing in |Q|/M and in a/M.
  Method: the minimiser r* stays admissible when Q^2 or a increases. P increases at the old minimum value x*, so the IVT gives a smaller root. For a there is an extra estimate at r*: the light-ring relation y = r^2/sqrt(Mr - Q^2) together with AM-GM g/sqrt(s) >= 2M.

```
VERDICT (A): NEW (confidence medium). No prior analytic KN proof of T >= 4 pi M was found, and no pointwise bound
             T(r) >= 2 pi (r+M) (equivalently, turning-point impact parameter b(r) >= r + M, or
             Omega(r) <= 1/(r+M)) was found for Kerr or KN.
VERDICT (B): NEW as a rigorous analytic statement (confidence medium-low). The qualitative facts are KNOWN
             NUMERICALLY / FOLKLORE, and the write-up must say so:
             - |Q| part: Hsiao-Lee-Lin (arXiv:1910.04372, PRD 2020), Hsieh-Lee-Lin (2101.09008) and
               Wang-Lee-Lin (2208.11906) all state, from plots, that the equatorial critical impact parameter
               |b_sc| decreases as Q increases, for direct and retrograde orbits.
             - a part: Q = 0 is analytic in Hod 2011 (1201.0068, closed form eq. 32, "T_min monotonically
               decreases as a/M increases"). For KN in general it is numerical only (2505.23000v2 Fig. 2;
               Peng EPJC 2025).
             The |Q| part is close to an easy observation: P is affine in Q^2, so T(r) decreases pointwise in
             Q^2 at fixed r, the admissible r-range grows, and so the minimum decreases. A referee would likely
             regard it as elementary. The a part needs the light-ring estimate and is somewhat less trivial.
             Not KNOWN in the sense of a published proof.
```

## PRIOR WORK TO CREDIT
- Hod, PRD 84 (2011) 104024, arXiv:1201.0068. Source of the conjecture. Kerr case. Eqs. (29)-(30): T(r)/2pi equals the
  turning-point impact parameter b(r), and T_min corresponds to the null circular geodesic.
- Gallo-Villanueva, arXiv:1509.07379. For general stationary axisymmetric metrics, the critical points of T(r) are the
  circular null geodesics. They state the conjecture is unproven and give a non-KN counterexample.
- Hsiao-Lee-Lin, arXiv:1910.04372. KN light-ring relation b_sc = a + r_sc^2/sqrt(M r_sc - Q^2), which is the same as
  solver B's (I8) relation y = r^2/sqrt(s). Numerical decrease of |b_sc| in Q.
- Wang-Lee-Lin 2208.11906 and Hsieh-Lee-Lin 2101.09008. These repeat the numerical Q-monotonicity and give a
  "repulsive charge" heuristic.
- Peng, EPJC 85 (2025) 1113 / arXiv:2503.21218 (numerical KN lower bound). Liu-Peng-Huang-Yang, arXiv:2505.23000v2 /
  NPB 2026 (analytic upper bound 6 sqrt3 pi M; numerical 2D scan of the lower bound and of monotonicity).
- Feng-Lu, arXiv:1911.12368. Kerr-type size measures (horizon/photon-sphere/shadow areas) are monotone in spin
  "by numerical plots"; they write "We do not have a clever analytical way to demonstrate this". These are different
  quantities from b_pro, so not prior art for (B). It does show the analytic-monotonicity question is not settled in
  the shadow literature.

## RISKS / CAVEATS
- Literature contamination: Peng-Liu 2610.40843 (Oct 2026), line 51, calls the KN 4 pi M bound "a theorem", citing
  Peng EPJC 2025. That paper is numerical by its own abstract. The EPJC full text is still unread (paywalled; see
  lit_check.md). Residual risk: the EPJC version contains an analytic argument. Its abstract ("numerically
  demonstrate ... do not constitute a universal proof") argues strongly against this.
- The pointwise bound (A) is a natural, elementary inequality: b(r) >= r + M, with equality only at extremal Kerr. It
  could sit unnoticed in old lensing or near-horizon literature (e.g. Bardeen-Press-Teukolsky 1972, Chandrasekhar's
  book). These were not searched page by page. Targeted searches for "r+M", "1/(r+M)" and "b >= 2M" found nothing.
- Google Scholar was not queried directly (no API access). zbMATH is not relevant for this physics topic.
- No AI-assisted claims on this problem were found.

## QUERIES RUN (all 2026-12-05)
1. WebSearch (extended): Kerr-Newman equatorial photon orbit critical impact parameter monotonically decreasing charge spin analytic proof
2. WebSearch (standard): light ring angular velocity bound "1/(r+M)" OR "r+M" Kerr-Newman orbital period lower bound proof
3. WebSearch (extended): Hod conjecture 4πM orbital period Kerr-Newman analytic proof 2026
4. WebSearch (standard): Hod upper bound angular velocity black hole null circular geodesic light ring universal bound
5. WebSearch (standard): Kerr-Newman shadow size decreases monotonically with charge and spin proof inequality impact parameter photon region
6. INSPIRE API, refersto:recid (forward citations, full lists reviewed): 1201.0068 (82), 2503.21218 (2), 2505.23000 (3),
   1910.04372 (37), 1509.07379 (36), 1911.12368 (60). New since 2026-12-04: none relevant. 2611.15405 (maximal force)
   and 2605.26829 (MSS chaos bound) were downloaded and grepped; neither has a KN period bound.
7. arXiv API (export.arxiv.org over https): abs:"orbital period" AND abs:"lower bound" AND abs:"black hole" (8 hits, all
   known or irrelevant); abs:"Kerr-Newman" AND abs:"impact parameter" AND abs:"charge" (11 hits; none on monotonicity
   proofs). An earlier attempt over http returned empty (connectivity); it was rerun over https.
8. WebSearch (standard): "Kerr-Newman" prograde photon orbit impact parameter "2M" lower bound extremal Kerr minimum shadow edge
9. WebSearch (standard): AI proves Hod orbital period conjecture Kerr-Newman black hole "4πM" GPT OR Gemini OR Claude OR AlphaEvolve
10. pdftotext + grep (monoton|decreas|r+M|lower bound|4πM|theorem): 1911.12368, 2512.20802, 2611.15405, 2411.00458,
    2208.11906, 2605.26829, 2101.09008, 2602.04502, 1201.0068, 2610.40843

## SOURCES CHECKED
- arXiv:1201.0068 (Hod). Kerr: T/2pi = b, and T_min is monotone in a via closed form. No pointwise r+M bound.
- arXiv:1910.04372 (Hsiao-Lee-Lin). Light-ring relation for b_sc. Q-decrease numerical only. No 2M or r+M bound.
- arXiv:2208.11906 (Wang-Lee-Lin). Repeats numerical Q-decrease of |b_sc| and r_sc (lines 930-945, 2925-2940).
- arXiv:2101.09008 (Hsieh-Lee-Lin). Strong lensing; ratio decreases with Q, numerical.
- arXiv:1911.12368 (Feng-Lu). Kerr-type size measures monotone in spin "by numerical plots"; no analytic proof.
- arXiv:2512.20802 (Qiao-Li-Xie-Guo, light rings, axisymmetric). Topological/geometric; no period or b bounds.
- arXiv:2411.00458 (Chen-Hsieh-Lee, extremal KN null geodesics). No bound of this type.
- arXiv:2602.04502 (Cederbaum-Mosani). Topology of the KN trapped photon region; not relevant.
- arXiv:2610.40843 (Peng-Liu). Static only; mis-cites KN 4 pi M as a "theorem".
- arXiv:2611.15405 (Guha, maximal force), arXiv:2605.26829 (MSS bound). Cite Hod 2011; nothing on a KN period proof.
- arXiv:2505.23000v2. Already read in lit_check: KN lower bound and monotonicity are numerical (Fig. 2).
- arXiv:2610.02900, 2606.29418, 1503.01973 (search hits). Extremal/near-extremal Kerr(-Newman) prograde orbit formulas;
  no bound of type (A) or (B) (search snippets only, PDFs not read).
- arXiv:2003.14349, 2411.08486, 2508.13341 (search hits). Numerical KN shadow shrinks with Q and a; no proofs (snippets only).
