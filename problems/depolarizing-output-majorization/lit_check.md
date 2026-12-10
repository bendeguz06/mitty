# TRIAGE (standard tier) - depolarizing-output-majorization

VERDICT: PARTIALLY SOLVED (small cases n=2 and, for qubits, n=3 are known). The general conjecture (all n, all d) SURVIVES TRIAGE (would be OPEN; needs heavy novelty pass). Triage does not declare OPEN.

CITATION(S):
- Song, Wang, Tomamichel, Fang, arXiv:2609.37240 (source; approximate majorization; conjecture still stated as open). Only the search snippet was seen, not the full text.
- [FH02] n=2, 0<=p<=1 (as cited by the source).
- Alhejji-Knill 2024 (spin alignment, CMP) implies the conjecture for 0<=p<=1 if the spin-alignment conjecture held. That conjecture is false in general (Song-Chen, arXiv:2603.25410, three-qubit counterexample).
- Song-Chen, J. Math. Phys. 67, 112202 (2026), arXiv:2603.25410. Prop. 3 is a three-qubit compatible-marginal majorization. A third-party note says it gives exact majorization for D_{q,2}^{⊗3}, q in [0,1].
- Third-party GitHub repo jagritvats/quantum-channel-majorization (Zenodo 10.5281/zenodo.24866749, 2026). It claims:
  - n=3 qubits extended to q in [-1/3,0), i.e. p up to 4/3, via a spin-flip identity.
  - The four-qubit conjecture reduces to the m=1 sector (Conj. 3.3, Tr((T1(rho)-I)_+) <= 3). This is open, and the repo does not claim it.
  - The m=2 sector is proved, in a paper-only argument. The Lean files check only arithmetic side conditions.
  This is unrefereed and low-confidence.

WHAT REMAINS OPEN: n>=4 for qubits (four-qubit case reduced to one sector, per the repo); n>=3 for d>=3; p in (1, p_max] beyond the qubit n<=3 claims; the full all-n statement.

BEST KNOWN BOUNDS/PARTIAL RESULTS:
- Approximate majorization with defect kappa/sqrt(n) (Thm 1 of the source).
- Exact log-det ordering ln det(tI+D^{⊗n}(rho)) >= the same for |0^n><0^n|, for all t>0.
- The n=2 and qubit n=3 cases above.
- King's Schatten-p norm result and Alhejji-Knill integer-order Schatten norms (consequences of the strong conjecture).

QUERIES RUN (WebSearch, 2026-12-10):
1. "depolarizing channel output majorization conjecture pure product input entangled input spin alignment conjecture"
2. "depolarizing majorization pure product input conjecture proof n=3 qubits 2026 King Fang Hayden spin alignment" (extended)

Fetches:
- arxiv.org/abs/2609.37240 and arxiv.org/pdf/2609.37240: FAILED, arxiv.org does not resolve.
- api.semanticscholar.org citations: FAILED, host not resolved.
- zenodo.org/records/24658451: FAILED, host not resolved.
- github.com/jagritvats/quantum-channel-majorization: OK.

Not done: zbMATH, Google Scholar, MathOverflow, Tao and other blogs, an AI-claim search beyond the above. Forward citations were NOT traced through Semantic Scholar, so the forward-citation check is incomplete. This is why no OPEN verdict is given.

SOURCES CHECKED:
- Search snippets for arXiv 2609.37240 (abs, pdf, html v1), 2603.25410, 2307.06894, 2304.13771, 2410.18254. Snippets only; the full text was not read.
- aqora.io/papers/W7240044240 ("Exact output majorization for depolarizing channels in finite parameter ranges"), seen as a search hit only. It is a third-party note claiming partial ranges, e.g. four-qubit at every rank for 19/29<=p<=4/3.
- GitHub repo above (fetched).

