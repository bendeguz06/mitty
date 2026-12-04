# Novelty re-check (Mitty §6.2): myers-perry-single-spin-thermo-volumetric-inequality

Date: 2026-12-04 (lit-checker, novelty re-check mode). Inputs: statement.md, attempts/solverB.md (Theorems A, B), lit_check.md.

```
VERDICT: NEW (confidence med-high), with this caveat: the qualitative failure is an EASY consequence of a
formula already published in 2014. That formula is the ultraspinning asymptotics of the flat singly-spinning
MP thermodynamic volume, V ≈ 4πJ²/((d−1)M), in Altamirano–Kubizňák–Mann–Sherkatghanad, arXiv:1401.2586,
eqs. (3.11)–(3.12). The 2014 paper never states or refutes a mass–volume inequality. Nobody has stated in
print that the thermo-volumetric inequality fails, and Theorem B's exact characterisation and thresholds
appear nowhere.
```

## CITATION(S)
- Source of the refuted claim: Mann, Pourhassan, Dehghani, arXiv:2609.14108. Still v1 (12 Sep 2026) as of
  2026-12-04, with no new version, no journal ref and no comment/erratum. arXiv API `updated` = 2026-09-12.
- Closest prior ingredient: Altamirano, Kubizňák, Mann, Sherkatghanad, arXiv:1401.2586 (Galaxies 2014),
  Sec. on asymptotically flat MP. For the singly spinning flat MP they write V = r_+A/(d−1) + 8πaJ/((d−1)(d−2))
  = V′ + 4πJ²/((d−1)M) (eq. 3.11). They also say: "In d ≥ 6 there is no limit on how large the rotation parameter a can be ...
  For fixed M this implies r_+ → 0 and the second term ... dominates ... V ≈ 4πJ²/((d−1)M) ≈ ω a⁴ r_+^{d−5}/((d−1)(d−2))"
  (eq. 3.12). At fixed M, J²/M ∝ a²M → ∞, so V is unbounded at fixed M. This directly violates
  ((d−1)V/𝒜)^{1/(d−1)} ≤ (16πM/((d−2)𝒜))^{1/(d−3)}. The 2014 paper does not draw this conclusion, because the
  thermo-volumetric inequality did not exist until 2609.14108. Since Mann co-authored both papers, the oversight in
  2609.14108 is notable.
- Not overlapping: Bakhtiarizadeh arXiv:2512.07825 (v4, 6 Nov 2026) proposes 4πJ²/(3MV) < 1. That is an AdS
  inequality in J, M, V of a different form and direction, and it does not treat flat MP.

## WHAT IS NEW in solverB
- Theorem A (explicit counterexample D=6, r=1, a=10): not in the literature.
- Theorem B is not in the literature. It gives the reduction to (1+x)^{2/(D−3)} ≥ 1 + x/(D−2) and the polynomial
  P_D(x) = (D−2)^{D−3}(1+x)² − (D−2+x)^{D−3}, the exact region x ≤ x_D, and x_6 = 26+6√21, x_7 = 15, x_9 = 7.
  The mathematics is elementary: concavity of (1+x)^p with p<1, then root-finding.

