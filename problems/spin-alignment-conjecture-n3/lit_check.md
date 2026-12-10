TRIAGE (standard tier)

VERDICT: SURVIVES TRIAGE (would be OPEN; needs heavy novelty pass). Not declared OPEN.
CITATION(S): Leditzky-Leung-Siddhu-Smith-Smolin arXiv:2202.08380 (source); Alhejji-Knill arXiv:2307.06894 (CMP 405, 119, 2024); Alhejji arXiv:2410.18254; Song-Chen arXiv:2603.25410 (J. Math. Phys. 67, 112202, 2026); Alhejji-Kelson-Packer arXiv:2607.07913.
WHAT REMAINS OPEN: the entropy version for n>=3 (general Q, general omega_M). No proof or counterexample of the entropy version found.
BEST KNOWN BOUNDS/PARTIAL RESULTS:
- n=1, n=2 resolved (2410.18254, 2-letter level).
- Alhejji-Knill: Schatten integer norms, classical omega_M, two-term cases.
- 2603.25410: the strong majorization version is false for 3 qubits. The entropy version is not violated.
- 2607.07913: separable Ky Fan majorization for a sum of 2 tensor products. The abstract says it fails in general for sums of 3 or more tensor products of 3 or more PSD operators. This supports the view that majorization routes to n=3 are blocked.
QUERIES RUN (all 2026-12-10):
- Web: "spin alignment conjecture quantum channels Leditzky Leung Siddhu Smith Smolin proof"
- Web: "spin alignment" conjecture proof entropy minimization platypus channel 2026 arXiv
- Semantic Scholar API: citations of arXiv:2202.08380, about 35 citing papers listed through 2026-11-30. Titles scanned. Abstracts read for 2607.07913, 2603.25410, 2409.03927, 2609.14031.
- arXiv API: all:"spin alignment" AND all:conjecture, sorted by date. Nothing new beyond the above.
NOT DONE: zbMATH, Google Scholar, GitHub/Zenodo AI-claim search, erdosproblems-style trackers (not applicable), the 2609.37240 reference in the scout record (not retrieved). Check these in the heavy pass.
SOURCES CHECKED:
- arxiv.org/abs/2603.25410: strong version false at n=3; entropy version not violated.
- arxiv.org/abs/2607.07913: majorization limits (see above).
- arxiv.org/abs/2409.03927 and 2609.14031: unrelated to resolution.
- Other citing titles (2605.17418 platypus experiment, 2511.16299, etc.) were not opened. Titles suggest none resolves the conjecture.
NOTES:
- Statement drift: the scout statement matches the source's (91)/(92) (s<=1/2, omega_M = |1><1|^{⊗|M|}).
- "Resolved to the 2-letter level" in 2410.18254 concerns additivity of coherent information for platypus channels, which is the n=2 case of the conjecture.
- The scout cited "2609.37240" for open status. I did not verify that ID. The citation list shows nothing at that number.
- Tractability: the majorization routes are blocked (2603.25410, 2607.07913). A proof would need entropy-specific arguments. Numerical counterexample search in 3 qubits is feasible.
SUGGESTED N=4, T=0.3 (open, active, specialist-hard; numerics are cheap).

---

NOVELTY (heavy tier)

VERDICT: AMBIGUOUS. This is not OPEN. A public, unrefereed, AI-assisted argument dated 2026-12-03 claims the n=3 case. It proves the stronger log-determinant comparison, in any local dimension. My reading of that argument found no gap. If it holds, the target is SOLVED (unrefereed). Confidence that the problem is still open in the peer-reviewed literature: high. Confidence that an n=3 proof would be novel: low.

CITATION(S):
- n1stal/conjecture-lab (GitHub), research/spin-alignment.md, "Spin alignment: living research log, Updated 3 December 2026". The file says it is AI-assisted and not peer-reviewed. The working argument is "2. At most three entangled retained contributions per site". Its final sentence: "In particular this covers all instances on at most three sites, in arbitrary local dimension." The claimed inequality is det(tI+H) >= det(tI+H_0) for all t>0. This implies S(H) >= S(H_0) by integrating log(1+x/t) over t. I checked that reduction myself. The file's overall label is "Status: open", which refers to general n. It is not Lean-checked.
  URL: https://github.com/n1stal/conjecture-lab/blob/main/research/spin-alignment.md
