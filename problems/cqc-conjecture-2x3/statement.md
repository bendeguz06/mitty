# cqc-conjecture-2x3: statement

Source: Teng Zhang and Lilong Qian, "The complementary quantum correlations conjecture: Counterexamples and sufficient conditions", arXiv:2608.14806 (v1 2026-08-14, latest version 2026-12-05; scout record cites v3). Open problem 4 (Sec. XI) and Sec. V. Original conjecture: Schneeloch, Broadbent, Howell, "Uncertainty relation for mutual information", PRA 90, 062119 (2014).
(Some trackers list the authors as Qian and Zhang; the paper is sometimes cited as "Qian arXiv:2608.14806".)

## Verbatim
"For a bipartite state rho_AB, choose mutually unbiased bases Q_A, R_A on Alice and Q_B, R_B on Bob. The conjectured bound is I(Q_A:Q_B) + I(R_A:R_B) <= I(A:B)_rho. (CQC)"
"Up to exchanging the parties, only 2 x 3 remains open in this classification."
Open problem 4: "Smallest total dimension. Does 2 x 3 admit a counterexample, or is 3 x 3 the smallest counterexample by total Hilbert-space dimension?"

## Definitions
I(p) = sum_{p_ij>0} p_ij log( p_ij / (p_i. p_.j) ) (classical mutual information, natural log); p^Q_ij = Tr[(|q_i><q_i| (x) |q_j><q_j|) rho_AB]; bases mutually unbiased if |<q_j|r_k>|^2 = 1/d; I(A:B)_rho = S(rho_A)+S(rho_B)-S(rho_AB), von Neumann. State rho on C^2 (x) C^3 is mixed in general.

## Interpretation
Question: for all 6x6 density matrices and all MUB pairs (C^2: pair of Pauli axes; C^3: any MUB pair, includes non-standard complex Hadamard families), does I(p^Q)+I(p^R) <= I(A:B)? Note: a counterexample needs a single state and one choice of bases; the proof needs all choices. Rank-one projective measurements.

## Known partial results (source and later)
- 2x2 holds (Wang-Wang-Chen arXiv:2608.04916; earlier ref). All other pairs fail (separable rank-two counterexamples; 2x5 full-rank interval certificate; Zenodo 21636995; arXiv:2608.03828 d>=3 classical-classical rank-two).
- Holds for qubit Alice with either readout unbiased (any POVM on Bob).
- Two-ray family (|0,u>,|+,v> equal mixture, u perp v) satisfies CQC with gap > 1/32 nat (source); margin >= 0.1005 nats by sharp triangular-discrimination bound (Zenodo 10.5281/zenodo.23933731, 2026-11-04, anonymous, computer-assisted, unrefereed).
- Trureturing PR 33850 (Lean, Codex agents, 2026-11-24): product-anchor convexity for qubit-qutrit faithful product states with arbitrary MUB pairs (local anchor, not the full inequality).
- Corrected inequality valid in all dimensions via Berta's uncertainty relation with memory.
