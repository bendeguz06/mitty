# STATUS — regenerated 2026-12-22T10:25+00:00

## ⚠ QUESTIONS FOR THE HUMAN

- **horak-rosa-extended-petersen-class-1**: Please read Horak-Rosa, Discrete Math. 299 (2005) 129-140 (doi:10.1016/j.disc.2005.03.023): does its definition of the extended Petersen graphs match arXiv:2411.10046, and does it already settle small k? The automated download was blocked by the permission classifier.

## Counts per status

| status | count |
|---|---|
| SOLVED_INFORMAL | 2 |
| PARTIAL | 1 |
| UNVERIFIED | 5 |
| OPEN | 3 |
| CANDIDATE | 134 |
| KNOWN_RESULT | 2 |
| ALREADY_SOLVED | 12 |
| AMBIGUOUS | 5 |
| SKIPPED | 7 |
| POLICY | 1 |

## Results (SOLVED_* / PARTIAL)

- **[SOLVED_INFORMAL] cclp-ads5-reverse-isoperimetric-abq-negative** — The Cvetic-Gibbons-Kubiznak-Pope reverse isoperimetric inequality R >= 1 holds for every D=5 CCLP black hole (minimal gauged supergravity) with r+ > 0, g >= 0, a^2 g^2 < 1, b^2 g^2 < 1, A > 0 and ANY sign of abq, with equality iff a = b = 0; this settles the open abq < 0 case (CGKP arXiv:1012.2888 Sec. 4.2.3, numerics only). Proof: R^12 = W^3/(27 N^4 Xa^2 Xb^2), W = u+v+w with u,v,w >= 0, AM-GM, and the identity alpha beta Xq Yq - N^4 = q^2[(a^2+b^2)N^2 + a^2 b^2 q^2]; the whole argument is one polynomial identity plus Xa, Xb >= 0. First written proof for either sign (CGKP claimed abq >= 0 unpublished). Found by the §3b verbal probe. (verification: PAPER (independent verifiers): §3b cheap confirm (exact CAS of every step, single-identity certificate, 6e5 exact random samples: CONFIRMED; confirm verifier CORRECT 95%; method re-check NOVEL med-high); 6.1 fidelity MATCHES (stronger than the open case; Xi_a, Xi_b > 0 reading forced by the CCLP metric; source T misprint noted); 6.3 three independent adversarial verifiers CORRECT (confirm 95%, V2 high, V3 95%; V re-derived from the CCLP first law by three of them). NOT formally verified: frozen Lean parent dd3424d8... (open case g>0, abq<0) unsolved; /formalize pending. writeup.tex compiles.) — `problems/cclp-ads5-reverse-isoperimetric-abq-negative/`
- **[SOLVED_INFORMAL] kerr-de-sitter-global-entropy-estimate** — Kerr-de Sitter at fixed J (J=ma/Xi^2, alpha=1/(2 sqrt(2 pi)), u=g^2 S/pi): B + 3tau/2 + 3tau^2/8 + 17u/4 <= 1 on the event-horizon branch with T>0 and its T=0 boundary, equality only at extremal flat Kerr, each coefficient optimal with the other two fixed even for g>0, T>0. The g=0 slice follows from flat Kerr thermodynamics (Lu-Lu arXiv:2507.17812; WSGMReallyAi/lean-small-problems 7e538a9) and the T=0 slice from Mariani-Toldo arXiv:2505.02674; the coupled estimate, certificate and joint optimality are claimed as new. (verification: fidelity MATCHES; reviews 1-3 CORRECT; recheck OPEN (medium confidence; Phys. Rev. D text, INSPIRE, Google Scholar, ADS, zbMATH not accessed); minor presentation and citation fixes after review; writeup.tex not compiled (no LaTeX in container)) — `problems/kerr-de-sitter-global-entropy-estimate/`
- **[PARTIAL] horak-rosa-extended-petersen-class-1** — Horak-Rosa (as restated in arXiv:2411.10046, problem hahn1): every extended Petersen graph XP(4k+1,S), S any k-subset of {1..2k}, is Class 1 - verified for all k = 2..11 (every S; explicit (2k+1)-edge-colouring certificates for all orbit representatives under units x layer swap: 1,3,7,23,52,128,659,1367,4654,29520 orbits; 705,432 subsets at k=11). k >= 12 open. (verification: computation-only. 6.1 fidelity MATCHES the 2024 restatement; original Horak-Rosa 2005 NOT READ. 6.2 novelty NEW (medium). 6.3 k=2..9: independent verifier, CORRECT 99%; k=10,11: second independent verifier with its own fresh streaming checker, all 4654 + 29520 certificates proper and every subset (184,756 / 705,432) covered with its transported colouring re-checked, 12/12 mutants caught, CORRECT 99%. k=11 certificates gitignored (31 MB; regeneration in compute/run3/report.md). Not formalized.) — `problems/horak-rosa-extended-petersen-class-1/`

