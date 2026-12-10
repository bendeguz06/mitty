# appt-max-purity-4xn

Transcribed from `discovery/arxiv_physics_quantum_info.json` (scout record).

## Statement (verbatim from scout)

Verbatim (Tran 2026): "For a state ρ on C^m ⊗ C^n with ordered spectrum λ, define its purity by $F(\lambda) = \operatorname{Tr}(\rho^2) = \sum_{i=1}^d \lambda_i^2$" (d = mn); a state is absolutely PPT (APPT) if Uρ U† has positive partial transpose for every global unitary U. Theorem A: "Let n ≥ m ≥ 3 be integers and suppose that n ≥ 2m^2 − 4 if m is even, n ≥ 2m^2 − m − 4 if m is odd. Then the maximum purity of APPT states on C^m ⊗ C^n is $P^{cen}_{m,n}$ ... The unique maximizing ordered spectrum is $\lambda^{cen}_{m,n}$", where $i_\star=\lceil (m-1)n/2\rceil$, $D_\star=(m-1)d+2i_\star$, $\lambda^{cen}_{m,n}=\frac{1}{D_\star}((m+1)^{[i_\star]},(m-1)^{[d-i_\star]})$, $P^{cen}_{m,n}=\frac{(m-1)^2d+4mi_\star}{D_\star^2}$. Open (verbatim, Sec. 8): "The common maximum purity of absolutely separable and APPT states for m = 3 is determined for every n ≥ 3 in [15]. For m ≥ 4, the exact APPT purity maximum below the dimension bounds in (1.4) remains open. ... For each fixed m ≥ 4, a related problem is to determine the least integer n_0 for which the central spectrum is the unique APPT purity maximizer for every n ≥ n_0." Smallest instance: determine $\max\{F(\lambda): \lambda \text{ APPT spectrum on } \mathbb C^4\otimes\mathbb C^n\}$ for $4 \le n \le 27$.

## Source

Anh T. Tran, 'Purity maxima, absolute separability, and spectral volumes of absolutely PPT states', arXiv:2611.01492 (Nov 2026), https://arxiv.org/abs/2611.01492 (arXiv:2611.01492)

## Last known status (scout)

Open for m>=4 below the Theorem-A bound (Nov 2026).

## Known partial results (scout)

2⊗n: solved (Song–Chen; also resolves Dũng–Khôi Conjecture 3.1 = 2/(3n) or (6n+4)/(3n+1)^2). 3⊗n: solved for all n>=3 (ref [15] of source); Dũng–Khôi Conjecture 3.2 shown false (actual max strictly smaller). m>=3, large n: Theorem A. AKW Conjecture 1.1 disproved for m>=10 (Theorem B). 4⊗n APPT criterion is explicit (Hildebrand matrix inequalities; ref [10] of 2510.19508).
