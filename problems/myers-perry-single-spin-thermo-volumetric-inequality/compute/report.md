# Compute report: Myers–Perry single-spin thermo-volumetric inequality

Computer agent (Claude Code backend), 2026-12-04. The subagent could not write files outside code/output, so the orchestrator transcribed this report from its hand-back and re-ran all three scripts (outputs reproduced identically).

## Source (fidelity)
arXiv:2609.14108v1 (Mann, Pourhassan, Dehghani). Eq. (48) `IsoInequalities`; left step = "thermo-volumetric inequality". E = ADM mass M (introduction: "the ADM mass (that is the total relativistic energy, E=M)"). Eq. (49) M = 𝒜_{D−2}(D−2)/(16π)(r_+²+a²)r_+^{D−5}; eq. (50) V = V'[1 + a²/((D−2)r_+²)], A = 𝒜_{D−2}(r_+²+a²)r_+^{D−4}, V' = A r_+/(D−1). Claim after (50): "we did not find any violation of the thermo-volumetric inequality". Result 2 / eq. (51): R_PII ≥ R_RII ≥ 1 for singly-rotating MP in D ≥ 5.

Source copy: `compute/source_2609.14108v1.tex`, sha256 226bc80daf3303048405031262739c57ff986a7273c884c9ec5b71822cb8b9ab. Not committed (arXiv licence); fetch with `curl -L https://arxiv.org/e-print/2609.14108v1` (gzip'd tar/tex).

## Results
- **V and M (exact, `volume_check.py`)**: V = (∂M/∂P)_{S,J} at P→0 from singly-spinning Kerr-AdS_D thermodynamics (GPP 2005 / CGKP 2011, formulas from memory, cross-checked by the first law) equals eq. (50) for D = 4..15; 381 exact identities, all hold. No discrepancy with the paper.
- **Reduction** (x = a²/r_+²): left step ⇔ (1+x)^{2/(D−3)} ≥ 1 + x/(D−2) ⇔ P_D(x) = (D−2)^{D−3}(1+x)² − (D−2+x)^{D−3} ≥ 0. D = 4, 5: P_4 = 2x²+3x, P_5 = 8x²+12x, never violated. D ≥ 6: unique threshold x_D; violated iff x > x_D. RII ⇔ Bernoulli, always holds.
- **Admissibility**: Δ(r) = r²+a²−μ r^{5−D}; for D ≥ 6 unique positive horizon for every a; T = ((D−3)r_+²+(D−5)a²)/(4π r_+(r_+²+a²)) > 0.
- **Certificate (exact)**: D=6, r_+=1, a=10: the inequality requires 101^5 ≥ 2626^3, i.e. 10510100501 ≥ 18108570376 — false. Equivalently P_6(100) = −472000. RII and PII hold there; R_PII ≈ 1.4690 < R_RII ≈ 1.5233, so eq. (51) fails too.
- **Thresholds** (60-digit bisection, exact rational brackets of width 2·10⁻³⁰): x_6 = 26+6√21 ≈ 53.495, x_7 = 15, x_8 ≈ 9.178, x_9 = 7, x_10 ≈ 5.881, x_11 ≈ 5.204, x_12 ≈ 4.752; D = 13..20 in results.json. Exact violation at one rational point per D = 6..12.
- **Independent path (`independent_check.py`)**: no shared code, no reduction; evaluates eq. (48) literally at 80 digits with explicit π and 𝒜_{D−2}; confirms violations D = 6..20 with T>0, M>0, RII and PII holding.

## Exact vs numerical
Exact: V/M derivation, headline certificate, all per-D violation/non-violation verdicts, threshold brackets, D=4,5 and RII scans. Numerical: decimal x_D values, independent_check, large-D limit (≈2.513, heuristic).

## Caveats
All violations lie in the ultraspinning regime (x_D > (D−3)/(D−5)); dynamical-instability onsets were quoted from memory and are not checked. The paper's own admissibility conditions (horizon, M>0, T>0) are satisfied.

## Reproduce (each < 1 s, from repo root)
```
.venv/bin/python problems/myers-perry-single-spin-thermo-volumetric-inequality/compute/volume_check.py
.venv/bin/python problems/myers-perry-single-spin-thermo-volumetric-inequality/compute/inequality.py
.venv/bin/python problems/myers-perry-single-spin-thermo-volumetric-inequality/compute/independent_check.py
```