- Same repo, research/spin-singleton-exact/ (PROOF-SINGLETON.md, SOURCE-AUDIT.md), 2026-12-03, Lean-checked: an exact entropy minimum, for all n, when every branch has at most one noisy (erased) qubit. At n=3 this covers weights on {123},{12},{13},{23} only. Note: spin-alignment.md describes the scope as "retained mask has at most one qubit", which contradicts the PROOF and SOURCE-AUDIT files. Those two say at most one erased site.
- Song-Chen arXiv:2603.25410 (J. Math. Phys. 67, 112202 (2026)). Read in full (v1). Q = I/2 counterexample to the strong (majorization) version at n=3. Remark eq.(12): the entropy version is NOT violated (2.064 > 1.792 bits). They propose Conjecture 2 (compatible marginals) and prove it for Q = I/2 with weight on the 2-subsets. Nothing on the entropy version at n=3. I could not read the JMP published version (pubs.aip.org is blocked here). Only v1 is on arXiv.
- Alhejji-Kelson-Packer arXiv:2607.07913 (math.RA). Read the abstract, introduction and section list. It proves separable Ky Fan majorization for a sum of TWO n-fold tensor products. Section 4 gives a counterexample for 3 or more summands with 3 or more factors. It does not treat entropy at n=3; it cites Song-Chen.
- Scout reference "2609.37240": VERIFIED to exist. It is Song, Wang, Tomamichel, Fang, "Approximate majorization and high-order capacity of quantum depolarizing channels" (v1 2026-09-29, v2 2026-11-13). p.2 says the depolarizing majorization conjecture "is a special case of the stronger spin-alignment conjecture [AK24]. Although a counterexample to the latter was constructed recently [SC26], this does not rule out conjecture (2) for n>=3". It is about a different (depolarizing) conjecture. It does not cite 2202.08380, which is why the triage citation list missed it. It does not prove or disprove the entropy version.

WHAT REMAINS OPEN (peer-reviewed literature): the entropy version (91)-(92) for n>=3, including n=3 qubits. Nothing in the refereed literature or arXiv resolves it. The only resolution claim is the GitHub log above, which is unreviewed.

BEST KNOWN BOUNDS/PARTIAL RESULTS:
- n=1: Schur concavity. n=2: Alhejji 2410.18254 (Ann. Henri Poincare 2025/26). It gives majorization, hence entropy, in any dimension.
- Alhejji-Knill 2307.06894 (CMP 405, 119): integer Schatten norms, classical omega_M, two-term cases.
- Strong majorization version is false at n=3 (Song-Chen). Separable Ky Fan majorization fails for 3 or more summands (AKP 2607.07913).
- Compatible-marginal Conjecture 2 (a different statement) at n=3, all weights, all qubit Q: claimed in an AI-assisted working note, GitHub Steve11ex/compatible-spin-alignment. Lean coverage is partial; the paper proofs are not refereed. This does NOT imply the original problem, which allows incompatible omega_M.
- Alhejji-Knill's Sec. VI open question 1 (word-trace domination implies fractional Schatten norms) is refuted with a 3x3 diagonal example: yuxuanzhang1995.github.io/_agentic/op1-schatten.md, archived on Zenodo, DOI 10.5281/zenodo.22969546, "Agentic Proofs for QIQC". The same domination-implies-norms counterexample is in the-omega-institute/trureturing (Lean). So the Alhejji-Knill word-trace route to entropy is closed.
- Ahmed-Smith-Wu arXiv:2603.23417: a generalized spin-alignment conjecture (two-block). They prove n=1 and Renyi-2 only. Their text says proving the von Neumann version for arbitrary tensor powers "is an important open problem".
- Fang et al. arXiv:2510.04527 assumes the conjecture (SAC) as a hypothesis.

