# STATUS — regenerated 2026-12-20T15:14+00:00

## ⚠ QUESTIONS FOR THE HUMAN

- **horak-rosa-extended-petersen-class-1**: Please read Horak-Rosa, Discrete Math. 299 (2005) 129-140 (doi:10.1016/j.disc.2005.03.023): does its definition of the extended Petersen graphs match arXiv:2411.10046, and does it already settle small k? The automated download was blocked by the permission classifier.

## Counts per status

| status | count |
|---|---|
| SOLVED_FORMAL | 4 |
| SOLVED_INFORMAL | 1 |
| PARTIAL | 1 |
| UNVERIFIED | 1 |
| OPEN | 3 |
| CANDIDATE | 7 |
| KNOWN_RESULT | 2 |
| ALREADY_SOLVED | 10 |
| SKIPPED | 7 |
| POLICY | 1 |

## Results (SOLVED_* / PARTIAL)

- **[SOLVED_FORMAL] kerr-newman-hod-orbital-period-bound** — Hod's lower bound T >= 4πM on light-speed orbital periods, conjectured for Kerr–Newman by Peng (arXiv:2503.21218, numerical evidence only), holds for every Kerr–Newman black hole and every positive root of Peng's period equation. Kernel-verified: the source claim (a >= 0, r > r_+); the sharper T >= 2π(r+M) for all real a and r > M, strict unless a=M, Q=0 (attained there); and Peng's companion claim that T_min (infimum over r > r_+) is strictly decreasing in |Q| at fixed a and in a >= 0 at fixed Q (fixed M). Prose only: the infimum 4πM is approached only as (a,Q,r) -> (M,0,M); the T_min/M rescaling. (verification: LEAN KERNEL for the source claim: frozen parent 75faafb1... + 13 lemmas; extensions: 5 frozen tops (sharp-period 0fba50c0, -strict e2d6e77f, -attained ebfc7479, tmin-mono-charge 81153952, tmin-mono-spin 36094c85) + 28 lemmas, all verified, axioms [propext, Classical.choice, Quot.sound]; separate fidelity reviewers approved all 47 targets. 6.1 MATCHES (stronger). 6.2 KN bound NEW (medium); monotonicity NEW as a proof, trends known numerically. 6.3 V1/V2/V3 CORRECT. Writeup writeup.tex (not compiled).) — `problems/kerr-newman-hod-orbital-period-bound/`
- **[SOLVED_FORMAL] kerr-newman-polar-view-size-inequalities** — Feng-Lu's polar-view size inequalities X,Y,Z>=1 (arXiv:1911.12368, numerical evidence only; 'the general proof appears to be formidable') hold for every Kerr-Newman black hole, including Kerr. Key step: the largest photon root lies in [2m,3m]; eliminating a^2 via the cubic reduces X,Y to r<=3m and Z to a quadratic in q^2. Kernel-verified. Prose only: equality iff a=q=0. (verification: LEAN KERNEL: frozen parent bd4ee9cf... verified via mitty research verify from 24 verified lemmas (axioms propext, Classical.choice, Quot.sound); existence companion 13d116c8... (+3 helpers) verified separately (non-vacuity). 6.1 MATCHES (V1/V2/V3 against arXiv source + target review). 6.2 NEW (medium; elementary; r_ph<=3m appears plot-only in arXiv:2210.08509). 6.3 V1 97%, V2 95%, V3 97% CORRECT (V3 replayed exported modules in fresh process). NOT verified: equality case, monotonicity remark, theta_0=pi/2. writeup.tex not compiled.) — `problems/kerr-newman-polar-view-size-inequalities/`
- **[SOLVED_FORMAL] kerr-newman-lyapunov-entropy-bound** — The Giataganas–Kehagias–Riotto bound λ² <= π/(4S) for the outer photon ring (arXiv:2403.10605, numerical evidence only) holds for every Kerr–Newman black hole, and so does the sharp bound λ² <= 4π/(27S), saturated only by Schwarzschild. Both kernel-verified. Prose (3/3 verifiers): the sharp bound holds at every r0 > r_+; (5.6) also follows from the crude λ² <= 1/(16m²); 4λ²S/π is not monotone in |a| on the retrograde ring. (verification: LEAN KERNEL for the source claim and the sharp bound: frozen parent f220bd69... (+7 lemmas) and frozen sharp target 98ba2b64... (+10 lemmas kn-lyap-sharp-*) verified, axioms [propext, Classical.choice, Quot.sound]. Separate fidelity reviewers approved all targets (vs. arXiv:2403.10605 TeX). 6.1 MATCHES (stronger). 6.2 sharp bound NEW (medium-high). 6.3 V1/V2/V3 CORRECT. Writeup writeup.tex (not compiled). Equality case and all-r0 extension prose only.) — `problems/kerr-newman-lyapunov-entropy-bound/`
- **[SOLVED_FORMAL] myers-perry-single-spin-thermo-volumetric-inequality** — The single-spin Myers–Perry thermo-volumetric bound in arXiv:2609.14108v1 fails at D=6, r₊=1, a=10, where 101⁵ < 2626³. Theorem B (prose, 3/3 verifiers): for D>=6 it holds iff a^2/r+^2 <= x_D, x_6 = 26+6sqrt21, x_7 = 15, x_9 = 7; D=4,5 always hold; Result 2 (R_PII >= R_RII) fails too. All violations are ultraspinning (numerical), so the paper's instability speculation is not refuted. Near-corollary of Altamirano-Kubiznak-Mann-Sherkatghanad arXiv:1401.2586 (V unbounded at fixed M): a correction, not a substantial new theorem. (verification: 6.1 fidelity MATCHES (separate target reviewer + V1 against source TeX); 6.2 novelty NEW (med-high), credit arXiv:1401.2586; 6.3 three independent adversarial verifiers CORRECT (97%, 95%, 97%; V2 re-derived M, V, T from Kerr-AdS thermodynamics; V3 independent full-tactic Lean proof); 6.4 LEAN KERNEL: frozen negation target b74b1a51... verified via mitty research verify in restricted step language, axioms propext/Classical.choice/Quot.sound, 6 intermediate lemma targets verified (integer certificate axiom-free), exported modules replayed fresh by orchestrator. NOT formally verified: Theorem B, physical interpretation (horizon by parametrisation, T formula). writeup.tex not compiled (no TeX on machine).) — `problems/myers-perry-single-spin-thermo-volumetric-inequality/`
- **[SOLVED_INFORMAL] cclp-ads5-reverse-isoperimetric-abq-negative** — The Cvetic-Gibbons-Kubiznak-Pope reverse isoperimetric inequality R >= 1 holds for every D=5 CCLP black hole (minimal gauged supergravity) with r+ > 0, g >= 0, a^2 g^2 < 1, b^2 g^2 < 1, A > 0 and ANY sign of abq, with equality iff a = b = 0; this settles the open abq < 0 case (CGKP arXiv:1012.2888 Sec. 4.2.3, numerics only). Proof: R^12 = W^3/(27 N^4 Xa^2 Xb^2), W = u+v+w with u,v,w >= 0, AM-GM, and the identity alpha beta Xq Yq - N^4 = q^2[(a^2+b^2)N^2 + a^2 b^2 q^2]; the whole argument is one polynomial identity plus Xa, Xb >= 0. First written proof for either sign (CGKP claimed abq >= 0 unpublished). Found by the §3b verbal probe. (verification: PAPER (independent verifiers): §3b cheap confirm (exact CAS of every step, single-identity certificate, 6e5 exact random samples: CONFIRMED; confirm verifier CORRECT 95%; method re-check NOVEL med-high); 6.1 fidelity MATCHES (stronger than the open case; Xi_a, Xi_b > 0 reading forced by the CCLP metric; source T misprint noted); 6.3 three independent adversarial verifiers CORRECT (confirm 95%, V2 high, V3 95%; V re-derived from the CCLP first law by three of them). NOT formally verified: frozen Lean parent dd3424d8... (open case g>0, abq<0) unsolved; /formalize pending. writeup.tex compiles.) — `problems/cclp-ads5-reverse-isoperimetric-abq-negative/`
- **[PARTIAL] horak-rosa-extended-petersen-class-1** — Horak-Rosa (as restated in arXiv:2411.10046, problem hahn1): every extended Petersen graph XP(4k+1,S), S any k-subset of {1..2k}, is Class 1 - verified for all k = 2..11 (every S; explicit (2k+1)-edge-colouring certificates for all orbit representatives under units x layer swap: 1,3,7,23,52,128,659,1367,4654,29520 orbits; 705,432 subsets at k=11). k >= 12 open. (verification: computation-only. 6.1 fidelity MATCHES the 2024 restatement; original Horak-Rosa 2005 NOT READ. 6.2 novelty NEW (medium). 6.3 k=2..9: independent verifier, CORRECT 99%; k=10,11: second independent verifier with its own fresh streaming checker, all 4654 + 29520 certificates proper and every subset (184,756 / 705,432) covered with its transported colouring re-checked, 12/12 mutants caught, CORRECT 99%. k=11 certificates gitignored (31 MB; regeneration in compute/run3/report.md). Not formalized.) — `problems/horak-rosa-extended-petersen-class-1/`