## Awaiting formalization (manual `mitty formalize <slug>`)

- cclp-ads5-reverse-isoperimetric-abq-negative (SOLVED_INFORMAL)
- kerr-de-sitter-global-entropy-estimate (SOLVED_INFORMAL)
- horak-rosa-extended-petersen-class-1 (PARTIAL)

## Active queue (priority = N³×T)

| slug | status | N | T | prio | tokens | title | source |
|---|---|---|---|---|---|---|---|
| myers-perry-single-spin-thermo-volumetric-inequality | UNVERIFIED | 2 | 0.9 | 7.2 |  | Thermo-volumetric inequality for singly-rotating Myers-Perry black holes (Mann-Pourhassan-Dehghani 2026) | arXiv:2609.14108 (claim after eq. 50; Result 2) |
| kerr-newman-polar-view-size-inequalities | UNVERIFIED | 2 | 0.6 | 4.8 | 1020272 | kerr-newman-polar-view-size-inequalities | arXiv paper; conjecture verified by numerical contour plots  |
| kerr-newman-hod-orbital-period-bound | UNVERIFIED | 2 | 0.5 | 4.0 |  | kerr-newman-hod-orbital-period-bound | arXiv paper; conjecture (Hod 2011) checked numerically for K |
| kerr-newman-lyapunov-entropy-bound | UNVERIFIED | 2 | 0.5 | 4.0 |  | kerr-newman-lyapunov-entropy-bound | arXiv paper; proposed bound 'confirmed' (no proof given) for |
| depolarizing-output-majorization | OPEN | 3 | 0.1 | 2.7 | 161773 | depolarizing-output-majorization | arXiv paper conjecture (quant-ph) |
| refined-bmv-lower-bound | OPEN | 3 | 0.05 | 1.35 | 329071 | refined-bmv-lower-bound | arXiv paper (math.RA, quantum-stat-mech motivated) 'open' ca |
| emd-black-hole-entropy-bound-z3 | UNVERIFIED | 1 | 0.85 | 0.85 | 1762949 | emd-black-hole-entropy-bound-Z3 | arXiv paper; explicit 2-variable inequality verified only by |
| keplerian-distance-max-12-stationary-points-3d | OPEN | 3 | 0.03 | 0.81 | 217962 | keplerian-distance-max-12-stationary-points-3d | Albouy-Cabral-Santos list, Problem 8 (math-ph) |

## Token use by role/model

| agent | pass | model | dispatches | tokens | escalations | shadow |
|---|---|---|---|---|---|---|
| lit-checker | recheck | codex-default | 2 | 2885915 | 0 | 0 |
| lit-checker | novelty | opus | 10 | 1242149 | 0 | 0 |
| lit-checker | triage | sonnet | 37 | 1094089 | 0 | 0 |
| lit-checker | recheck | opus | 3 | 559689 | 0 | 0 |
| verifier | fidelity | codex-default | 2 | 431735 | 0 | 0 |
| formalizer | targets | opus | 2 | 349117 | 0 | 0 |
| prober | probe | opus | 4 | 313049 | 0 | 0 |
| lit-checker | novelty-global | opus | 2 | 253905 | 0 | 0 |
| solver | round1-A-roots-xy | opus | 1 | 146789 | 0 | 0 |
| verifier | fidelity | opus | 2 | 138210 | 0 | 0 |
| solver | round1-B-zchain | opus | 1 | 125699 | 0 | 0 |
| verifier | review-3 | opus | 2 | 121303 | 0 | 0 |
| verifier | review-2 | opus | 2 | 121146 | 0 | 0 |
| verifier | review-1 | opus | 2 | 112404 | 0 | 0 |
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
| **total** | | | 94 | 9057002 | 0 | 0 |

## Other (stalled / rejected / trivial / already solved / candidates / skipped)

