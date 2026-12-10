# max-stabilizer-renyi-entropy-two-qudits: statement

Source: M. Knipfer, A. Roman, K. Matcheva, K. T. Matchev, "Analytical Landscape of Maximal Magic for Two-Qutrit States and Beyond", arXiv:2607.07197 (8 Jul 2026), Eq. (19), Eq. (59), Conclusion.
(The open_quantum_problems tracker cites the first author as "Kalra et al."; the arXiv listing says Knipfer et al.)

## Verbatim statement and definitions
Single-qudit Paulis P_{a,b} = X^a Z^b (shift X, clock Z, omega = e^{2 pi i/d}); two-qudit strings P_a = P_{a1,b1} (x) P_{a2,b2}, d^4 in total.
"The order-2 stabilizer Renyi entropy, also referred to as 'magic', is given by M_2(psi) = -ln Pi_2(psi), (19) where the stabilizer purity Pi_2 is defined as Pi_2(psi) = (1/9) sum_{a in F_3^4} |<psi|P_a|psi>|^4" (d = 3; general d prefactor 1/d^2).
Abstract: "we conjecture that the maximal magic for a bipartite system of two qudits with prime dimension d is given by ln[d^4/(2d^2-1)], which reproduces the previously known value for qubits, as well as the values derived here for qutrits and ququints."
Eq. (59): max M_2 = ln( d^2 / (1 + (d^2-1)/d^2) ) = ln( d^4/(2d^2-1) ).
Conclusion: "The most immediate is a proof of the conjectured prime-d bound (59)".

## Equivalent form
For every unit psi in C^d (x) C^d, d prime: (1/d^2) sum_a |<psi|P_a|psi>|^4 >= (2d^2-1)/d^4, i.e. sum_a |<P_a>|^4 >= (2d^2-1)/d^2. Equality at WH-covariant MUB fiducials (e.g. d=3: Pi_2 = 17/81; d=5: 49/625 via Alltop cubic phase state, exact cyclotomic check by Zenodo 25008375). Normalisation check: Pi_2 = 1 for stabilizer states.

## Interpretation
Global minimisation of a degree-8 real polynomial on S^{2d^2-1} (d=3: 18 real variables). Interpretation is unambiguous; Renyi index 2, Pauli (Weyl-Heisenberg) measure, pure states only.

## Known partial results
- d=2: max M_2 = ln(16/7) (Liu-Low-Yin arXiv:2502.17550 numerical; Ye 2026 rigorous per MathWorld, Lean SOS; qubits only).
- d=3: ln(81/17) numerical + local analytic branches in 2607.07197. Rigorous: Pi_2 >= 0.203065 (Zenodo 10.5281/zenodo.25008375, aiXiv 2612.03144, tracker E28, 2026-12-09), vs conjectured 17/81 = 0.209877; previous SIC bound 1/5 (Cuffaro-Fuchs).
- Degree-8 SOS (k=4) cannot beat 2/(p^2+1) for p=2,3,5 (same Zenodo record): the SOS certificate needs degree >= 12.
- General bound M_2 <= ln((d^n+1)/2).
