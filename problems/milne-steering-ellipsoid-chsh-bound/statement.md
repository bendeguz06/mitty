# milne-steering-ellipsoid-chsh-bound: statement

STATUS NOTE (heavy lit-check 2026-12-10): SOLVED (claimed, unrefereed). An AI-agent pipeline proved it with a
Lean 4 formalisation: the-omega-institute/trureturing PR #16702, merged 2026-10-14. I checked the proof by hand.
See lit_check.md. Not an open problem.

Source: A. Milne, D. Jennings, S. Jevtic, T. Rudolph, "Quantum correlations of two-qubit states with one maximally mixed
marginal", Phys. Rev. A 90, 024302 (2014), arXiv:1404.3951, Sec. V, Conjecture 1. It is also Conjecture 6.4 of Milne's
PhD thesis (Imperial, doi:10.25560/44111). It is restated as the CHSH part of the "QSE conjecture" in arXiv:2406.03945 (2024).

## Verbatim (Conjecture 1, 1404.3951; re-extracted from the tex source)
"Let $\rho$ be a general two-qubit state with $\E$ centred at $\vec c$. The CHSH nonlocality is tightly bounded as
$\beta(\rho)\leq\mathrm{max}[2\sqrt{2(1-c)},2]$."
The text before it reads: "numerical investigations lead us to conjecture remarkably simple expressions for these bounds
(see Fig. 2)". Fig. 2 plots 10^5 random two-qubit states.

## Definitions (source, Secs. I-II, V)
- E is Alice's steering ellipsoid: the set of Bloch vectors to which Alice can be steered by all of Bob's measurements.
- With rho = (1/4)(1 x 1 + a.sigma x 1 + 1 x b.sigma + sum T_ij sigma_i x sigma_j), the centre is c = (a - T b)/(1 - b^2) for
  b = |b| < 1, and c = |c|.
- E is invariant under Bob's local filtering. The canonical state is rho~ = (1 x (2 rho_B)^(-1/2)) rho (1 x (2 rho_B)^(-1/2)).
  It has trace 1 and Bob marginal 1/2, and its Alice Bloch vector equals c.
- Semiaxes are s_i = |t_i|, with t_i the signed singular values of T~.
- beta(rho) = max over unit alpha, alpha', beta, beta' of |tr(rho B)|, where
  B = alpha.sigma x (beta+beta').sigma + alpha'.sigma x (beta-beta').sigma.
  This equals 2 sqrt(s1^2+s2^2), where s1 >= s2 are the two largest singular values of T of rho itself (Horodecki).
- beta and T are not invariant under Bob's filtering; E is.

## Recommended formal target (if the lab replays or re-formalises; credit the omega proof)
For every 4x4 complex PSD rho with tr rho = 1:
  (i)  if |b| < 1 then beta(rho) <= max(2 sqrt(2(1-c)), 2) with c = |(a - T b)/(1 - |b|^2)|;
  (ii) if |b| = 1 (Bob's marginal pure, so rho is a product state) then beta(rho) = 2|a| <= 2. Under the convention
       c := a, (i) holds verbatim.
Tightness: for every t in [0,1] and eps > 0 there is a state with c = t and beta > max(2 sqrt(2(1-t)), 2) - eps.
  - For t <= 1/2 the bound is attained by the maximally obese state.
  - At t = 1 it is attained by |00>.
  - For 1/2 < t < 1 the supremum 2 is NOT attained. The proof gives beta^2/4 <= 1 + (1-b^2)(1-2c) < 1.
So state tightness with an epsilon, not with exact attainment.

## Interpretation notes (corrected)
- Ellipsoid side: Alice's (Bob measures). In 2406.03945, c_B = (b - T^T a)/(1 - a^2) is the centre of Bob's ellipsoid
  (Alice measures), and B = beta/2. Because beta is invariant under SWAP, "for all rho: B <= max{sqrt(2(1-c_B)), 1}" is
  equivalent to Conjecture 1. The triage note's side-swap drift risk is resolved: no drift.
- Equivalent consequence: beta > 2 implies c < 1/2.

## Known results
- Theorem 1 (1404.3951): among canonical states with a given c, the maximally obese state
  rho_c^max = (1-c/2)|psi_c><psi_c| + (c/2)|00><00|, with |psi_c> = (|01> + sqrt(1-c)|10>)/sqrt(2-c), maximises beta.
  There beta = 2 sqrt(2(1-c)).
- General case: omega PR #16702 (2026-10-14). The proof: beta^2/4 <= 1 + 2 delta(rho) (flip positivity), and
  delta(rho) = (1-b^2) delta(rho~) (determinant polarisation). Then delta(rho~) <= 1/2 - c, from lambda_max(rho~) <= 1 - c/2
  and Schur-convexity. Here delta = tr rho^2 - tr rho_A^2.
- Numerics: 10^5 states (2014), 10^8 (2406.03945), 6x10^4 (this check, no violation; lemmas hold to 1e-12).

## Changes made by the heavy lit-check (2026-12-10)
- Added the status note and the recommended formal target (b = 1 case, epsilon-tightness).
- Resolved the 2406.03945 side-swap flag (equivalent by SWAP).
- Replaced "No analytic proof for general states found" with the omega resolution.