NOTES:
- Statement drift: the scout's "open for n>=3" is partly stale. Qubit n=3 appears to be covered by Song-Chen (JMP 2026), at least for p<=1. The source's own phrase "does not rule out conjecture (2) for n>=3" predates or ignores that. The verbatim quote's "p_max = d^2/(d^2-1)" is consistent with qubit p<=4/3.
- Recheck the source text for whether v2 mentions the n=3 qubit proof. The arXiv ID 2609.37240 is unusual (Sept 2026 numbering), but the search tool returned it.
- The remaining cases are hard. Strong spin alignment fails, so the usual route is closed, and numerics support the conjecture. Plausible new targets are the four-qubit m=1 sector or d>=3, n=3.
- Suggested N=3 (novel and hard but recognized, with several partial results already out). T=0.3 (small cases are tractable, the general case is likely not).

---

# NOVELTY (heavy tier) - depolarizing-output-majorization (2026-12-10)

VERDICT: PARTIALLY SOLVED. The conjecture as stated (all n, d, p) is OPEN, confidence medium-high. The scout's "open for n>=3" is stale. Every case with n<=2, and the case (n,d)=(3,2) for the whole range p in [0,4/3], follows from published results by short arguments, recorded in three independent unrefereed notes. The case nearest to resolution is qubits, n=4: it reduces to ONE scalar inequality, which is open (see the target below).

CITATION(S):
- Source: Song-Wang-Tomamichel-Fang, arXiv:2609.37240v2 (13 Nov 2026). Full text read via export.arxiv.org.
  - Conjecture (2); Thm 1 (approximate majorization, defect kappa/sqrt n, p != 1); Thm 4 (shifted log-det ordering, all n, d, p in (0, p_max]).
  - App. A.1: log-det ordering does NOT imply Schatten q=3, so it does not imply majorization.
  - Sec. 5 says "establish the full majorization relation in Eq. (2) in general" is open.
  - It does not mention the n=3 qubit consequence of [SC26], although Song is a coauthor of both.
  - AI disclosure: GPT-6 Astra.
- [FH02] Fujiwara-Hashizume, Phys. Lett. A 299 (2002) 469: n=2, all d, p in [0,1].
- n=2, p in (1, p_max], all d:
  - In substance Fannes-Haegeman-Mosonyi-Vanpeteghem, quant-ph/0410195 Sec. 3. Their "more mixed" comparison is for the transpose-depolarizing channel, range -2/(d^2-2) <= t <= 0. For two copies the output transpose is a full transpose, so the spectrum is unchanged. The attribution comes from the GitHub note mxym/math notes/depolarizing-graph-state-majorization/REVIEW.md. I confirmed the abstract and that Sec. 3 contains the comparison; I did not re-derive the whole of Sec. 3.
  - Also claimed independently in jagritvats companion note Thm 3 (unrefereed), for same-sign pairs D_{q1,d1} (x) D_{q2,d2}.