## Awaiting formalization (manual `mitty formalize <slug>`)

- cclp-ads5-reverse-isoperimetric-abq-negative (SOLVED_INFORMAL)
- horak-rosa-extended-petersen-class-1 (PARTIAL)

## Active queue (priority = N×T)

| slug | status | N | T | prio | tokens | title | source |
|---|---|---|---|---|---|---|---|
| depolarizing-output-majorization | OPEN | 3 | 0.35 | 1.05 | 161773 | depolarizing-output-majorization | arXiv paper conjecture (quant-ph) |
| emd-black-hole-entropy-bound-z3 | UNVERIFIED | 1 | 0.85 | 0.85 | 1762949 | emd-black-hole-entropy-bound-Z3 | arXiv paper; explicit 2-variable inequality verified only by |
| keplerian-distance-max-12-stationary-points-3d | OPEN | 3 | 0.15 | 0.45 | 102211 | keplerian-distance-max-12-stationary-points-3d | Albouy-Cabral-Santos list, Problem 8 (math-ph) |
| refined-bmv-lower-bound | OPEN | 3 | 0.05 | 0.15 | 329071 | refined-bmv-lower-bound | arXiv paper (math.RA, quantum-stat-mech motivated) 'open' ca |

## Token use by role/model

| agent | pass | model | dispatches | tokens | escalations | shadow |
|---|---|---|---|---|---|---|
| lit-checker | recheck | codex-default | 2 | 2885915 | 0 | 0 |
| lit-checker | novelty | opus | 9 | 942149 | 0 | 0 |
| verifier | fidelity | codex-default | 2 | 431735 | 0 | 0 |
| lit-checker | triage | sonnet | 16 | 388691 | 0 | 0 |
| lit-checker | recheck | opus | 2 | 361208 | 0 | 0 |
| formalizer | targets | opus | 2 | 349117 | 0 | 0 |
| prober | probe | opus | 3 | 197298 | 0 | 0 |
| solver | round1-A-roots-xy | opus | 1 | 146789 | 0 | 0 |
| solver | round1-B-zchain | opus | 1 | 125699 | 0 | 0 |
| solver | writeup-transcription | haiku | 1 | 111409 | 0 | 0 |
| computer | confirm-cas | opus | 1 | 83962 | 0 | 0 |
| computer | exploratory | sonnet | 2 | 83837 | 0 | 0 |
| solver | round1-C-analytic | opus | 1 | 78232 | 0 | 0 |
| solver | round1-E-existence | opus | 1 | 77455 | 0 | 0 |
| verifier | target-review | opus | 1 | 77295 | 0 | 0 |
| lit-checker | 6.2-novelty | opus | 1 | 70747 | 0 | 0 |
| verifier | 6.1+6.3-V1 | opus | 1 | 63183 | 0 | 0 |
| verifier | external-claim | opus | 1 | 63067 | 0 | 0 |
| verifier | 6.3-V3-formal | opus | 1 | 62423 | 0 | 0 |
| general-purpose | writeup | sonnet | 1 | 61804 | 0 | 0 |
| verifier | 6.1-fidelity | opus | 1 | 60500 | 0 | 0 |
| solver | round1-C-prose | opus | 1 | 52043 | 0 | 0 |
| solver | round1-D-assembly | opus | 1 | 49052 | 0 | 0 |
| verifier | confirm | opus | 1 | 48055 | 0 | 0 |
| verifier | 6.3-v2 | opus | 1 | 44993 | 0 | 0 |
| verifier | 6.3-v3 | opus | 1 | 42238 | 0 | 0 |
| verifier | 6.3-V2 | opus | 1 | 31508 | 0 | 0 |
| solver | round1-A-aux | opus | 1 | 0 | 0 | 0 |
| solver | round1-B-certificate | opus | 1 | 0 | 0 | 0 |
| lit-checker | novelty-method | opus | 1 | 0 | 0 | 0 |
| **total** | | | 60 | 6990404 | 0 | 0 |

