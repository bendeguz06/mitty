# STATUS — regenerated 2026-12-04T19:29+00:00

## Counts per status

| status | count |
|---|---|
| SOLVED_FORMAL | 1 |
| OPEN | 2 |
| CANDIDATE | 22 |
| ALREADY_SOLVED | 2 |
| SKIPPED | 7 |

## Results (SOLVED_* / PARTIAL)

- **[SOLVED_FORMAL] myers-perry-single-spin-thermo-volumetric-inequality** — The single-spin Myers–Perry thermo-volumetric bound in arXiv:2609.14108v1 fails at D=6, r₊=1, a=10, where 101⁵ < 2626³. Theorem B (prose, 3/3 verifiers): for D>=6 it holds iff a^2/r+^2 <= x_D, x_6 = 26+6sqrt21, x_7 = 15, x_9 = 7; D=4,5 always hold; Result 2 (R_PII >= R_RII) fails too. All violations are ultraspinning (numerical), so the paper's instability speculation is not refuted. Near-corollary of Altamirano-Kubiznak-Mann-Sherkatghanad arXiv:1401.2586 (V unbounded at fixed M): a correction, not a substantial new theorem. (verification: 6.1 fidelity MATCHES (separate target reviewer + V1 against source TeX); 6.2 novelty NEW (med-high), credit arXiv:1401.2586; 6.3 three independent adversarial verifiers CORRECT (97%, 95%, 97%; V2 re-derived M, V, T from Kerr-AdS thermodynamics; V3 independent full-tactic Lean proof); 6.4 LEAN KERNEL: frozen negation target b74b1a51... verified via mitty research verify in restricted step language, axioms propext/Classical.choice/Quot.sound, 6 intermediate lemma targets verified (integer certificate axiom-free), exported modules replayed fresh by orchestrator. NOT formally verified: Theorem B, physical interpretation (horizon by parametrisation, T formula). writeup.tex not compiled (no TeX on machine).) — `problems/myers-perry-single-spin-thermo-volumetric-inequality/`

## Active queue (priority = N×T)

| slug | status | N | T | prio | title | source |
|---|---|---|---|---|---|---|
| kerr-newman-hod-orbital-period-bound | OPEN | 2 | 0.5 | 1.0 | kerr-newman-hod-orbital-period-bound | arXiv paper; conjecture (Hod 2011) checked numerically for K |
| kerr-newman-lyapunov-entropy-bound | OPEN | 2 | 0.5 | 1.0 | kerr-newman-lyapunov-entropy-bound | arXiv paper; proposed bound 'confirmed' (no proof given) for |

## Other (stalled / rejected / already solved / candidates / skipped)

