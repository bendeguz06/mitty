# Literature check: myers-perry-single-spin-thermo-volumetric-inequality

Date: 2026-12-04 (Mitty §3, lit-checker)

```
VERDICT: OPEN-CLAIM-UNREFUTED (confidence: med-high)
```

The failure of the thermo-volumetric inequality for singly-rotating asymptotically flat Myers-Perry (MP)
black holes in D >= 6 at large a/r_+ is not reported anywhere I could reach. The source paper has only v1,
with no erratum or comment. Its single forward citation (INSPIRE) does not discuss this. The paper does
NOT restrict the single-spin claim. It explicitly claims "any spacetime dimension" and lists
"singly-rotating Myers-Perry black holes in D>=5" in its Result 2. One caveat in mitigation: the paper's
own explicit-check lists elsewhere mention only D=5 and equal-spin subsectors. So the "any D" claim
rests on an unspecified numerical scan.

## CITATION(S)

- R.B. Mann, B. Pourhassan, A. Dehghani, "On the Classical, Penrose, and Reverse Isoperimetric
  Inequalities in Black Holes: Insights From AdS to Flat Riemannian Backgrounds", arXiv:2609.14108
  [gr-qc], v1 only (12 Sep 2026). Comments: "15 pages, LaTeX, 1 figure". No journal ref and no DOI
  (arXiv abs page, arXiv API, INSPIRE recid 3203107 with citation_count = 1).
- Only forward citation (INSPIRE refersto:recid:3203107): K. Goldstein, V. Jejjala, S. Nampuri,
  "AdS_7 black holes with arbitrarily small isoperimetric ratio", arXiv:2612.00142 (30 Nov 2026). I
  grepped the full source (letter.tex, supplement.tex). It cites Mann:2026bkz only for the
  instability conjecture and the "no smooth flat limit of superentropic BHs" conjecture (Conjecture 2,
  which it says "requires qualification"). It does not mention the thermo-volumetric inequality,
  Myers-Perry single spin, or D >= 6. Its "intermediate bound" is an AdS refinement of the RII, not
  the thermo-volumetric inequality.

## (3) Exact definitions in the paper (verbatim from the arXiv LaTeX source RII-inequality.tex, v1)

