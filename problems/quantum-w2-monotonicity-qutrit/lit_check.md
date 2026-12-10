TRIAGE (standard tier)

VERDICT: PARTIALLY SOLVED (general "any N" conjecture DISPROVED; the N=3 (qutrit) case appears not to be addressed). Qutrit sub-case: SURVIVES TRIAGE (would be OPEN; needs heavy novelty pass). Not declared OPEN.

CITATION(S):
- Bistron, Eckstein, Zyczkowski, arXiv:2204.07405 (J. Phys. A 56, 095301, 2023): source conjecture.
- Muller-Hermes, "On the monotonicity of a quantum optimal transport cost", arXiv:2211.11713: T^Q and W are NOT monotone under partial traces over qubit systems. He proposes a stabilized cost that is monotone. A secondary source (arXiv:2506.09794 overview, via search snippet) says the example is a channel in dimension N=8. The paper says it disproves the BEZ "any N" conjecture. I did not read the full text, so the exact (d, d') of the counterexample is UNVERIFIED.
- Other possibly relevant: arXiv:2605.03027 (relations between definitions of quantum Wasserstein distance), arXiv:2307.16268 (Quantum OT: channels and qubits), arXiv:2510.26326 (strong Kantorovich duality, optimal couplings on qubits). Seen only as search hits, not read.

WHAT REMAINS OPEN: whether T^Q is monotone under all CPTP maps M_3 -> M_3 (and M_4 -> M_4). The Muller-Hermes counterexample is in higher dimension. It uses a partial trace, and the dimension is reportedly 8. It does not settle N=3 or N=4. The statement's phrase "any dimension N" is false as written.

BEST KNOWN BOUNDS/PARTIAL RESULTS: N=2: monotone under all qubit channels. N>=3: monotone under mixed-unitary channels. Numerics: no violation for qutrit/ququart extremal channels (7.5M samples, min gap 2.3e-4 for N=3). Counterexample in larger dimension (N=8 reported).

QUERIES RUN (WebSearch, 2026-12-10):
1. "monotonicity quantum 2-Wasserstein distance Bistron Eckstein Zyczkowski qutrit"
2. "Muller-Hermes 'On the monotonicity of a quantum optimal transport cost' counterexample quantum channel not monotone dimension"
3. "quantum 2-Wasserstein semi-distance monotonicity conjecture CPTP qutrit counterexample OR proof 2025 2026"
4. (extended) "Muller-Hermes quantum optimal transport cost not monotone partial trace qutrit OR d=3 OR dimension counterexample stabilized ... Friedland conjecture"
NOT DONE (network blocked): direct fetches of arxiv.org, ar5iv, api.semanticscholar.org all failed DNS (host not in allowed domains). So there was NO Semantic Scholar forward-citation trace, no zbMATH, no Google Scholar, no GitHub/Zenodo AI-claim search, no MathOverflow/blog check.

SOURCES CHECKED (search snippets only, no full texts):
- https://arxiv.org/abs/2204.07405: source paper, conjecture as quoted.
- https://arxiv.org/abs/2211.11713: counterexample to "any N"; the qubit partial trace is the offending channel.
- https://arxiv.org/pdf/2506.09794: overview; reports the N=8 counterexample and the qutrit/ququart numerics as still only a conjecture.
- https://arxiv.org/pdf/2605.03027: title only; not read.
- https://arxiv.org/pdf/2307.16268, https://arxiv.org/pdf/2510.26326: titles only.

NOTES:
- Statement drift: statement.md and the scout's "Last known status" say "no resolution found". This is stale or wrong for the general conjecture. The scout missed Muller-Hermes (Nov 2022). The problem should be restated as the N=3 (or N=4) sub-conjecture only.
- The scout line "triangle inequality disproved Jul 2026" is unverified here.
- Tractability: a counterexample at N=3 would need a CPTP map M_3->M_3 that beats the numerics (min gap 2.3e-4 suggests either a very tight inequality or a true theorem). The Muller-Hermes mechanism (partial trace from a bipartite system) needs a larger input dimension. A proof for N=3 would need a structure theorem for qutrit extreme channels. Hard. A heavy novelty pass should first read 2211.11713 in full to get the smallest (d, d') of its counterexample, and check whether it embeds into M_3->M_3. It should also check the citations of 2204.07405 and 2211.11713 through Semantic Scholar once network access is available.
- Suggested N (novelty/importance) = 2, T (tractability) = 0 (numerics-only evidence at the gap, and the general case fails, so a clean qutrit theorem is unlikely and a counterexample is unlikely given the 7.5M-sample search).