| slug | status | title | note |
|---|---|---|---|
| appt-max-purity-4xn | CANDIDATE | appt-max-purity-4xn | discovered by scout |
| cclp-ads5-reverse-isoperimetric-abq-negative | CANDIDATE | cclp-ads5-reverse-isoperimetric-abq-negative | discovered by scout |
| centered-cocircular-cc-newtonian-n7 | CANDIDATE | centered-cocircular-cc-newtonian-n7 | discovered by scout |
| cqc-conjecture-2x3 | CANDIDATE | cqc-conjecture-2x3 | discovered by scout |
| depolarizing-output-majorization | CANDIDATE | depolarizing-output-majorization | discovered by scout |
| emd-black-hole-entropy-bound-z3 | CANDIDATE | emd-black-hole-entropy-bound-Z3 | discovered by scout |
| keplerian-distance-max-12-stationary-points-3d | CANDIDATE | keplerian-distance-max-12-stationary-points-3d | discovered by scout |
| kerr-de-sitter-entropy-specific-heat-y4 | CANDIDATE | kerr-de-sitter-entropy-specific-heat-Y4 | discovered by scout |
| kerr-lyapunov-surface-gravity-overall-bound | CANDIDATE | kerr-lyapunov-surface-gravity-overall-bound | discovered by scout |
| kerr-newman-polar-view-size-inequalities | CANDIDATE | kerr-newman-polar-view-size-inequalities | discovered by scout |
| krenn-gu-ghz-graph-conjecture | CANDIDATE | krenn-gu-ghz-graph-conjecture | discovered by scout |
| lee-yang-first-zero-covering-conjecture | CANDIDATE | lee-yang-first-zero-covering-conjecture | discovered by scout |
| max-stabilizer-renyi-entropy-two-qudits | CANDIDATE | max-stabilizer-renyi-entropy-two-qudits | discovered by scout |
| milne-steering-ellipsoid-chsh-bound | CANDIDATE | milne-steering-ellipsoid-chsh-bound | discovered by scout |
| milne-steering-ellipsoid-fef-bound | CANDIDATE | milne-steering-ellipsoid-fef-bound | discovered by scout |
| planar-keplerian-distance-at-most-10-critical-points | CANDIDATE | planar-keplerian-distance-at-most-10-critical-points | discovered by scout |
| q-deformed-bw-f-function-cq | CANDIDATE | q-deformed-bw-f-function-cq | discovered by scout |
| q-deformed-commutator-traceless-bound | CANDIDATE | q-deformed-commutator-traceless-bound | discovered by scout |
| quantum-w2-monotonicity-qutrit | CANDIDATE | quantum-w2-monotonicity-qutrit | discovered by scout |
| real-3qubit-cz-count | CANDIDATE | real-3qubit-cz-count | discovered by scout |
| refined-bmv-lower-bound | CANDIDATE | refined-bmv-lower-bound | discovered by scout |
| spin-alignment-conjecture-n3 | CANDIDATE | spin-alignment-conjecture-n3 | discovered by scout |
| euclid-infinitude-of-primes | ALREADY_SOLVED | Infinitude of primes | Euclid, Elements IX.20 proves the exact statement. Attack concluded at the literature check. |
| euclid-infinitude-of-primes-claude | ALREADY_SOLVED | Infinitude of primes (Claude Code backend run) | Claude Code backend rerun of euclid-infinitude-of-primes for backend comparison. Attack concluded at the literature check. |
| acs-nbody-problems-10-11-13-14-16 | SKIPPED | acs-nbody-problems-10-11-13-14-16 | scout flagged as apparently solved: P10: claimed proved arXiv:2609.35632 (Sep 2026). P11: claimed answered arXiv:2611.06465 (Nov 2026). P13: Moczurad-Zgliczyńsk |
| albouy-moeckel-pfaffian-collinear-cc | SKIPPED | albouy-moeckel-pfaffian-collinear-cc | scout flagged as apparently solved: Ferrario (v2 Sep 2026): proved for even n ≤ 14 for decreasing log-convex V. W. Johnson, arXiv:2610.24371 (Oct 2026) 'Pfaffia |
| benguria-loss-ovals | SKIPPED | benguria-loss-ovals | scout flagged as apparently solved: Open per Linde (May 2025; bound 0.81). Claimed solved: Chitour-Denzler-Jean-Trélat 'Solution of the Ovals problem' arXiv:250 |
| exner-equilateral-polygon-m-diagonals | SKIPPED | exner-equilateral-polygon-m-diagonals | scout flagged as apparently solved: Resolved: Exner, 'Necklaces with interacting beads' (math-ph/0508061, 2005) proves the p≤2 chord inequalities globally (Theo |
| holevo-utkin-lp-zero-sum | SKIPPED | holevo-utkin-lp-zero-sum | scout flagged as apparently solved: Proved for d=3 in source (Mar 2026); CLAIMED PROVED for all d≥4 in arXiv:2605.05243 'Proof of the Holevo-Utkin conjecture on |
| polya-szego-polygonal-faber-krahn | SKIPPED | polya-szego-polygonal-faber-krahn | scout flagged as apparently solved: Reduced to finitely many certified computations (Bogosel-Bucur 2022); local minimality n=5,6 validated (arXiv:2406.11575); m |
| weighted-bottcher-wenzel-conjectures | SKIPPED | weighted-bottcher-wenzel-conjectures | scout flagged as apparently solved: (14) proved by T. Suzuki arXiv:2611.28196 (Nov 2026) and independently Shikunov (preprint Sep 2026); (15) proved by Liu and  |