Equation numbers are LaTeX labels. The printed numbers come from the compiled PDF: the main text
refers to `\eqref{IsoInequalities}` as "(48)" (per the HTML/PDF snippet "violation of the
thermo-volumetric inequality (48)"). The labels eq49/eq50 are presumably the printed (49)/(50).

- 𝒜_{D-2}. After `\label{Penrose inequality}`: "where ${\cal A}_{D-2}$ is the volume of a unit
  $(D-2)$-sphere." E is the ADM mass: "(that is the total relativistic energy, $E=M$)".
- Thermodynamic volume (label eq:Vflat-def):
  `V_flat ≡ (∂M/∂P)_{S,J,Q,...}|_{P=0} = -8π G_N (∂M/∂Λ)_{S,J,Q,...}|_{Λ=0}`. Also:
  "In Eqs. (RII_flat)-(IsoInequalities) we use $V$ exclusively for the thermodynamic volume ...
  Equation (IsoInequalities) involves $V$ (not $V'$)."
- PII quotient, label `35`:
  `R_PII ≡ (16πE/((D-2)𝒜_{D-2}))^{1/(D-3)} (𝒜_{D-2}/A)^{1/(D-2)} ≥ 1`.
- Chain, label `IsoInequalities`:
  `(16πE/((D-2)𝒜_{D-2}))^{1/(D-3)} ≥ ((D-1)V/𝒜_{D-2})^{1/(D-1)} ≥ (A/𝒜_{D-2})^{1/(D-2)}`,
  followed by "The left inequality, which includes the mass and thermodynamic volume (the
  thermo-volumetric inequality), is new in black hole physics."
- Single-spin data, labels `eq49` and `eq50`, verbatim:
  "$M = M_{AdS}|_{\Lambda\to0} = \frac{{\cal A}_{D-2}(D-2)}{16\pi}(r_+^2+a^2) r_+^{D-5}$",
  "$V = \frac{\partial M_{(AdS)}}{\partial P}|_{P\to0} = V'[1+\frac{a^2}{(D-2)r_+^2}]$",
  "where $A = {\cal A}_{D-2}(r_+^2+a^2) r_+^{D-4}$ and $V' = \frac{A r_+}{D-1}$ is the naive
  geometric definition of the volume."
- The claim, verbatim (immediately after eq50): "For $D \ge 6$, we observe a violation of the
  thermo-volumetric inequality (IsoInequalities) for rotating vacuum solutions of Myers--Perry type
  with multiple independent rotation parameters, although both the RII and the PII remain valid
  individually. Interestingly, for Myers--Perry black holes with only a single nonzero rotation
  parameter, in any spacetime dimension, we did not find any violation of the thermo-volumetric
  inequality. ... Thus the apparent tension is resolved: violations of the thermo-volumetric
  inequality arise only when multiple angular momenta are simultaneously present, whereas
  single-spin Myers--Perry black holes satisfy all inequalities in Eq. (IsoInequalities)."
- Result 2 (label `ineqchain`): "For asymptotically flat Schwarzschild, Reissner--Nordström, Kerr,
  and Kerr--Newman black holes in $D=4$, and singly-rotating Myers--Perry black holes in $D\ge 5$,
  we find that ${\cal R}_{\rm PII} \ge {\cal R}_{\rm RII} \ge 1$ ... Establishing the
  circumstances in which (ineqchain) holds remains an open problem."
- Physicality domain used by the paper: "For $D\ge6$, we therefore employed numerical checks over the
  physically allowed parameter space (existence of horizon, $M>0$, $T>0$)".

These formulas agree with the CGKP (Cvetič-Gibbons-Kubizňák-Pope 2011, arXiv:1012.2888) singly-spinning
Kerr-AdS volume in the Λ→0 limit: V = r_+A/(D-1)[1 + (1+r_+^2/l^2) a^2/((D-2)r_+^2)].

## Independent recheck of the scout computation (done here, 2026-12-04)

Put x = a^2/r_+^2. With eq49/eq50, 16πM/((D-2)𝒜) = r_+^{D-3}(1+x) and
(D-1)V/𝒜 = r_+^{D-1}(1+x)(1+x/(D-2)). The left inequality is equivalent to
(1+x)^{2/(D-3)} ≥ 1 + x/(D-2). This holds for every x when D=4,5 and fails for large x when D≥6.
A direct numeric evaluation of the paper's formulas at r_+=1, a=10 (.venv python) gives:

| D | LHS | RHS | holds? | threshold x_D | a/r_+ |
|---|-----|-----|--------|---------------|-------|
| 5 | 10.050 | 7.674 | yes | none | none |
| 6 | 4.657 | 4.829 | NO | 53.495 | 7.314 |
| 7 | 3.170 | 3.585 | NO | 15 (exact) | 3.873 |
| 8 | 2.517 | 2.914 | NO | 9.178 | 3.030 |
| 9 | 2.158 | 2.504 | NO | 7 (exact) | 2.646 |
| 10 | 1.933 | 2.230 | NO | 5.881 | 2.425 |
| 11 | 1.781 | 2.036 | NO | 5.204 | 2.281 |

Singly-spinning MP in D≥6 has a regular horizon for every a. In that case
T = ((D-3)r_+^2+(D-5)a^2)/(4π r_+(r_+^2+a^2)) > 0 and M > 0, so these points lie inside the paper's
stated "physically allowed parameter space". The scout's reduction and its D=6 example are correct.

## Answers to the three questions

1. **Later versions, errata or comments.** None. arXiv has v1 only. INSPIRE shows 1 citation
   (2612.00142), which does not touch the single-spin claim. A web search for comments or errata found
   nothing. Semantic Scholar was not reachable (HTTP 429 on every attempt). Google Scholar was not
   reachable (CAPTCHA). The paper does not restrict the single-spin claim. It states it for "any
   spacetime dimension" and "D>=5". Weaker statements appear elsewhere in the paper: line ~604 lists
   explicit checks for "Myers--Perry in D=5 (and in the equal-spin subsectors in higher D)", and
   line ~620 lists "(iii) Myers--Perry black holes in D=5". These are internal inconsistencies, not a
   restriction of the claim.
2. **Known under another name?** I found no evidence. The arXiv full-record search for
   "thermo-volumetric" returns only 2609.14108. Related named inequalities are different statements:
   - "Volumetric Penrose inequality" (Schwartz 2011, arXiv:1107.1407; arXiv:2410.09626). This uses the
     Euclidean or geometric volume in conformally flat 3-manifolds, and the paper itself notes it is
     weaker.
   - The Ida-Nakao isoperimetric conjecture (gr-qc/0204082) concerns the (n-2)-volume of a loop, not
     the thermodynamic volume.
   - Bakhtiarizadeh's 4πJ^2/(3MV) < 1 (arXiv:2512.07825) is AdS-only and a different combination.
   - The RII (CGKP 2011) is the right-hand inequality, which does hold for MP.
   - The ultraspinning/superentropic literature (Hennigar-Kubizňák-Mann 2015 PRL; Hennigar-Kubizňák-
     Mann-Musoke JHEP 2015) concerns AdS a→l limits that violate the RII, not flat single-spin MP
     violating M-vs-V.

   In 1401.2586, Altamirano-Kubizňák-Mann-Sherkatghanad compute the flat MP thermodynamic volume and
   check only the RII. Equivalently, the failure is R_PII < R_RII for singly-spinning MP with D≥6 and
   large a. No source states this.
3. **Exact definitions.** Quoted above.

## WHAT REMAINS OPEN

The correction itself is elementary and checkable in one line. The only "open" content is the precise
validity region, x < x_D, the unique positive root of (1+x)^{2/(D-3)} = 1 + x/(D-2) for D≥6. Also open
is the paper's broader conjecture that R_PII ≥ R_RII holds "more generally", which this disproves for
single spin as well as multi-spin.

## BEST KNOWN BOUNDS / PARTIAL RESULTS

- The RII (R_RII ≥ 1) for all MP follows from CGKP 2011 and is stated in the paper.
- The PII for MP is satisfied.
- The thermo-volumetric inequality is verified analytically by the paper for D=4,5 (Kerr single
  spin).
- The paper says multi-spin MP violations exist for D ≥ 6.

## QUERIES RUN (all on 2026-12-04)

1. arXiv abs page fetch, https://arxiv.org/abs/2609.14108: v1 only, comments "15 pages, LaTeX, 1 figure", no journal ref.
2. arXiv e-print source download, https://arxiv.org/e-print/2609.14108: RII-inequality.tex, grepped and read.
3. WebSearch (standard): `Mann Pourhassan Dehghani "thermo-volumetric inequality" black holes`
4. WebSearch (standard): `"2609.14108"`
5. WebSearch (extended): `thermo-volumetric inequality Myers-Perry ultraspinning violation mass thermodynamic volume`
6. WebSearch (standard): `"Penrose isoperimetric inequality" "reverse isoperimetric" asymptotically flat thermodynamic volume Myers-Perry 2026`
7. WebSearch (standard): `Mann Pourhassan Dehghani isoperimetric inequalities black holes comment erratum single-spin Myers-Perry D≥6 thermo-volumetric fails`
8. WebSearch (standard): `singly spinning Myers-Perry asymptotically flat thermodynamic volume large rotation ADM mass bound "R_PII" OR "Penrose quotient" reverse isoperimetric ratio`
9. WebSearch (standard): `Dias Figueras Monteiro Santos Emparan instability and new phases of higher-dimensional rotating black holes ultraspinning onset a/r_+`
10. INSPIRE API, `/api/arxiv/2609.14108`: recid 3203107, citation_count 1, no DOI or pubinfo.
11. INSPIRE API, `refersto:recid:3203107`: 2612.00142 only.
12. arXiv e-print source of 2612.00142, grepped for thermo-volumetric, Myers, Pourhassan, Dehghani, Penrose, flat, intermediate bound.
13. arXiv API: `all:"thermo-volumetric"`, which returns only 2609.14108.
14. arXiv API: `abs:"thermodynamic volume" AND abs:"Penrose"`, which returns 2609.14108 and 2501.09375 (irrelevant).
15. arXiv API: `abs:"thermodynamic volume" AND abs:"Myers-Perry"`, which returns 2611.31761, 1401.2586 and 1308.5403.
16. arXiv API: `abs:"isoperimetric" AND abs:"Myers"`, which returns 1401.2586 plus irrelevant math papers.
17. arXiv API: `abs:"mass-volume" AND abs:"black hole"`, irrelevant.
18. arXiv API: `abs:"volumetric Penrose"`, which returns 2410.09626 and 1107.1407.
19. arXiv API: `au:Pourhassan AND au:Dehghani`, no follow-up by the authors.
20. arXiv API: `abs:"thermodynamic volume" AND abs:"ultraspinning"`, which returns 2512.07825 and 1401.2586.
21. arXiv API id_list abstracts: 2611.31761, 2512.07825, 1401.2586, 2410.09626.
22. Semantic Scholar API (paper arXiv:2609.14108 citations; keyword search "thermo-volumetric inequality black hole"): **HTTP 429 on all 3 attempts, NOT ACCESSED.**
23. Google Scholar `"thermo-volumetric inequality"`: **CAPTCHA, NOT ACCESSED.**
24. zbMATH Open: not queried. This is a gr-qc/hep-th preprint from 2026 that zbMATH does not index in time to matter.

## SOURCES CHECKED

- https://arxiv.org/abs/2609.14108: v1 only, no erratum or comments. The source TeX contains the claims and definitions quoted above.
- https://arxiv.org/abs/2612.00142 (Goldstein-Jejjala-Nampuri): the only citer. It gives AdS_7 RII counterexamples and qualifies Conjecture 2. It is silent on the thermo-volumetric inequality and single-spin MP.
- https://arxiv.org/abs/1012.2888 (CGKP 2011): this is the RII source, and V for Kerr-AdS is consistent with eq50. It has no M-vs-V inequality.
- https://arxiv.org/abs/1401.2586 (Altamirano et al. review): flat MP thermodynamic volume and RII checks only.
- https://arxiv.org/abs/2512.07825 (Bakhtiarizadeh): a different AdS inequality, 4πJ^2/(3MV) < 1.
- https://arxiv.org/abs/2611.31761: a holographic complexity paper on equal-spin MP-AdS. Not relevant.
- https://arxiv.org/abs/2410.09626 and https://arxiv.org/abs/1107.1407: the volumetric Penrose inequality, which uses the geometric or Euclidean volume. Not the same statement.
- https://arxiv.org/abs/gr-qc/0204082 (Ida-Nakao): a different isoperimetric conjecture.
- https://arxiv.org/abs/2508.13235 (Kumar): a claimed RII proof. It does not address M-vs-V.
- https://arxiv.org/abs/2307.03011 and https://arxiv.org/abs/1301.5926: AdS and dS RII material. Not relevant to flat M-vs-V.
- https://arxiv.org/abs/0907.2248 and https://arxiv.org/abs/1006.1904 (Dias-Figueras-Monteiro-Santos-Emparan): ultraspinning instability of single-spin MP for D≥6 at a/r_+ of order unity. I did not re-verify the exact onset values.
- Hennigar-Kubizňák-Mann PRL 115 (2015) 031101 and Hennigar-Kubizňák-Mann-Musoke JHEP 06 (2015) 096, known via the paper's bibliography: AdS superentropic ultraspinning limits. These are about RII violation, not this inequality.
- Semantic Scholar: NOT ACCESSED (429). Google Scholar: NOT ACCESSED (CAPTCHA).

## NOTES

- **Statement fidelity.** The scout's verbatim quotes match the TeX source. E = M (ADM mass), 𝒜_{D-2} is
  the volume of the unit (D-2)-sphere, and V is the thermodynamic volume (not V').
- **Likely rebuttal by the authors.** The violating region (D=6: a/r_+ ≳ 7.31; D=7: ≳ 3.87; D=11:
  ≳ 2.28) lies in the ultraspinning regime, where single-spin MP is known to be dynamically unstable
  (Emparan-Myers 2003; Dias et al. 2009/2010). The paper itself "speculate[s] that black holes
  respecting both the PII and RII ... but violating the thermo-volumetric inequality have some type
  of instability", and it uses the same argument for black rings. So the counterexample refutes the
  explicit claim as stated, under the paper's own physicality filter (horizon, M>0, T>0). It may
  instead be read as consistent with their instability speculation. Any write-up should say this
  explicitly. It should not oversell the counterexample as refuting the instability speculation.
- **Internal inconsistency in the paper.** Explicit-check lists name only MP with D=5 or equal spins,
  while the claim says "any D". The equivalence (thermo-volumetric) ⟺ (R_PII ≥ R_RII) means Result 2's
  "singly-rotating MP in D≥5" is also false for D≥6.
- **Unreachable sources.** Semantic Scholar and Google Scholar could not be reached, so confidence is
  med-high rather than high. Forward citations were traced via INSPIRE, which is the authoritative
  index for hep-th/gr-qc.
