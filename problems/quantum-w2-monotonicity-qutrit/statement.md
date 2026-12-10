# quantum-w2-monotonicity-qutrit

Transcribed from `discovery/arxiv_physics_quantum_info.json` (scout record).

## Statement (verbatim from scout)

Verbatim definitions (Bistroń, Eckstein, Życzkowski 2022): "For any two density matrices ρ^A, ρ^B ∈ Ω_N one introduces the set Γ^Q(ρ^A, ρ^B) of bi-partite coupling matrices ρ^{AB}, such that both partial traces are fixed, Tr_A ρ^{AB} = ρ^B and Tr_B ρ^{AB} = ρ^A." "$C^Q := \frac12(\mathbb 1_N - S)$, where $S(|x\rangle|y\rangle)=|y\rangle|x\rangle$ (1.5) and, since $(C^Q)^2=C^Q$, write $W(\rho^A,\rho^B) := \sqrt{T^Q(\rho^A,\rho^B)}$, with $T^Q(\rho^A,\rho^B) := \min_{\rho^{AB}} \operatorname{Tr}(C^Q\rho^{AB})$. (1.6)" Conjecture (verbatim): "we provide numerical evidence which allows us to conjecture that the unitary invariant quantum 2-Wasserstein semi-distance is monotonous with respect to all CPTP maps in any dimension N." and (App. B) "These results allow us to conjecture that optimal quantum transport cost T^Q for dimensions 3 and 4 is monotonous under all CPTP maps." i.e. $T^Q(\Phi(\rho^A),\Phi(\rho^B)) \le T^Q(\rho^A,\rho^B)$ for every CPTP $\Phi$ on $M_N$.

## Source

R. Bistroń, M. Eckstein, K. Życzkowski, 'Monotonicity of the quantum 2-Wasserstein distance', arXiv:2204.07405 (2022), J. Phys. A 56 (2023), https://arxiv.org/abs/2204.07405 (arXiv:2204.07405)

## Last known status (scout)

Open as of 2022 paper; no resolution found in arXiv search (Dec 2026). Triangle inequality (separate conjecture) disproved Jul 2026 — monotonicity not addressed there.

## Known partial results (scout)

Proved for N=2 under all single-qubit channels; for N>=3 under mixed-unitary channels (projector cost). Monte Carlo: 7.5M extremal qutrit/ququart channels, no violation (min gap 2.3e-4 for N=3).
