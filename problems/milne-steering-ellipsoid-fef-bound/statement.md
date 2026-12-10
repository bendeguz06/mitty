# milne-steering-ellipsoid-fef-bound: statement

Source: A. Milne, D. Jennings, S. Jevtic, T. Rudolph, PRA 90, 024302 (2014), arXiv:1404.3951, Sec. V (Conjecture 2).

## Verbatim (Conjecture 2)
"Let rho be a general two-qubit state with E centred at c. The fully entangled fraction is tightly bounded as f(rho) <= 1 - c/2."
FEF: f(rho) = max <phi|rho|phi> over maximally entangled |phi>. Teleportation fidelity F = (2f+1)/3.

## Definitions
Definitions (source, Secs. I-II, V). Alice's steering ellipsoid E is the set of Bloch vectors to which Alice can be steered by all Bob measurements. With rho = (1/4)(1 x 1 + a.sigma x 1 + 1 x b.sigma + sum T_ij sigma_i x sigma_j), the centre is c = (a - T b)/(1 - b^2) (b = |b| < 1), c = |c|. E is invariant under Bob's local filtering, so every physical E is the ellipsoid of a canonical state (Bob marginal maximally mixed), rho~ = (1 x (2 rho_B)^(-1/2)) rho (1 x (2 rho_B)^(-1/2)), whose Alice Bloch vector equals c. Semiaxes s_i = |t_i|, t_i the signed singular values of T~, s1>=s2>=s3.
For canonical states f(rho~) = (1/4)(1 + s1 + s2 - chi s3) (chi = chirality, -1 for entangled). For a general state, f = (1/4)(1 + max_{O in SO(3)} -tr(T O)) up to convention, i.e. sum of singular values (sign by det T): (1/4)(1+t1+t2-sgn(det T)... ) as in the sanity code.

## Interpretation notes
- IMPORTANT drift flag: the proved canonical bound (Theorem 3) is f <= (1+sqrt(1-c))^2/4 = 1 - c/2 - c^2/16 - ... which is strictly below 1 - c/2 for c>0 (at c=1: 1/4 vs 1/2). So the word "tightly" in Conjecture 2 is not justified by the canonical case; the conjecture is the weaker bound 1 - c/2, and it is tight only at c=0 (f=1, e.g. pure entangled states). Whether general (filtered) states can exceed the canonical bound is exactly the question; whether 1-c/2 is sharp for some c>0 is unclear and, if not, a sharper true bound may exist. Scout's note that "equality cases are maximally obese states" holds for Theorem 3's bound, not for 1-c/2.
- Alice's ellipsoid, b<1.

## Known partial results
- Theorem 3 (canonical states): f <= (1+sqrt(1-c))^2/4, attained by maximally obese states.
- Numerics: 10^5 random states (2014). Own check 2026-12-10: 3x10^5 random states, max of f-(1-c/2) = -2.6e-4 (no counterexample).
- No analytic proof for general states found.
