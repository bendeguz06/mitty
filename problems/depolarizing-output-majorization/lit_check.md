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