- n=3, d=2, p in [0,1]: a corollary of Song-Chen arXiv:2603.25410 (J. Math. Phys. 67, 112202 (2026)), Prop. 3. I read v1 in full.
  - EXACT content of Prop. 3: for every three-qubit rho and a, b, c >= 0 with a+b+c=1,
    a rho_AB (x) I_C + b rho_AC (x) I_B + c I_A (x) rho_BC  is majorized by  a|00><00|_AB (x) I_C + ... + c I_A (x) |00><00|_BC.
    This is NOT the depolarizing statement itself.
  - The deduction:
    1. Expand D_p^{(x)3}(rho) = sum_j (1-p)^j (p/2)^{3-j} S_j, where S_j = sum_{|J|=j} rho_J (x) I.
    2. S_0 and S_3 are trivial. S_1 (commuting one-body terms) is majorized via a local mixed-unitary map. S_2 is Prop. 3 at a=b=c.
    3. The reference terms S_j(|000>) are all diagonal, with entries binom(#zeros, j), so they are non-increasing in Hamming weight in a common order.
    4. Ky Fan subadditivity with nonnegative weights then gives majorization.
  - I checked this deduction myself. Song-Chen do not state it; SWTF v2 still calls n>=3 open.
  - It is recorded as an explicit corollary in three independent, unrefereed, AI-assisted notes:
    (i) jagritvats/quantum-channel-majorization hi3_companion/paper.tex Thm 4 (Zenodo 10.5281/zenodo.24866749);
    (ii) LUOLINGc325/EDGE-Public papers/three-qubit-depolarizing-majorization/paper.en.md (24 Nov 2026), which also reproves the equal-weight Prop. 3;
    (iii) the mxym REVIEW.md above.
  - The PUBLISHED JMP version could not be read (pubs.aip.org is blocked). Only v1 is on arXiv, so the "Prop. 3" numbering is confirmed for v1 only.
- n=3, d=2, p in (1, 4/3]: follows from the qubit identity D_p = D_{2-p} o Theta, with Theta(X) = sigma_y X^T sigma_y = Tr(X) I - X. Theta^{(x)n} is a full transpose followed by a unitary, so it maps states to states. I checked the identity. For qubits, then, the whole range p > 1 is equivalent to p' = 2-p in [2/3, 1) at EVERY n.
- n=4, d=2 (unrefereed): the conjecture for all p is reduced to the "weight-1 / triple layer" inequality, Tr((T_1(rho) - I_16)_+) <= 3, where T_1(rho) = sum_i (Tr_i rho) (x) I_i. This is jagritvats main paper.tex Conj. 3.3, and Steve11ex/compatible-spin-alignment Sec. 5 reaches the same inequality. The other ingredients are:
  - the T_2 (pair) sector, T_2(rho) majorized by diag(6, 3^4, 1^6, 0^5). This is claimed by three independent unrefereed sources: jagritvats Thm 3.1; Steve11ex Thm 2; yuxuanzhang1995.github.io _agentic/songchen-n4.md (20 Jun 2026). None is Lean-complete.
  - Ky Fan subadditivity with a common order. Note this is SUFFICIENT, not necessary, for the depolarizing statement.
- aqora.io/papers/W7240044240, "Exact output majorization for depolarizing channels in finite parameter ranges": seen as a search snippet only. It claims four qubits "at every rank for 19/29 <= p <= 4/3". This is UNVERIFIED: aqora.io does not resolve in this session, and I found no arXiv or GitHub copy.
- Not relevant to majorization: the n1stal/conjecture-lab spin-alignment item 2. It proves only the shifted log-det/entropy comparison (det(tI+H) >= det(tI+H0)). For depolarizing outputs that comparison is already SWTF Thm 4 for all n, d, p, and log-det ordering does NOT imply majorization (SWTF App. A.1). It therefore implies nothing new here. The incompatible-marginal (strong) majorization version is false at n=3 (Song-Chen), so spin-alignment routes give only the entropy level.

WHAT REMAINS OPEN (conjecture (2), exact majorization):
- d=2:
  - n=4, all p. Reduced (unrefereed) to the triple-layer inequality, or open outright if the T_2-sector proofs fail. The aqora claim, if correct, covers p in [19/29, 4/3].
  - n>=5, all p.
  - For p in (1, 4/3] nothing independent remains at any n: it is equivalent to p' = 2-p.
- d>=3, n>=3, p in [0,1]:
  - At n=3 the sector reduction leaves exactly the T_1 layer: sum_{pairs} rho_ij (x) I_d majorized by diag(3, 1^{3(d-1)}, 0^...), equivalently Tr((T_1(rho) - I)_+) <= 2. (The other layers: T_0 trivial, T_3 = I, T_2 commuting one-body via a mixed-unitary argument.)
  - The qubit proof does not transfer: it uses the spin flip, and the reduction map Tr(X)I - X is not completely positive for d>=3.
- d>=3, n>=3, p in (1, d^2/(d^2-1)]: there is no spin-flip reduction, and the layer coefficients have mixed signs, so the sector method does not apply. No partial results found. This regime is genuinely separate.
- All n: only approximate majorization (Thm 1) and log-det/Schatten (q in (1,2]; King: all q) are known.

BEST KNOWN BOUNDS/PARTIAL RESULTS:
- n=2: complete (FH02; FHMV 2004 / jagritvats Thm 3 for p>1).
- (3,2): complete, all p (a corollary of Song-Chen Prop. 3 plus the spin flip).
- (4,2): T_0, T_3, T_4 sectors trivial or mixed-unitary; the T_2 sector is claimed (unrefereed, x3); the T_1 sector is open.
- All n: SWTF Thm 1 (delta_maj <= kappa_{d,p}/sqrt n) and Thm 4 (log-det); King 2003 (all Schatten norms).
- Necessary-condition evidence: jagritvats companion Sec. 8 gives the second-moment identity Tr(T_1(rho)^2) <= Tr(T_1(|0^n><0^n|)^2) for pure rho.
- Refutations nearby (they bound which generalizations can hold):
  - the incompatible (strong spin-alignment) version fails at n=3 (Song-Chen);
  - opposite-sign products D_q (x) D_{-q} and non-axisymmetric unital qubit channels fail (jagritvats companion, unrefereed);
  - separable Ky Fan fails for 3 or more summands (Alhejji-Kelson-Packer 2607.07913).
- My numerics (numpy Ky Fan see-saw, all k, a few restarts each; weak evidence): no violation, max excess <= 2e-15, for
  - (n,d,p) = (2,3, 0.3/0.6/1/1.125), (3,3, 0.5/1.125), (4,2, 0.2/0.5);
  - the T_1 layer at (3,3) and (4,2).
  Scripts are in /tmp/claude-0/s/446822524599/scratchpad/num2/ (not durable).

QUERIES RUN (all 2026-12-10):
- export.arxiv.org PDF: 2609.37240 (v2 full text), 2603.25410 (v1 full text), 2612.05246 (grepped), quant-ph/0410195 (abstract and grep for "more mixed").
- arXiv API (export.arxiv.org/api), sorted by date:
  - abs:majorization AND abs:depolarizing
  - abs:"compatible marginal"
  - abs:majorization AND abs:"partial trace" AND abs:qubit
  - abs:"spin alignment" AND abs:majorization
  - abs:"output majorization"
  - abs:Fujiwara AND abs:majorization
  - all:"depolarizing majorization"
  - id_list=quant-ph/0410195
  Nothing new beyond the known papers.
- Semantic Scholar API forward citations:
  - arXiv:2609.37240 -> 1 citing paper (2612.05246, Song-Fang, second-order capacity of EB channels; no majorization claim).
  - arXiv:2603.25410 -> 2 citing papers (2609.37240, 2607.07913).
- WebSearch (extended): depolarizing channel output majorization conjecture three qubits four qubits proof Song Wang Tomamichel Fang
- WebSearch: "Exact output majorization for depolarizing channels in finite parameter ranges" (no copy found other than aqora)
- GitHub code search (gh api search/code):
  - "2609.37240" (5)
  - "depolarizing majorization" (5)
  - "Song-Chen" majorization depolarizing (0)
  - "compatible-marginal" spin alignment (9)
  - Tomamichel Fang majorization conjecture depolarizing (27)
  - "T_1(\rho)" majorization qubit (0)
  - "weight-one sector" (19, irrelevant)
  - quantum-channel-majorization (0)
  - "finite parameter ranges" majorization (1, irrelevant)
  - "19/29" depolarizing (6, irrelevant)
  - depolarizing majorization four qubits "spectral deficit" (0)
  - "Fannes" "Haegeman" depolarizing majorization (1)
  - depolarizing output majorization qutrit three (109, first page scanned)
- BLOCKED or not attempted:
  - aqora.io (DNS) and api.crossref.org (proxy 403).
  - The GitHub API for jagritvats is not enabled; I used raw.githubusercontent.com instead.
  - pubs.aip.org (JMP version), zbMATH, MathOverflow and Google Scholar are not reachable (see the spin-alignment lit_check). Not re-attempted.

SOURCES CHECKED:
- arXiv 2609.37240v2: conjecture open for n>=3. Proves log-det (all n, d, p) and approximate majorization. No n=3 qubit mention.
- arXiv 2603.25410v1: Prop. 3 = equal-or-arbitrary-weight two-body compatible layer, qubits, Q = I/2. Counterexample to the strong version. No depolarizing corollary stated.
- arXiv 2612.05246: cites SWTF; no majorization progress.
- arXiv quant-ph/0410195 (FHMV): two-copy "more mixed" comparison for transpose-depolarizing, t in [-2/(d^2-2), 0], i.e. the n=2, p>1 case (not fully re-derived).
- jagritvats/quantum-channel-majorization (README, paper.tex, hi3_companion/paper.tex):
  - (3,2) all p corollary; n=2 same-sign Thm 3;
  - (4,2) T_2 sector Thm 3.1 (paper proof; the Lean files cover arithmetic only);
  - T_1 sector Conj. 3.3 OPEN;
  - qubit p>1 via spin flip;
  - general Conj. "weight-m quantum edge-isoperimetric majorization" (all n, d) OPEN.
- Steve11ex/compatible-spin-alignment (README, main.tex): Conj. 2 for (3,2) all weights and all Q; (4,2) uniform pair layer. The permutation-invariant (4,2) case reduces to the same triple-layer positive-part inequality (open). Unrefereed, with partial Lean.
- yuxuanzhang1995.github.io _agentic/songchen-n4.md: (4,2) uniform pair layer proved via a 17-vertex exact enumeration (unrefereed). General weights open.
- LUOLINGc325/EDGE-Public three-qubit-depolarizing-majorization/paper.en.md: (3,2) all p, attributed to Song-Chen. Explicitly no claim for n>=4 or d>=3.
- mxym/math notes/depolarizing-graph-state-majorization/REVIEW.md:
  - restricted (graph-state) inputs only;
  - records the n=2 p>1 case (FHMV) and the (3,2) case as consequences of prior work.
- MColbrook/AIM problems/1040 (+ audit json): tracker lists the problem as PARTIAL (2026-10-30). It was unaware of the (3,2) corollary.
- aqora.io/papers/W7240044240: search snippet only (claims (4,2) for 19/29 <= p <= 4/3); NOT ACCESSIBLE.

NOTES:
- Statement drift:
  (1) Scout "open for n>=3": wrong for (3,2), which is settled at all p.
  (2) SWTF's "proved for n=2 [FH02]" is restricted to p<=1. The p>1 two-copy case is also known (FHMV), and for qubits it is trivial at every n.
  (3) Song-Chen Prop. 3 is a compatible two-body layer inequality, not the depolarizing statement. The depolarizing (3,2) result needs the layer assembly. This is a short corollary, but no peer-reviewed source states it.
  (4) The T_m sector conditions are only sufficient. A counterexample to a sector inequality would NOT refute conjecture (2); a counterexample would need the full binomial-weighted output.
  (5) Parametrisation: some notes use q = 1-p. In that notation p in [0, p_max] corresponds to q in [-1/(d^2-1), 1].
- The spin-alignment n=3 log-det result (problems/spin-alignment-conjecture-n3) does NOT transfer, for the reasons given above.
- PROPOSED NARROWEST CLEAN OPEN TARGET (primary): for every four-qubit state rho, Tr((T_1(rho) - I_16)_+) <= 3, where T_1(rho) = sum_{i=1}^4 (Tr_i rho) (x) I_i. Equivalently, the 3-body marginal layer is majorized by diag(4, 1^4, 0^11).
  - It is a single convex inequality on 16x16 matrices, and it is explicitly open per two independent groups.
  - Together with the (unrefereed, triply claimed) T_2 sector it would settle (n,d) = (4,2) for ALL p in [0, 4/3].
  - Equivalent dual form: for all 0 <= P <= I_16, ||T_1(P)||_inf <= 3 + Tr P.
  - The ledger should require an independent check of the T_2-sector proof before claiming (4,2) in full.
- Alternative target (independent of unrefereed work): (n,d) = (3,3), p in [0,1], via Tr((T_1(rho) - I_27)_+) <= 2 for three qutrits, i.e. the qutrit analogue of Song-Chen Prop. 3 at equal weights. No partial results were found beyond numerics.
- N = 3: the general conjecture is recognized, open and hard. The narrow targets are open but already reduced by others, which creates priority risk.
- T = 0.35: the (4,2) triple layer is concrete and finite-dimensional, with polygon and spin-flip tools available, but it has resisted two AI-assisted groups. (3,3) lacks the spin-flip tool.