| slug | status | title | note |
|---|---|---|---|
| agrawal-conjecture-counterexample | CANDIDATE | agrawal-conjecture-counterexample | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| avoidability-index-6-pattern | CANDIDATE | avoidability-index-6-pattern | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| barbeau-prime-reciprocal-product | CANDIDATE | barbeau-prime-reciprocal-product | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| berge-fulkerson | CANDIDATE | berge-fulkerson | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| binary-determinant-spectrum | CANDIDATE | binary-determinant-spectrum | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| binomial-least-prime-factor-exceptions | CANDIDATE | binomial-least-prime-factor-exceptions | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| bmp-erdos-integral-8-points-general-position | CANDIDATE | bmp-erdos-integral-8-points-general-position | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| bmp-erdos-szekeres-es7 | CANDIDATE | bmp-erdos-szekeres-es7 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| bmp-halving-lines-h28 | CANDIDATE | bmp-halving-lines-h28 | triage 2026-12-22: Statement precise; it is the next case of the h(n) table, so N=2 for the case (parent k-set problem is 4-5). No later resolution seen. The un |
| calbet-two-families-intersection-two | CANDIDATE | calbet-two-families-intersection-two | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| cambie-list-packing-exceeds-choosability-plus-one | CANDIDATE | cambie-list-packing-exceeds-choosability-plus-one | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| cambie-planar-bipartite-cubic-3-lists-two-disjoint-colourings | CANDIDATE | cambie-planar-bipartite-cubic-3-lists-two-disjoint-colourings | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| casas-alvero | CANDIDATE | casas-alvero | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| central-binomial-coprime-105 | CANDIDATE | central-binomial-coprime-105 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| convex-polygon-vertex-distinct-distances | CANDIDATE | convex-polygon-vertex-distinct-distances | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| conway-99-graph | CANDIDATE | conway-99-graph | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| conway-thrackle-conjecture | CANDIDATE | conway-thrackle-conjecture | triage 2026-12-22: Statement is faithful (parent conjecture, max edges = n). The listed partial results are already stale: four bound improvements between Oct a |
| covering-system-moduli-p-minus-1 | CANDIDATE | covering-system-moduli-p-minus-1 | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| cqc-conjecture-2x3 | CANDIDATE | cqc-conjecture-2x3 | 2026-12-10 triage OPEN-CANDIDATE (med), DEPRIORITIZED (heavy novelty pass deferred). arXiv:2608.14806 latest version (2026-12-05) says 2x3 open. Partial: Zenodo |
| dag-equal-linear-extensions-cequalsp | CANDIDATE | dag-equal-linear-extensions-cequalsp | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| distance-multiplicities-1-to-n-1-general-position | CANDIDATE | distance-multiplicities-1-to-n-1-general-position | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| dniester-1-126-slinko-min-dim-nonspecial-jordan | CANDIDATE | dniester-1-126-slinko-min-dim-nonspecial-jordan | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| dniester-2-54-kostrikin-orthogonal-decomposition-sl6 | CANDIDATE | dniester-2-54-kostrikin-orthogonal-decomposition-sl6 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| dniester-2-91-slinko-min-dim-nilpotent-exceptional-jordan | CANDIDATE | dniester-2-91-slinko-min-dim-nilpotent-exceptional-jordan | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| earth-moon-biplanar-chromatic | CANDIDATE | earth-moon-biplanar-chromatic | triage 2026-12-22: The recorded question asks for the exact maximum, which also needs an upper bound that no computation gives. Even improving the lower bound t |
| edge-coloring-complete-geometric-graphs | CANDIDATE | edge-coloring-complete-geometric-graphs | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| edge-unfolding-polycubes | CANDIDATE | edge-unfolding-polycubes | triage 2026-12-22: The statement is precise and matches the named problem. A negative answer is finitely checkable, but proving that one candidate has no unfold |
| erdos-clique-building-game-blue-wins | CANDIDATE | erdos-clique-building-game-blue-wins | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-faber-lovasz-small-n | CANDIDATE | erdos-faber-lovasz-small-n | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-furedi-loebl-sos-trees-small-n | CANDIDATE | erdos-furedi-loebl-sos-trees-small-n | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-gyarfas-power-of-two-cycle | CANDIDATE | erdos-gyarfas-power-of-two-cycle | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-hypercube-c4-free-half | CANDIDATE | erdos-hypercube-c4-free-half | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-min-diameter-equilateral-triangle | CANDIDATE | erdos-min-diameter-equilateral-triangle | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-nesetril-strong-chromatic-index | CANDIDATE | erdos-nesetril-strong-chromatic-index | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-rousseau-sparse-halves-triangle | CANDIDATE | erdos-rousseau-sparse-halves-triangle | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-selfridge-tau-max | CANDIDATE | erdos-selfridge-tau-max | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| erdos-straus-consecutive-product-divisibility | CANDIDATE | erdos-straus-consecutive-product-divisibility | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| factor-difference-sets-intersection | CANDIDATE | factor-difference-sets-intersection | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| graceful-tree | CANDIDATE | graceful-tree | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| graham-folkman-graph-under-100-vertices | CANDIDATE | graham-folkman-graph-under-100-vertices | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| great-circle-arrangement-3-colorability | CANDIDATE | great-circle-arrangement-3-colorability | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| green-16-ruzsa-x-3y-2z-2w | CANDIDATE | green-16-ruzsa-x+3y=2z+2w | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-20-ellenberg-isosceles-free-grid | CANDIDATE | green-20-ellenberg-isosceles-free-grid | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-21-rado-three-variable-sharp-constant | CANDIDATE | green-21-rado-three-variable-sharp-constant | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-27-no-unique-sums-zp | CANDIDATE | green-27-no-unique-sums-zp | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-33-additive-basis-zq-sqrt2 | CANDIDATE | green-33-additive-basis-zq-sqrt2 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-35-autoconvolution-cinfty | CANDIDATE | green-35-autoconvolution-cinfty | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-40-linear-covering-codes-f2 | CANDIDATE | green-40-linear-covering-codes-f2 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-61-erdos-newman-squares | CANDIDATE | green-61-erdos-newman-squares | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-68-four-on-a-line-fp2 | CANDIDATE | green-68-four-on-a-line-fp2 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-72-no-three-in-line-2n | CANDIDATE | green-72-no-three-in-line-2n | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| green-75-kupitz-perles-balanced-line | CANDIDATE | green-75-kupitz-perles-balanced-line | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| guy-c8-distinct-subset-sums-a11 | CANDIDATE | guy-c8-distinct-subset-sums-a11 | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| guy-d21-perfect-triangle | CANDIDATE | guy-d21-perfect-triangle | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| gyarfas-3-colour-6-chromatic-monochromatic-p3 | CANDIDATE | gyarfas-3-colour-6-chromatic-monochromatic-P3 | triage 2026-12-22: The statement is faithful (AimPL 1.04 as quoted in repo; here P_3 means 3 edges). It is the single remaining colour case, so N=3 holds. A yes |
| haxell-cycles-plus-k4s-4-colourable | CANDIDATE | haxell-cycles-plus-K4s-4-colourable | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| heesch-number-7 | CANDIDATE | heesch-number-7 | triage 2026-12-22: Open in the plane. Recorded definition is loose (Heesch number is about coronas of a patch, not a tiling of the plane) and should say Euclide |
| hoffman-singleton-decomposition-k50 | CANDIDATE | hoffman-singleton-decomposition-K50 | Six disjoint copies found and verified here on 2026-12-22 (compute/report.md), but already public since 2026-12-08: a rediscovery, not new. Seven copies remains |
| independence-sequence-trees-unimodal | CANDIDATE | independence-sequence-trees-unimodal | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| intersecting-ap-families | CANDIDATE | intersecting-ap-families | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| johnson-graph-j2k-k-chromatic | CANDIDATE | johnson-graph-J2k-k-chromatic | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| johnson-wickes-six-permutations-shatter-triples | CANDIDATE | johnson-wickes-six-permutations-shatter-triples | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kerr-lyapunov-surface-gravity-overall-bound | CANDIDATE | kerr-lyapunov-surface-gravity-overall-bound | discovered by scout |
| kobon-triangles-k18 | CANDIDATE | kobon-triangles-k18 | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kourovka-12-55-mann-number-of-p-groups-monotone | CANDIDATE | kourovka-12-55-mann-number-of-p-groups-monotone | triage 2026-12-22: The finite part is routine and already done; the remaining cases n>=8 need classification data that does not exist. The annotation 'yes if p> |
| kourovka-14-44-kazarin-sangroniz-class-number-coprime-product | CANDIDATE | kourovka-14-44-kazarin-sangroniz-class-number-coprime-product | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-14-74-pyber-class-number-sylow-product | CANDIDATE | kourovka-14-74-pyber-class-number-sylow-product | triage 2026-12-22: Statement matches the Notebook text verbatim and N=3 (curated list, little literature). A proof must cover all solvable groups and all almost |
| kourovka-15-29-mann-p-group-iso-aut | CANDIDATE | kourovka-15-29-mann-p-group-iso-aut | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kourovka-15-99-number-of-groups-of-order-n-surjective | CANDIDATE | kourovka-15-99-number-of-groups-of-order-n-surjective | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-16-3-arad-distinct-class-sizes | CANDIDATE | kourovka-16-3-arad-distinct-class-sizes | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-16-4-arad-product-of-classes-simple | CANDIDATE | kourovka-16-4-arad-product-of-classes-simple | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-18-56-cutolo-2-groups-core-index | CANDIDATE | kourovka-18-56-cutolo-2-groups-core-index | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-19-108-wilde-p-group-character-zero | CANDIDATE | kourovka-19-108-wilde-p-group-character-zero | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-20-113-vaughan-lee-schur-multiplier-exponent | CANDIDATE | kourovka-20-113-vaughan-lee-schur-multiplier-exponent | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-20-115-wilde-character-zero-order | CANDIDATE | kourovka-20-115-wilde-character-zero-order | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kourovka-20-21-verret-normal-subgroups-index-12 | CANDIDATE | kourovka-20-21-verret-normal-subgroups-index-12 | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kourovka-20-50-lytkina-involutions-xy4 | CANDIDATE | kourovka-20-50-lytkina-involutions-xy4 | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kourovka-20-51-machale-odd-order-class-number | CANDIDATE | kourovka-20-51-machale-odd-order-class-number | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kourovka-20-52-machale-order-minus-classes | CANDIDATE | kourovka-20-52-machale-order-minus-classes | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| kourovka-20-99-sun-disjoint-cosets-gcd | CANDIDATE | kourovka-20-99-sun-disjoint-cosets-gcd | triage 2026-12-22: Full conjecture contains the residue-class case, open since the 1990s-2000s beyond k=20; counterexample search in small groups is unlikely to |
| kourovka-21-109-qian-derived-length-codegrees | CANDIDATE | kourovka-21-109-qian-derived-length-codegrees | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-21-25-sylow-2-generation-simple | CANDIDATE | kourovka-21-25-sylow-2-generation-simple | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-21-89-partitions-divide-factorial | CANDIDATE | kourovka-21-89-partitions-divide-factorial | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-21-93-herzog-schonheim | CANDIDATE | kourovka-21-93-herzog-schonheim | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kourovka-4-13-berkovich-noninner-automorphism | CANDIDATE | kourovka-4-13-berkovich-noninner-automorphism | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| krenn-gu-ghz-graph-conjecture | CANDIDATE | krenn-gu-ghz-graph-conjecture | discovered by scout |
| kusner-l1-equilateral-dim7 | CANDIDATE | kusner-l1-equilateral-dim7 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| leader-long-antipodal-geodesic-one-colour-change | CANDIDATE | leader-long-antipodal-geodesic-one-colour-change | triage 2026-12-22: No claim on the geodesic statement in arXiv, web or GitHub searches. The 2026 Norine proofs give walks/paths of unrestricted length. Unrestri |
| lee-yang-first-zero-covering-conjecture | CANDIDATE | lee-yang-first-zero-covering-conjecture | discovered by scout |
| lonely-runner-16 | CANDIDATE | lonely-runner-16 | triage 2026-12-22: The recorded 'first open case' is stale: 16 runners and beyond are claimed. The claims are not refereed and not fully formally checked, but a |
| luzar-sotak-finitely-many-non-2-homogeneous-bridgeless-cubic | CANDIDATE | luzar-sotak-finitely-many-non-2-homogeneous-bridgeless-cubic | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| mattiolo-5-edge-connected-5-regular-class-2 | CANDIDATE | mattiolo-5-edge-connected-5-regular-class-2 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| mattiolo-poorly-matchable-5-edge-connected-5-graph | CANDIDATE | mattiolo-poorly-matchable-5-edge-connected-5-graph | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| max-stabilizer-renyi-entropy-two-qudits | CANDIDATE | max-stabilizer-renyi-entropy-two-qudits | 2026-12-10 triage OPEN-CANDIDATE (med), DEPRIORITIZED (heavy novelty pass deferred). d=3 claim Pi2 >= 17/81: best rigorous bound 0.203065 via degree-14 exact ra |
| meir-moser-reciprocal-rectangles | CANDIDATE | meir-moser-reciprocal-rectangles | triage 2026-12-22: The statement is faithful to the full Meir-Moser perfect-packing problem. The scouts' route (make m0 explicit, then pack the prefix) is alrea |
| monochromatic-empty-triangles | CANDIDATE | monochromatic-empty-triangles | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| most-circular-partition-of-square | CANDIDATE | most-circular-partition-of-square | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| murty-simon-diameter-2-critical | CANDIDATE | murty-simon-diameter-2-critical | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| nc0-3-permutation-complexity | CANDIDATE | nc0-3-permutation-complexity | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| odd-covering-system | CANDIDATE | odd-covering-system | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| one-third-two-thirds-conjecture | CANDIDATE | one-third-two-thirds-conjecture | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| partition-n-two-sets-avoid-monotone-3ap | CANDIDATE | partition-N-two-sets-avoid-monotone-3ap | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| perfect-1-factorization-k64 | CANDIDATE | perfect-1-factorization-K64 | GitHub sweep 2026-12-22: no K64 claim found; github.com/LiRunGuo/k76-p1f claims K76 (2026-12-21), so neighbouring orders are being worked on now. |
| pierce-expansion-length | CANDIDATE | pierce-expansion-length | triage 2026-12-22: The recorded statement is an open-ended 'how big' question with a subjective 'significant improvement' prize ($200, below the N=5 threshold), |
| pointed-pseudotriangulations-vs-triangulations | CANDIDATE | pointed-pseudotriangulations-vs-triangulations | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| product-of-linear-polynomials-nlogn | CANDIDATE | product-of-linear-polynomials-nlogn | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| quantum-w2-monotonicity-qutrit | CANDIDATE | quantum-w2-monotonicity-qutrit | Triage (sonnet) 2026-12-10: PARTIALLY SOLVED. General conjecture (all N) disproved by Muller-Hermes arXiv:2211.11713 (missed by scout); qutrit N=3 (and N=4) cas |
| quartic-rationally-derived-polynomial | CANDIDATE | quartic-rationally-derived-polynomial | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| rajnik-half-flow-pair-conjecture | CANDIDATE | rajnik-half-flow-pair-conjecture | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| ramsey-c4-star | CANDIDATE | ramsey-c4-star | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| randomized-vs-quantum-query-gap-total-functions | CANDIDATE | randomized-vs-quantum-query-gap-total-functions | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| real-3qubit-cz-count | CANDIDATE | real-3qubit-cz-count | discovered by scout |
| rectangling-a-rectangle-rational | CANDIDATE | rectangling-a-rectangle-rational | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| reflexivity-of-point-sets | CANDIDATE | reflexivity-of-point-sets | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| regular-pentagon-faced-sphere-polyhedra | CANDIDATE | regular-pentagon-faced-sphere-polyhedra | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| rolling-die-labeled-board-complexity | CANDIDATE | rolling-die-labeled-board-complexity | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| seymour-second-neighbourhood | CANDIDATE | seymour-second-neighbourhood | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| shannon-capacity-c7 | CANDIDATE | shannon-capacity-C7 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| sidon-with-one-exception | CANDIDATE | sidon-with-one-exception | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| sierpinski-2k3l-covering | CANDIDATE | sierpinski-2k3l-covering | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| simplexity-of-cube | CANDIDATE | simplexity-of-cube | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| star-chromatic-index-subcubic | CANDIDATE | star-chromatic-index-subcubic | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| strong-edge-colouring-delta-4 | CANDIDATE | strong-edge-colouring-delta-4 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| szemeredi-distinct-distances-no-three-collinear | CANDIDATE | szemeredi-distinct-distances-no-three-collinear | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| szymanski-hypercube-routing-n5 | CANDIDATE | szymanski-hypercube-routing-n5 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| three-longest-paths-common-vertex | CANDIDATE | three-longest-paths-common-vertex | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| triangle-free-5n-bipartite-n2 | CANDIDATE | triangle-free-5n-bipartite-n2 | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| triangle-into-n-congruent-triangles | CANDIDATE | triangle-into-n-congruent-triangles | scouted 2026-11-27 by Kogaion (archive/kogaion), whose literature check left it open |
| tuza-type-a-order-complexity | CANDIDATE | tuza-type-A-order-complexity | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| ulyanov-bicritical-snarks-almost-group-connected | CANDIDATE | ulyanov-bicritical-snarks-almost-group-connected | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| unfair-01-polynomial-conjecture | CANDIDATE | unfair-01-polynomial-conjecture | triage 2026-12-22: Correct statement of the known conjecture. The scouts' 'extend verification to 40+' is already done (45), and each further degree costs expon |
| union-closed-sets | CANDIDATE | union-closed-sets | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| vertex-pi-floodlights | CANDIDATE | vertex-pi-floodlights | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| word-representable-rep-number-above-half-n | CANDIDATE | word-representable-rep-number-above-half-n | scouted 2026-11-27 by Kogaion (archive/kogaion) |
| kerr-de-sitter-entropy-specific-heat-y4 | KNOWN_RESULT | kerr-de-sitter-entropy-specific-heat-Y4 | **The original Y₄ inequality is an elementary corollary of published results.** I found no earlier explicit analytic proof of Appendix C, but the requisite comp |
| q-deformed-commutator-traceless-bound | KNOWN_RESULT | q-deformed-commutator-traceless-bound | 2026-12-10 6.2 novelty re-check (heavy): the Mitty Conj-2 refutation is correct (820>810 at q=-2 confirmed) but an EASY COROLLARY / elementary: a diagonal pair  |
| appt-max-purity-4xn | ALREADY_SOLVED | appt-max-purity-4xn | Novelty (opus) 2026-12-10: SOLVED (high). Lit-checker independently re-derived the 4 cuts and 225 extreme rays in exact arithmetic and confirmed the max for n=4 |
| centered-cocircular-cc-newtonian-n7 | ALREADY_SOLVED | centered-cocircular-cc-newtonian-n7 | Novelty (opus) 2026-12-10: SOLVED (claimed, formally verified by third party, unrefereed, AI-assisted). Not on arXiv; found via GitHub code search. Statement.le |
| euclid-infinitude-of-primes | ALREADY_SOLVED | Infinitude of primes | Euclid, Elements IX.20 proves the exact statement. Attack concluded at the literature check. |
| euclid-infinitude-of-primes-claude | ALREADY_SOLVED | Infinitude of primes (Claude Code backend run) | Claude Code backend rerun of euclid-infinitude-of-primes for backend comparison. Attack concluded at the literature check. |
| kamatchi-arumugam-distance-antimagic | ALREADY_SOLVED |  | PARTIAL -> ALREADY_SOLVED (refuted): AI-venue sweep 2026-12-10 (problems/_sweeps/ai-venue-sweep-2026-12-10.md) found a public disproof of the conjecture as stat |
| kourovka-20-49-lucchini-2-generated-exponent | ALREADY_SOLVED | kourovka-20-49-lucchini-2-generated-exponent | Claimed settled by an unrefereed preprint. triage 2026-12-22: A three-day-old preprint answers the exact recorded question in the negative. I read the abstract, |
| kourovka-20-78-qian-codegree-element-order | ALREADY_SOLVED | kourovka-20-78-qian-codegree-element-order | Claimed settled by an unrefereed preprint. triage 2026-12-22: The preprint states and claims to prove exactly the recorded statement. I read its introduction, t |
| milne-steering-ellipsoid-chsh-bound | ALREADY_SOLVED | milne-steering-ellipsoid-chsh-bound | 2026-12-10 heavy novelty pass: Conjecture 1 of arXiv:1404.3951 (beta <= max(2 sqrt(2(1-c)),2)) proved via s1^2+s2^2 <= 1+2 delta, delta(rho) = (1-b^2) delta(can |
| milne-steering-ellipsoid-fef-bound | ALREADY_SOLVED | milne-steering-ellipsoid-fef-bound | 2026-12-10 heavy novelty pass: Conjecture 2 of arXiv:1404.3951 (f <= 1 - c/2) proved via rho <= (2-c)(1 x rho_B) (top-eigenpair argument on the canonical state, |
| planar-keplerian-distance-at-most-10-critical-points | ALREADY_SOLVED | planar-keplerian-distance-at-most-10-critical-points | 2026-12-10 triage lit-check: REFUTED in the literature. GBG 2023 (arXiv:2305.13900 Sect. 7) prove <=12 and only informally believe 10 is the max; Goel gives an  |
| q-deformed-bw-f-function-cq | ALREADY_SOLVED | q-deformed-bw-f-function-cq | 2026-12-10 heavy novelty pass: conjecture of arXiv:2208.10005 (Re<[B,A],[B,A]_q> <= c(q)||A||^2||B||^2, all n, complex, all real q) proved in Lean; lit-checker  |
| spin-alignment-conjecture-n3 | ALREADY_SOLVED | spin-alignment-conjecture-n3 | 2026-12-10: one heavy adversarial verifier (external_claim_review.md) found the external argument CORRECT for n=3 (~85%), minor presentation issues only, numeri |
| bmp-rectilinear-crossing-number-k28 | AMBIGUOUS | bmp-rectilinear-crossing-number-k28 | Unclear whether still open: an unrefereed repository claims cr(K_28)=7234 with a Lean theorem that uses native_decide. We have not built or audited it. Papers t |
| green-24-affine-copies-013 | AMBIGUOUS | green-24-affine-copies-013 | triage 2026-12-22: A public claim of exactly the asymptotic statement, with a reported Lean certificate, predates today by about three months. Formal statement  |
| green-70-big-line-big-clique-next-case | AMBIGUOUS | green-70-big-line-big-clique-next-case | Public unrefereed claim seen in a GitHub search listing, not opened or audited. |
| kourovka-18-117-shumyatsky-coprime-commutators | AMBIGUOUS | kourovka-18-117-shumyatsky-coprime-commutators | Public unrefereed claim seen in a GitHub search listing, not opened or audited. |
| lyapin-5-1-power-semigroups-finite-tamura | AMBIGUOUS | lyapin-5-1-power-semigroups-finite-tamura | triage 2026-12-22: Exact recorded question (finite semigroups, full power semigroup) answered four days ago; statement is faithful to Lyapin's Notebook arXiv:26 |
| acs-nbody-problems-10-11-13-14-16 | SKIPPED | acs-nbody-problems-10-11-13-14-16 | scout flagged as apparently solved: P10: claimed proved arXiv:2609.35632 (Sep 2026). P11: claimed answered arXiv:2611.06465 (Nov 2026). P13: Moczurad-Zgliczyńsk |
| albouy-moeckel-pfaffian-collinear-cc | SKIPPED | albouy-moeckel-pfaffian-collinear-cc | scout flagged as apparently solved: Ferrario (v2 Sep 2026): proved for even n ≤ 14 for decreasing log-convex V. W. Johnson, arXiv:2610.24371 (Oct 2026) 'Pfaffia |
| benguria-loss-ovals | SKIPPED | benguria-loss-ovals | scout flagged as apparently solved: Open per Linde (May 2025; bound 0.81). Claimed solved: Chitour-Denzler-Jean-Trélat 'Solution of the Ovals problem' arXiv:250 |
| exner-equilateral-polygon-m-diagonals | SKIPPED | exner-equilateral-polygon-m-diagonals | scout flagged as apparently solved: Resolved: Exner, 'Necklaces with interacting beads' (math-ph/0508061, 2005) proves the p≤2 chord inequalities globally (Theo |
| holevo-utkin-lp-zero-sum | SKIPPED | holevo-utkin-lp-zero-sum | scout flagged as apparently solved: Proved for d=3 in source (Mar 2026); CLAIMED PROVED for all d≥4 in arXiv:2605.05243 'Proof of the Holevo-Utkin conjecture on |
| polya-szego-polygonal-faber-krahn | SKIPPED | polya-szego-polygonal-faber-krahn | scout flagged as apparently solved: Reduced to finitely many certified computations (Bogosel-Bucur 2022); local minimality n=5,6 validated (arXiv:2406.11575); m |
| weighted-bottcher-wenzel-conjectures | SKIPPED | weighted-bottcher-wenzel-conjectures | scout flagged as apparently solved: (14) proved by T. Suzuki arXiv:2611.28196 (Nov 2026) and independently Shikunov (preprint Sep 2026); (15) proved by Liu and  |
| _policy | POLICY |  | 2026-12-05 (user instruction): discovery DISABLED. No scout rounds and no new problem registration. Effort goes only to the existing registry (UNVERIFIED verifi |
