# spin-alignment-conjecture-n3

Transcribed from `discovery/arxiv_physics_quantum_info.json` (scout record).

## Statement (verbatim from scout)

Verbatim (Leditzky, Leung, Siddhu, Smith, Smolin 2022, Sec. 6): "Let |0⟩ and |1⟩ denote the spin up and spin down states of a spin-1/2 particle ... Let $Q = s|0\rangle\langle0| + (1-s)|1\rangle\langle1|$, (89) be a fixed mixed state of a spin, where 0 ≤ s ≤ 1/2. For each M ⊂ {1, 2, ..., n}, let M^c be the complement of M ... We use $\omega_M\otimes Q^{\otimes M^c}$ to denote a state on these n spins where each spin in M^c is in the state Q, and the spins in M are in a joint state given by the density matrix ω_M. Let {x_M} be non-negative numbers such that $\sum_M x_M = 1$ ... consider n spins in the state $\kappa=\sum_M x_M\,\omega_M\otimes Q^{\otimes M^c}$ where ω_M are variables. The goal is to minimze the von Neuman entropy of κ ... $\min S(\kappa)$ s.t. $\kappa=\sum_M x_M\omega_M\otimes Q^{\otimes M^c}$, $\omega_M\ge0$, $\operatorname{Tr}(\omega_M)=1$. (91) We conjecture that the entropy minimization problem has an optimal solution when all spins align with one another as much as possible and aligned with the eigenstate corresponding to the maximum eigenvalue of Q; in other words, for all 2^n − 1 possible non-empty subsets M, $\omega_M = |1\rangle\langle1|^{\otimes|M|}$. (92)" (Generalization (95)-(96): Q replaced by any qudit density matrix Υ, aligned with a maximal eigenvector |γ⟩.) Focus: first open case n = 3.

## Source

F. Leditzky, D. Leung, V. Siddhu, G. Smith, J. A. Smolin, 'The platypus of the quantum channel zoo', arXiv:2202.08380 (2022), IEEE Trans. Inf. Theory 2023, https://arxiv.org/abs/2202.08380 (arXiv:2202.08380)

## Last known status (scout)

Original (entropy) conjecture open for n>=3 as of Mar–Nov 2026 (Song–Chen 2603.25410; 2609.37240 refers to it as open).

## Known partial results (scout)

n=1 (Schur concavity); n=2 resolved by Alhejji (arXiv:2410.18254, 'resolved to the 2-letter level'); Alhejji–Knill proved Schatten-integer-norm versions, classical ω_M, and two-term mixtures with Q ∝ projector. Strong majorization version FALSE for n=3 qubits (Song–Chen 2603.25410), but their counterexample does NOT violate the entropy version (S(H)≈2.064 > 1.792 bits).