## Other (stalled / rejected / trivial / already solved / candidates / skipped)

| slug | status | title | note |
|---|---|---|---|
| cqc-conjecture-2x3 | CANDIDATE | cqc-conjecture-2x3 | 2026-12-10 triage OPEN-CANDIDATE (med), DEPRIORITIZED (heavy novelty pass deferred). arXiv:2608.14806 latest version (2026-12-05) says 2x3 open. Partial: Zenodo |
| kerr-lyapunov-surface-gravity-overall-bound | CANDIDATE | kerr-lyapunov-surface-gravity-overall-bound | discovered by scout |
| krenn-gu-ghz-graph-conjecture | CANDIDATE | krenn-gu-ghz-graph-conjecture | discovered by scout |
| lee-yang-first-zero-covering-conjecture | CANDIDATE | lee-yang-first-zero-covering-conjecture | discovered by scout |
| max-stabilizer-renyi-entropy-two-qudits | CANDIDATE | max-stabilizer-renyi-entropy-two-qudits | 2026-12-10 triage OPEN-CANDIDATE (med), DEPRIORITIZED (heavy novelty pass deferred). d=3 claim Pi2 >= 17/81: best rigorous bound 0.203065 via degree-14 exact ra |
| quantum-w2-monotonicity-qutrit | CANDIDATE | quantum-w2-monotonicity-qutrit | Triage (sonnet) 2026-12-10: PARTIALLY SOLVED. General conjecture (all N) disproved by Muller-Hermes arXiv:2211.11713 (missed by scout); qutrit N=3 (and N=4) cas |
| real-3qubit-cz-count | CANDIDATE | real-3qubit-cz-count | discovered by scout |
| kerr-de-sitter-entropy-specific-heat-y4 | KNOWN_RESULT | kerr-de-sitter-entropy-specific-heat-Y4 | **The original Y₄ inequality is an elementary corollary of published results.** I found no earlier explicit analytic proof of Appendix C, but the requisite comp |
| q-deformed-commutator-traceless-bound | KNOWN_RESULT | q-deformed-commutator-traceless-bound | 2026-12-10 6.2 novelty re-check (heavy): the Mitty Conj-2 refutation is correct (820>810 at q=-2 confirmed) but an EASY COROLLARY / elementary: a diagonal pair  |
| appt-max-purity-4xn | ALREADY_SOLVED | appt-max-purity-4xn | Novelty (opus) 2026-12-10: SOLVED (high). Lit-checker independently re-derived the 4 cuts and 225 extreme rays in exact arithmetic and confirmed the max for n=4 |
| centered-cocircular-cc-newtonian-n7 | ALREADY_SOLVED | centered-cocircular-cc-newtonian-n7 | Novelty (opus) 2026-12-10: SOLVED (claimed, formally verified by third party, unrefereed, AI-assisted). Not on arXiv; found via GitHub code search. Statement.le |
| euclid-infinitude-of-primes | ALREADY_SOLVED | Infinitude of primes | Euclid, Elements IX.20 proves the exact statement. Attack concluded at the literature check. |
| euclid-infinitude-of-primes-claude | ALREADY_SOLVED | Infinitude of primes (Claude Code backend run) | Claude Code backend rerun of euclid-infinitude-of-primes for backend comparison. Attack concluded at the literature check. |
| kamatchi-arumugam-distance-antimagic | ALREADY_SOLVED |  | PARTIAL -> ALREADY_SOLVED (refuted): AI-venue sweep 2026-12-10 (problems/_sweeps/ai-venue-sweep-2026-12-10.md) found a public disproof of the conjecture as stat |
| milne-steering-ellipsoid-chsh-bound | ALREADY_SOLVED | milne-steering-ellipsoid-chsh-bound | 2026-12-10 heavy novelty pass: Conjecture 1 of arXiv:1404.3951 (beta <= max(2 sqrt(2(1-c)),2)) proved via s1^2+s2^2 <= 1+2 delta, delta(rho) = (1-b^2) delta(can |
| milne-steering-ellipsoid-fef-bound | ALREADY_SOLVED | milne-steering-ellipsoid-fef-bound | 2026-12-10 heavy novelty pass: Conjecture 2 of arXiv:1404.3951 (f <= 1 - c/2) proved via rho <= (2-c)(1 x rho_B) (top-eigenpair argument on the canonical state, |
| planar-keplerian-distance-at-most-10-critical-points | ALREADY_SOLVED | planar-keplerian-distance-at-most-10-critical-points | 2026-12-10 triage lit-check: REFUTED in the literature. GBG 2023 (arXiv:2305.13900 Sect. 7) prove <=12 and only informally believe 10 is the max; Goel gives an  |
| q-deformed-bw-f-function-cq | ALREADY_SOLVED | q-deformed-bw-f-function-cq | 2026-12-10 heavy novelty pass: conjecture of arXiv:2208.10005 (Re<[B,A],[B,A]_q> <= c(q)||A||^2||B||^2, all n, complex, all real q) proved in Lean; lit-checker  |
| spin-alignment-conjecture-n3 | ALREADY_SOLVED | spin-alignment-conjecture-n3 | 2026-12-10: one heavy adversarial verifier (external_claim_review.md) found the external argument CORRECT for n=3 (~85%), minor presentation issues only, numeri |
| acs-nbody-problems-10-11-13-14-16 | SKIPPED | acs-nbody-problems-10-11-13-14-16 | scout flagged as apparently solved: P10: claimed proved arXiv:2609.35632 (Sep 2026). P11: claimed answered arXiv:2611.06465 (Nov 2026). P13: Moczurad-Zgliczyńsk |
| albouy-moeckel-pfaffian-collinear-cc | SKIPPED | albouy-moeckel-pfaffian-collinear-cc | scout flagged as apparently solved: Ferrario (v2 Sep 2026): proved for even n ≤ 14 for decreasing log-convex V. W. Johnson, arXiv:2610.24371 (Oct 2026) 'Pfaffia |
| benguria-loss-ovals | SKIPPED | benguria-loss-ovals | scout flagged as apparently solved: Open per Linde (May 2025; bound 0.81). Claimed solved: Chitour-Denzler-Jean-Trélat 'Solution of the Ovals problem' arXiv:250 |
| exner-equilateral-polygon-m-diagonals | SKIPPED | exner-equilateral-polygon-m-diagonals | scout flagged as apparently solved: Resolved: Exner, 'Necklaces with interacting beads' (math-ph/0508061, 2005) proves the p≤2 chord inequalities globally (Theo |
| holevo-utkin-lp-zero-sum | SKIPPED | holevo-utkin-lp-zero-sum | scout flagged as apparently solved: Proved for d=3 in source (Mar 2026); CLAIMED PROVED for all d≥4 in arXiv:2605.05243 'Proof of the Holevo-Utkin conjecture on |
| polya-szego-polygonal-faber-krahn | SKIPPED | polya-szego-polygonal-faber-krahn | scout flagged as apparently solved: Reduced to finitely many certified computations (Bogosel-Bucur 2022); local minimality n=5,6 validated (arXiv:2406.11575); m |
| weighted-bottcher-wenzel-conjectures | SKIPPED | weighted-bottcher-wenzel-conjectures | scout flagged as apparently solved: (14) proved by T. Suzuki arXiv:2611.28196 (Nov 2026) and independently Shikunov (preprint Sep 2026); (15) proved by Liu and  |
| _policy | POLICY |  | 2026-12-05 (user instruction): discovery DISABLED. No scout rounds and no new problem registration. Effort goes only to the existing registry (UNVERIFIED verifi |