My assessment of the conjecture-lab item-2 argument (reading only; this is not a verification):
(a) At a site A, C := tI + (erased at A) + (product-at-A retained terms) <= I (x) D, where D = tI + lambda_max(Q) B_e + sum_P B_i. Hence det(C+K_E) >= det C * det(I + K_E'), with K_E' whitened by I (x) D^{-1/2}.
(b) det C >= det C_aligned. This is item 1: the Gram of K' is a correlation Schur multiplier applied to the Gram of Tr_A K'. That map is unital and trace-preserving, so majorization and the concavity of log(1+x) give the bound.
(c) Because the whitening is the identity on A, det(I+K_E') depends only on X = sum_a v_a v_a^*, where v_a = (+)_j phi_{j,a} lies in the direct sum of the branches' rest spaces. X is PSD with m constraints Tr X_jj = 1. Concavity puts the minimum at an extreme point. The Barvinok-Pataki bound (complex case) gives rank r with r^2 <= m, so m <= 3 forces rank 1, i.e. psi_j = alpha (x) u_j.
(d) Factorising in Q's eigenbasis gives exactly the A-aligned configuration.
At n=3, each site lies in exactly 3 possibly-entangled branches ({AB},{AC},{ABC}). Iterating over A, B, C keeps the count at 3 or less. Mixed omega_M reduce to pure states by concavity of log det, with one pure state per subset. I found no gap. A verifier must still check steps (c) and the iteration in full.

Numerical sanity check (numpy only; scipy is absent from the environment and .venv does not exist):
- The Song-Chen example satisfies det(tI+H) >= det(tI+H0) on 40 log-spaced values of t in [1e-4, 10]. The minimum gap is 3.3e-4.
- Stochastic hill-climbing found no violation of the log-det or entropy comparison: 60 instances with 3 qubits and 15 with 3 qutrits, random mu, random Q, and t in [1e-3, 1]. The minimum gaps were about +1e-6 (qubits), approaching equality at alignment, and +7e-3 (qutrits).
- This is weak evidence only. The scripts are in /tmp/claude-0/s/446822524599/scratchpad/num/ (ld2.py, ld3.py), which is not durable.

QUERIES RUN (all 2026-12-10):
- arXiv API: id_list=2609.37240 (found, see above).
- arXiv API: all:"spin alignment" sorted by date, 40 results (all physics/astro except known ones).
- arXiv API: all:platypus AND all:alignment; abs:"spin alignment problem"; abs:"spin alignment conjecture"; abs:alignment AND abs:majorization AND abs:tensor; abs:"separable Ky Fan".
- arXiv API: id_list=2603.25410,2307.06894,2410.18254 (version / journal_ref check). id_list=2607.28061,2607.27116,2611.40660,2612.05246 (abstracts).
- arXiv PDF full-text grep for spin.alignment|platypus|Leditzky|Alhejji: 2609.37240, 2603.25410, 2607.07913, 2607.28061, 2607.27116, 2612.05246, 2611.40660, 2603.23417, 2510.04527.
- Semantic Scholar API, forward citations: 2202.08380 (31 citing, latest 2611.40660 on 2026-11-30); 2607.07913 (2607.28061 Guterman-Wolf, 2607.27116 Wolf-Zhou); 2603.25410 (2609.37240, 2607.07913); 2609.37240 (2612.05246). 2307.06894 and 2410.18254 returned HTTP 429 twice and were NOT traced.
- WebSearch (extended): "spin alignment conjecture" proof.
- WebSearch: "spin alignment" conjecture platypus channel AI solved OR resolved OR counterexample 2026.
- WebSearch: Alhejji dissertation spin alignment problem University of New Mexico.
- WebSearch: hexagonmath spin alignment platypus quantum channel conjecture.
- WebSearch (extended): "spin alignment" Alhejji Knill three qubits entropy proof 2026 preprint.
- WebSearch restricted to zenodo/mathoverflow/quantumcomputing.SE/zbmath/hexagonmath: the API rejected it (mathoverflow.net is not accessible).
- GitHub code search (gh api search/code): "spin alignment conjecture" (69); "spin alignment" platypus (41); "spin alignment problem" entropy (11); Leditzky platypus entropy minimization conjecture (7); "spin alignment" "three qubits" (17); "spin alignment" Leditzky entropy proof (15); spin_alignment entropy Q aligned (16); "spin-alignment" conjecture n=3 (12); "2202.08380" (46); "spin alignment" solved (1024, first page scanned); repo:n1stal/conjecture-lab spin (69); repo:n1stal/conjecture-lab "log determinant" alignment (1). GitHub repository search: 0 hits for each query.
- Direct API attempts that were BLOCKED by the proxy (403): zenodo.org, api.zbmath.org, api.stackexchange.com (MathOverflow and QC.SE), hexagonmath.org, pubs.aip.org. The GitHub contents API for third-party repos was not enabled, so I used raw.githubusercontent.com instead. Google Scholar was not attempted because no reachable API is available.

SOURCES CHECKED:
- arxiv.org/abs/2609.37240: exists (Song-Wang-Tomamichel-Fang). It calls the depolarizing majorization conjecture open for n>=3 and makes no entropy-version claim.
- arxiv.org/abs/2603.25410 (full text): majorization counterexample only. Entropy holds on that example. Conjecture 2 is a different statement.
- arxiv.org/abs/2607.07913 (intro and abstract): two-summand separable Ky Fan majorization, plus a counterexample for 3 or more summands. No entropy result.
- arxiv.org/abs/2607.28061 (Guterman-Wolf, poset-refined majorization) and 2607.27116 (Wolf-Zhou, binary tensor products): general majorization, no spin-alignment n=3 claim.
- arxiv.org/abs/2603.23417 (Ahmed-Smith-Wu): generalized conjecture; n=1 and Renyi-2 only; says the von Neumann version is open.
- arxiv.org/abs/2510.04527: assumes SAC.
- arxiv.org/abs/2612.05246, 2611.40660: unrelated to resolution.
- github.com/n1stal/conjecture-lab research/spin-alignment.md: CLAIMS the n<=3 log-det comparison (item 2) and an all-n strict local-minimum theorem. Unreviewed. See above.
- github.com/n1stal/conjecture-lab research/spin-singleton-exact/{PROOF-SINGLETON,SOURCE-AUDIT}.md: Lean-checked one-erasure regime (partial at n=3).
- github.com/n1stal/conjecture-lab research/spin-alignment-singlet-reduction-20261203.md: reduction to real singlets for arbitrary n. Not a solution.
- github.com/Steve11ex/compatible-spin-alignment (README, paper/main.tex abstract): compatible-marginal n=3 (all weights) and n=4 uniform pairs. Different statement.
- yuxuanzhang1995.github.io _agentic/songchen-n4.md (Conjecture 2, n=4, uniform weights) and op1-schatten.md (refutes Alhejji-Knill Q1; Zenodo 10.5281/zenodo.22969546; I could not open the Zenodo record).
- the-omega-institute/trureturing FractionalSchattenAlignmentRefutation.md: Lean refutation of the word-trace to Schatten implication.
- OpenRSI-Foundation/openrsi-physics figs/frontier-entropy-spin-alignment.json: lists "the von Neumann three-qubit case open" as a frontier task. No date was visible.
- ArtificialZeng/AI-Has-Taste README: "Compatible Three-Qubit Spin Alignment Along a Diagonal Segment", compatible version only.
- Naixu-Guo/quantum-open-problems: platypus capacity listed as "Unsolved" (2026-11-27).
- LUOLINGc325/EDGE-Public three-qubit-depolarizing-majorization, Allliance CritPt #67, digests (samcarey-hep, leblanc-lab, Alice-Shimada): not relevant (other conjectures, or the particle-physics sense of "spin alignment").
- google-deepmind/formal-papers-2024 arxiv/2410.18254: Lean formalisation of Alhejji's 2-letter result. Its README was seen in the code-search hit list only; the file was not opened.

NOTES:
- Statement drift: none between the scout statement and 2202.08380 eqs (89)-(92). It is the qubit case, Q = diag(s, 1-s) with s <= 1/2 in the source's labelling (|1> is the top eigenvector), any weights x_M over all 2^n subsets, mixed omega_M, and von Neumann entropy. Song-Chen and Alhejji-Knill use Q on C^d with pure psi_I, which is equivalent by concavity. The qudit generalisation is eqs (95)-(96). The conjecture-lab claim covers both. Do not substitute the compatible-marginal Conjecture 2 or the majorization version for the target. Results on those do not transfer in either direction (except that majorization implies entropy).
- Edge case: s = 1/2 (Q = I/2) is allowed by the source and is where Song-Chen's counterexample lives.
- Priority risk: if our lab proves n=3, the conjecture-lab log (2026-12-03, public) likely has priority for the same idea: whitening, then Schur-multiplier site alignment, then the rank bound r^2 <= m <= 3. Any n=3 write-up must cite it and check it, not reproduce it.
- Forward citations of 2307.06894 and 2410.18254 were NOT traced (rate limit). Zenodo, zbMATH, MathOverflow, Hexagon and Google Scholar were NOT reachable. These gaps lower my confidence that no other claim exists. They do not change the verdict.
- Tractability: if the item-2 argument holds, n=3 is short. The natural next frontier is n=4, where up to 7 entangled branches share a site and the rank bound no longer forces rank one.

N = 2 (n=3 most likely already claimed publicly with a plausible short proof; N would rise to 4 if verification finds a gap).
T = 0.6 (checking or repairing the item-2 argument is a bounded task; a fresh independent proof at n=3 is also plausible by the same route).
