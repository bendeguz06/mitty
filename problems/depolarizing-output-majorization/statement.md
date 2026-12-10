# depolarizing-output-majorization

Transcribed from `discovery/arxiv_physics_quantum_info.json` (scout record).

## Statement (verbatim from scout)

Verbatim (Song, Wang, Tomamichel, Fang 2026): "for a d-dimensional system, define the quantum depolarizing channel by $D_{p,d}(X) := (1-p)X + \frac{p}{d}\operatorname{Tr}(X) I_d$, $0 \le p \le p_{\max}(d) := \frac{d^2}{d^2-1}$, $d \ge 2$. (1) We conjecture that the output corresponding to a pure product input majorizes the output corresponding to any other input. More precisely, let ρ^n denote an arbitrary, possibly entangled, input state, and let $|0^n\rangle := |0\rangle^{\otimes n}$ denote a fixed pure product input. Then $\lambda^{\downarrow}(D_{p,d}^{\otimes n}(\rho^n)) \prec \lambda^{\downarrow}(D_{p,d}^{\otimes n}(|0^n\rangle\langle 0^n|))$. (2) Here, λ↓ lists the eigenvalues in nonincreasing order, and x ≺ y means that x is majorized by y." "For 0 ≤ p ≤ 1, the conjecture was proved for n = 2 [FH02], and for arbitrary n, is a special case of the stronger spin-alignment conjecture [AK24]. Although a counterexample to the latter was constructed recently [SC26], this does not rule out conjecture (2) for n ≥ 3".

## Source

Zhiwei Song, Xin Wang, Marco Tomamichel, Kun Fang, 'Approximate majorization and high-order capacity of quantum depolarizing channels', arXiv:2609.37240v2 (Nov 2026), https://arxiv.org/abs/2609.37240 (arXiv:2609.37240)

## Last known status (scout)

Open for n>=3 (and presumably for p in (1, p_max] beyond n=2) as of v2, 13 Nov 2026.

## Known partial results (scout)

n=2, 0<=p<=1 proved (ref [FH02] of the source). Approximate version with defect κ/√n proved (Theorem 1); exact log-determinant ordering ln det(tI+D^{⊗n}(ρ)) >= ln det(tI+D^{⊗n}(|0^n><0^n|)) for all t>0 proved. Song–Chen (2603.25410) Prop. 3 proves a three-qubit compatible-marginal majorization when Q=I/2 and μ supported on 2-subsets — closely related special case.
