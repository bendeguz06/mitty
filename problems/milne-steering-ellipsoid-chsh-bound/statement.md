# milne-steering-ellipsoid-chsh-bound: statement

Source: A. Milne, D. Jennings, S. Jevtic, T. Rudolph, "Quantum correlations of two-qubit states with one maximally mixed marginal", Phys. Rev. A 90, 024302 (2014), arXiv:1404.3951, Sec. V. Restated as the "QSE conjecture" (hypothesis) in arXiv:2406.03945 (2024).

## Verbatim (Conjecture 1, 1404.3951)
"Let rho be a general two-qubit state with E centred at c. The CHSH nonlocality is tightly bounded as beta(rho) <= max[2 sqrt(2(1-c)), 2]."
(Source text before it: "numerical investigations lead us to conjecture remarkably simple expressions for these bounds (see Fig. 2)"; Fig. 2 = 10^5 random two-qubit states.)

## Definitions
Definitions (source, Secs. I-II, V). Alice's steering ellipsoid E is the set of Bloch vectors to which Alice can be steered by all Bob measurements. With rho = (1/4)(1 x 1 + a.sigma x 1 + 1 x b.sigma + sum T_ij sigma_i x sigma_j), the centre is c = (a - T b)/(1 - b^2) (b = |b| < 1), c = |c|. E is invariant under Bob's local filtering, so every physical E is the ellipsoid of a canonical state (Bob marginal maximally mixed), rho~ = (1 x (2 rho_B)^(-1/2)) rho (1 x (2 rho_B)^(-1/2)), whose Alice Bloch vector equals c. Semiaxes s_i = |t_i|, t_i the signed singular values of T~, s1>=s2>=s3.
beta(rho) = max over CHSH operators |tr(rho B)| = 2 sqrt(t1^2 + t2^2), t1>=t2 the two largest singular values of T (Horodecki), computed on the original rho. (T and beta are NOT invariant under Bob's filtering, E is; this is the whole difficulty.)

## Interpretation notes
- Ellipsoid is Alice's; c is defined only for b<1 (b=1 means Bob's marginal pure, product state, beta<=2 trivially).
- Equivalent statement: beta > 2 implies c < 1/2, and beta <= 2 sqrt(2(1-c)).
- 2406.03945 restates it normalised: B = sqrt(s1^2+s2^2) <= max{sqrt(2(1-c_B)), 1}, plus an F3 (steering) analogue; there c_B is the centre magnitude of Bob's-side ellipsoid label (c_B), so a side/label swap relative to the source is a drift risk. Verify before formalising.
- In the source the bound holds as a theorem only for canonical states (Theorem 1), with c = |Alice Bloch vector|.

## Known partial results
- Theorem 1 (1404.3951): among canonical states with given c, the maximally obese state rho_c^max = (1-c/2)|psi_c><psi_c| + (c/2)|00><00|, |psi_c> = (|01> + sqrt(1-c)|10>)/sqrt(2-c), maximises beta; beta <= 2 sqrt(2(1-c)) (s1=s2=sqrt(1-c)).
- Numerics: 10^5 random states (2014), 10^8 (2406.03945). Own check 2026-12-10: 3x10^5 random states (ranks 1-4), max violation of the bound = -7e-4 (no counterexample).
- No analytic proof for general (non-canonical) states found.
