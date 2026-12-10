# milne-steering-ellipsoid-fef-bound: statement

STATUS NOTE (heavy lit-check 2026-12-10): SOLVED (claimed, unrefereed). An AI-agent pipeline proved it with a
Lean 4 formalisation: the-omega-institute/trureturing issue #14206 / PR #14462, merged 2026-10-08. The proof is about
ten lines and I checked it by hand. See lit_check.md. Not an open problem.

Source: A. Milne, D. Jennings, S. Jevtic, T. Rudolph, PRA 90, 024302 (2014), arXiv:1404.3951, Sec. V (Conjecture 2).
It is also Conjecture 6.5 of Milne's PhD thesis (Imperial, doi:10.25560/44111). 2406.03945 explicitly does not treat it.

## Verbatim (Conjecture 2; re-extracted from the tex source)
"Let $\rho$ be a general two-qubit state with $\E$ centred at $\vec c$. The fully entangled fraction is tightly bounded as
$f(\rho)\leq 1-c/2$."
FEF: f(rho) = max <phi|rho|phi> over maximally entangled |phi>. Teleportation fidelity is F = (2f+1)/3.

## Definitions
- Alice's steering ellipsoid E, centre c = (a - T b)/(1 - b^2) for |b| < 1, c = |c|, and the canonical state rho~ are as in
  the CHSH companion statement.md.
- For canonical states (source eq. 5): f(rho~) = (1/4)(1 + s1 + s2 - chi s3), with s1 >= s2 >= s3 the semiaxes and chi the chirality.
- For a general state (Badziag et al.; Li-Fei-Wang): f(rho) = (1/4)(1 + s1 + s2 + s3) if det T < 0, and
  (1/4)(1 + s1 + s2 - s3) if det T >= 0. Here s_i are the singular values of T of rho itself.
  (The triage text gave a garbled version; corrected.)

## Recommended formal target (if replayed; credit the omega proof)
For every 4x4 complex PSD rho with tr rho = 1 and |b| < 1: f(rho) <= 1 - c/2 with c = |(a - T b)/(1 - |b|^2)|.
If |b| = 1, f <= 1/2, which equals the bound under the convention c := a only when |a| = 1; otherwise it is stronger than 1 - |a|/2.
Tightness: for every t in [0,1] there is a state with c = t and f = 1 - t/2 exactly. Example:
rho_t = (|chi><chi| + t(1-t)|01><01|)/(2-t), chi = |00> + (1-t)|11>, valid for t < 1 (at t = 1 use |00>).
Stronger form actually proved: the operator inequality rho <= (2 - c)(1 x rho_B), from lambda_max(rho~) <= 1 - c/2.

## Interpretation notes (CORRECTED; the triage drift flag was wrong)
- The canonical bound (Theorem 3), f <= (1+sqrt(1-c))^2/4, holds ONLY for canonical states. Non-canonical states exceed it.
  For example, at c = 0.9 the family above has f = 0.55, against the canonical bound 0.433.
- The source's Fig. 2 shows random general states reaching the line 1 - c/2 over the whole range [0,1].
- So "tightly bounded" in the source is correct for every c, not only at c = 0. The conjecture has no slack.
- The ellipsoid is Alice's. Require b < 1 or adopt the c := a convention.

## Known results
- Theorem 3 (canonical states): f <= (1+sqrt(1-c))^2/4, attained by maximally obese states.
- General case: omega PR #14462 (2026-10-08). For canonical sigma, take the top eigenpair (t, phi): sigma >= t|phi><phi|.
  - Bob's marginal gives t(1+r) <= 1.
  - Alice's marginal gives c <= 1 - t + t r.
  - Hence t <= 1 - c/2, so rho <= (2-c)(1 x rho_B).
  - <e|1 x rho_B|e> = 1/2 for every maximally entangled e.
- Numerics: 10^5 states (2014). 6x10^4 (this check): max f-(1-c/2) = -1.8e-4; the operator bound holds to 7e-13.

## Changes made by the heavy lit-check (2026-12-10)
- Added the status note and the recommended formal target.
- Reversed the drift flag: "tightly" is correct for every c.
- Fixed the general FEF formula.
- Replaced "No analytic proof found" with the omega resolution.
