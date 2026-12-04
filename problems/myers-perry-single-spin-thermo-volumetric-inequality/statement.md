# myers-perry-single-spin-thermo-volumetric-inequality

**Slug:** `myers-perry-single-spin-thermo-volumetric-inequality`
**Source:** R.B. Mann, B. Pourhassan, A. Dehghani, 'On the Classical, Penrose, and Reverse Isoperimetric Inequalities in Black Holes: Insights From AdS to Flat Riemannian Backgrounds', 2026, https://arxiv.org/abs/2609.14108
**Source type:** arXiv paper (Sep 2026); explicit claim + conjecture (arXiv 2609.14108)
**Recorded:** 2026-12-04 (scout, arXiv physics discovery round)

## Exact statement (verbatim from source)

[Mann-Pourhassan-Dehghani 2026] Chain (IsoInequalities):
$$\Big(\frac{16\pi E}{(D - 2)\mathcal A_{D - 2}}\Big)^{\frac{1}{D - 3}} \ge \Big(\frac{(D - 1)V}{\mathcal A_{D - 2}}\Big)^{\frac{1}{D - 1}} \ge \Big(\frac{A}{\mathcal A_{D - 2}}\Big)^{\frac{1}{D - 2}}$$
("The left inequality ... the thermo-volumetric inequality"). Data for singly-rotating Myers-Perry: "\(M = \frac{\mathcal A_{D - 2}(D - 2)}{16\pi}(r_+^2 + a^2)r_+^{D - 5}\), \(V = V'[1 + \frac{a^2}{(D - 2)r_+^2}]\), where \(A = \mathcal A_{D - 2}(r_+^2 + a^2)r_+^{D - 4}\) and \(V' =\frac{A r_+}{D - 1}\)." Claim: "Interestingly, for Myers--Perry black holes with only a single nonzero rotation parameter, in any spacetime dimension, we did not find any violation of the thermo-volumetric inequality." and result 2: "For asymptotically flat Schwarzschild, Reissner--Nordstrom, Kerr, and Kerr--Newman black holes in D=4, and singly-rotating Myers--Perry black holes in D>=5, we find that \({\cal R}_{\rm PII} \ge {\cal R}_{\rm RII} \ge 1\) ... We conjecture that this hierarchy continues to hold more generally in higher dimensions ... Establishing the circumstances in which (ineqchain) holds remains an open problem.\"

## Interpretation
The problem is to decide the paper's explicit claim (text after eq. (50) of arXiv:2609.14108v1, repeated in Result 2 / eq. (51)): for asymptotically flat singly-rotating Myers–Perry black holes in every dimension D (≥ 5 per Result 2), the left step of eq. (48),
(16πM/((D−2)𝒜_{D−2}))^{1/(D−3)} ≥ ((D−1)V/𝒜_{D−2})^{1/(D−1)},
holds, with M, V, A from eqs. (49)–(50), G = 1, 𝒜_{D−2} the area of the unit (D−2)-sphere, and the paper's physicality filter (horizon exists, M > 0, T > 0) at parameters r_+ > 0, a ∈ ℝ.
The lab's target is the NEGATION: there exist D ≥ 6, r_+ > 0, a with T > 0, M > 0 for which the left step fails. The right step (reverse isoperimetric) and the instability speculation are not in scope.

## Notability evidence
Very recent (2026-09-12), part of the RII literature (Mann is a leading author in black-hole chemistry). Low independent notability.

## Known partial results
SCOUT FINDING (needs independent verification): with the paper's own formulas, setting x=a^2/r_+^2 the thermo-volumetric inequality for single-spin MP reduces to (1+x)^{2/(D-3)} >= 1 + x/(D-2). For D=5 this is 1+x >= 1+x/3 (true); for every D>=6 the exponent 2/(D-3) < 1, so it FAILS for large x. Example D=6, r_+=1, a=10: LHS (101)^{1/3} = 4.657 < (101*26)^{1/5} = 4.829. Singly-spinning MP black holes exist for all a when D>=6 (ultraspinning regime), with T>0 and M>0. For D=6 the violation starts at x ~ 53.5 (a/r_+ ~ 7.31).

## Last known status
Claimed true (numerically) in v1 2026-09-12; scout computation indicates the claim is FALSE for D>=6 single-spin MP at large a/r_+. Not yet reported in the literature as far as the scout found.

## Tractability notes
Disproof is a one-line computation; formal counterexample trivially checkable. Remaining genuine open content: the precise region of validity (D>=6: x below an explicit threshold x_D solving (1+x)^{2/(D-3)} = 1+x/(D-2)), and the right-hand inequality R_RII >= 1 for MP, which is known (CGKP). Low research value but a near-certain quick, verifiable result (a correction to a 2026 claim).

## Lean formalizability notes
Counterexample: show (101:R)^(1/3) < (2626:R)^(1/5), i.e. 101^5 < 2626^3 (10510100501 < 18108570376) -- pure norm_num after rpow manipulation. General threshold statement uses Real.rpow and a monotonicity argument. Very easy.

## Scores (scout)
N = 1, T = 0.95

## Freeze record (2026-12-04)
Seven revision-1 targets were frozen in the default research store after a separate fidelity review (verifier subagent; review files in `lean/*.review.json`, all approved). The parent fingerprint is `b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9`. The intermediate lemmas have their own IDs: `myers-perry-mp6-{integer-certificate,root-comparison,sum-of-squares,volume-factor,mass-base,volume-base}`.
The reviewer's optional notes did not block approval and were left out of the frozen text so its fingerprint stays fixed. They are:
(1) The explicit universal sentence is at TeX line 729: "whereas single-spin Myers--Perry black holes satisfy all inequalities in Eq. (IsoInequalities)".
(2) Result 2 states R_PII ≥ R_RII, which is algebraically equivalent to the left step.
(3) The equation numbers (48)–(50) are inferred from the LaTeX labels.