## Assessment of research value
The result is a correction of a published (arXiv) claim, and the argument is short. Given AKMS 2014 eq. (3.12),
any expert would see the failure in a few lines. It does not qualify as KNOWN_RESULT, because nobody has
published the failure. It is close to EASY_COROLLARY: it is a corollary of the paper's own eqs. (49)–(50) and of
AKMS 2014 (3.12). Report it as a correction, not as a new theorem of substance.
Physics remark (not proved here): the violation region x > x_D, e.g. a/r_+ > 7.31 in D=6, lies deep inside the
ultraspinning (Emparan–Myers) regime x > (D−3)/(D−5), where these black holes are dynamically unstable
(Dias et al. 2009/2010, arXiv:1106.4554 line of work). The authors could therefore downgrade the claim to "stable"
single-spin MP. That would be a different statement, and the claim as printed ("any spacetime dimension", "satisfy
all inequalities") is false.

## QUERIES RUN (all 2026-12-04)
1. WebSearch (extended): thermo-volumetric inequality Myers-Perry single spin violation D≥6
2. WebFetch arxiv.org/abs/2609.14108 (versions/comments)
3. WebSearch: "thermo-volumetric inequality" black hole
4. WebFetch arxiv.org/abs/2512.07825
5. WebSearch (extended): mass thermodynamic volume inequality Myers-Perry ultraspinning violation "thermodynamic volume" M^{(D-1)/(D-3)}
6. WebSearch: "26+6\sqrt{21}" OR "26 + 6√21" black hole
7. WebFetch INSPIRE API refersto:recid:3203107 (forward citations)
8. WebFetch arXiv API all:"thermo-volumetric"
9. WebFetch arxiv.org/abs/2601.22565
10. WebFetch Semantic Scholar API citations of arXiv:2609.14108
11. WebSearch: "(1+x)^{2/(D-3)}" OR "isoperimetric ratio" singly rotating Myers-Perry asymptotically flat thermodynamic volume mass bound "Penrose inequality" higher dimensions
12. WebSearch: Mann Pourhassan Dehghani isoperimetric inequalities black holes erratum OR comment OR reply 2026
13. WebSearch: Amo Frassino Hennigar thermodynamic volume Penrose inequality black holes
14. WebSearch: thermodynamic volume asymptotically flat Myers-Perry "V = r_+A/(D-1)" mass inequality ultraspinning Λ→0 limit
15. WebSearch: Penrose inequality thermodynamic volume "reverse isoperimetric" flat limit Myers-Perry violation dimension six
16. WebFetch arXiv PDF 1401.2586 and 1012.2888 (pdftotext + grep for mass/volume/Penrose/ultraspin/isoperimetric)
17. WebFetch arXiv API abs:isoperimetric AND abs:"black hole", sorted by date (newest 15 of 58)
18. WebFetch arXiv API abs:"Myers-Perry" AND abs:volume, sorted by date
19. WebFetch arXiv API id_list=2609.14108,2612.00142 (latest versions)
20. WebFetch arxiv.org/abs/2606.28427
21. WebFetch zbMATH "thermodynamic volume" "Myers-Perry": HTTP 403, NOT ACCESSED
22. WebSearch: singly spinning Myers-Perry "a^2 = 15 r_+^2" ... seven/nine dimensions (thresholds x_7, x_9)
23. WebFetch Google Scholar "thermo-volumetric inequality": blocked by captcha, NOT ACCESSED

## SOURCES CHECKED
- arXiv:2609.14108: v1 only (12 Sep 2026), no comment or erratum. The single-spin "no violation in any D" claim stands unretracted.
- INSPIRE refersto 3203107: 1 citation (2612.00142). Semantic Scholar: same single citation.
- arXiv:2612.00142 (Goldstein–Jejjala–Nampuri, v1 30 Nov 2026): AdS_7 RII. Its abstract does not touch thermo-volumetric/MP single spin (full text grepped in first lit check).
- arXiv:1401.2586 (AKMS 2014): eqs. (3.8)–(3.12) give flat single-spin MP V with ultraspinning asymptotics V ≈ 4πJ²/((d−1)M). Implicitly shows V unbounded at fixed M for d≥6. No mass–volume inequality is stated.
- arXiv:1012.2888 (CGKP 2011): RII (V vs A) only. No M–V inequality (grepped text).
- arXiv:2512.07825 v4: inequality 4πJ²/(3MV) < 1 (AdS). Different statement, no flat MP.
- arXiv:2307.03011 (Amo–Frassino–Hennigar 2023): refined RII bound in J, M, V for AdS. Not the thermo-volumetric inequality, and no flat single-spin MP failure.
- arXiv:2601.22565: revised RII for ultraspinning AdS BHs. No M–V inequality.
- arXiv:2606.28427: entropy–volume RII from canonical energy. No M–V inequality, no MP.
- arXiv:2508.13235 (v4): RII proof. Not relevant to M–V.
- arXiv:1301.5926 (Dolan et al., dS): appears in searches only. Not opened in full. It concerns the dS RII, not flat M–V.
- No hit anywhere for 26+6√21, x_7=15 or x_9=7 in this context.
- zbMATH and Google Scholar: NOT ACCESSIBLE (403 / captcha).
