# Verification report (verifier 2)

Inputs read: the original statement (`scripts/statement_view.py ... --original`) and `writeup.tex` only.
`verify.py` was not opened. Every check below was rerun from scratch in SymPy, starting from the raw data
(r, a, g), with no use of the draft's intrinsic variables until they had been checked separately.
No arXiv source was fetched. Scratch scripts live outside the repo: v.py, c.py, j.py and k.py.

## Statement fidelity: MATCHES
The theorem matches the original word for word: the same data (Ξ = 1+a²g², Δ, S, T, J = ma/Ξ²), the same
B, τ, u and α, the same domain (event-horizon branch with T>0, extended by continuity to T=0 at positive area),
the same inequality, the same equality case and the same optimality claim (restricted to g>0, T>0).
The draft assumes a ≥ 0. That loses nothing, because a → −a flips J and everything depends on J².

## Independent checks (all passed)
1. The T in the statement equals Δ'(r)/(4π(r²+a²)) with 2m = (r²+a²)(1−g²r²)/r. Exact: difference 0.
2. U = (∂T/∂S)_{J,g} was computed as the Jacobian ratio ∂(T,J)/∂(S,J) in the (r,a) variables.
   We have ∂(S,J)/∂(r,a) = π r²(1−h)(1+z)²/Ξ⁴ > 0 on the whole domain (h ≤ 1/3). So S is a good coordinate
   along fixed-J curves, and U is finite everywhere, including at T = 0.
3. Identity (intrinsic) 8x³(B+3τ/2) = 2+6w−u(12+21w+w²/(1−u)) and τ = n/(2x) hold at random
   rational points (r,a,g), checked to 30 digits with zero residual. That includes a = 0 and a point with T<0
   (the identity is algebraic there too). The relations u = hV/X, 1−u = (1−h)/X, w = z(1−u), 1+w = V/X and
   n = [1−z−(3+z)h]/X were checked by hand.
4. Certificate (cert): after substituting w = 2x²−1, n = 1−3u−w and τ = n/(2x), the difference
   LHS−RHS simplifies to exactly 0 as a rational identity in (x,u). P(x) ≥ 61/2−23 = 7.5 > 0 on
   [1/√2, 1]. Sample values: P(1/√2) ≈ 10.72 and P(1) = 38. Each RHS term is ≥ 0 for 0 ≤ u < 1 and n ≥ 0.
5. Limits on the sharpness paths, computed exactly with sympy.limit:
   path w=1−ε, u=ε³ gives (1−B)/τ → 3/2 and (R−17u/4)/τ² → 3/8;
   path w=1−4ε, u=ε gives (R−3τ²/8)/u → 17/4.
   Both paths have u>0, n>0 and 0 ≤ w < 1, so they lie inside the g>0, T>0 physical domain. The draft shows
   that every such (u,w,n) is realised, and I checked that the inversion is consistent.
   A larger coefficient c gives slack O(ε³)−(c−3/2)ε/2, O(ε³)−(c−3/8)ε²/4 or O(ε²)−(c−17/4)ε respectively,
   all negative. So each coefficient is optimal.
6. On the T=0 boundary, B = (1−6h−3h²)/((1+h)√(1+3h)) and u = 2h/(1+3h), computed directly from the raw
   data. This matches the draft's formula, and B = 1−(17/2)h+O(h²) = 1−(17/4)u+O(u²).
7. A brute-force grid over 0 ≤ h ≤ 1/3 and 0 ≤ z ≤ (1−3h)/(1+h), using the raw-data formula for
   1−B−3τ/2−3τ²/8−17u/4, gives minimum slack 0, attained only at (h,z) = (0,1), i.e. extremal flat Kerr.
8. Equality case: the first cert term vanishes only at x = 1, so w = 1. Then n = −3u ≥ 0 forces u = 0 and
   n = 0, which is g = 0, a = r, T = 0. This point lies on the closed domain (the T=0 boundary), so "equality
   only at extremal flat Kerr" is consistent.
9. Convention probe: with J = ma/Ξ in place of ma/Ξ², the Jacobian stays positive and the same grid again
   gives minimum slack 0 at extremal Kerr. The T=0 formula for B is identical too (checked numerically).
   So the result does not look fragile under that change of convention. The statement fixes J = ma/Ξ²
   (DKKMT eq. (5.16), the standard choice paired with M = m/Ξ² and an unnormalised T), and the draft uses it.

## Issues found
1. Domain and horizon branch, Descartes count. The draft writes the coefficient signs as (−,0,+,−,+), but the
   ρ² coefficient is 1−a²g² = 1−zh, and its sign is never argued. It is positive on the domain, because
   zh ≤ h(1−3h)/(1+h) < 1. Also m = rV(1−h)/2 > 0. Severity: MINOR (one line missing).
2. Horizon identification is argued only for g > 0. For g = 0 (Kerr, quadratic Δ), the fact that T > 0
   selects the outer root r₊ is not stated, though it is standard. For a = 0 "the same count applies" is
   loose: the cubic factor −g²ρ³+ρ−2m equals −2m < 0 at ρ=0, so r is its first positive root and the
   cosmological root follows. The conclusion is right. Severity: MINOR.
3. The T=0 boundary is not only extremal (inner = event). For h > 2/√3−1 ≈ 0.155, Δ''(r) < 0 there, so the
   degenerate root is event = cosmological (Nariai-type). The ultracold point is h = 2/√3−1. Calling all of
   n=0 the "event-horizon branch's boundary" is fine as a limit, and the inequality is proved on all of n=0,
   so nothing breaks. The draft just does not mention it. Severity: MINOR.
4. "Continuity extension to T=0": this is valid. The (intrinsic) formula is a polynomial or rational
   function, continuous up to n=0. In fact U is directly defined there, since ∂(S,J)/∂(r,a) > 0, so no limit
   is even needed. The draft does not say why B extends continuously. Severity: MINOR.
5. "Exact checks" points to a script I was told not to read. Nothing depends on it, because steps 3–5
   above reproduce everything independently. The literature attributions in "Relation to earlier work"
   (LL App. C numerics, the MT cold-branch U = M_gap/2, the AA heat-capacity regions, the LSP repository) were
   not checked against the sources. They are not used in the proof. Severity: MINOR (non-load-bearing).

No circularity: the identity is derived from the data and verified as an exact polynomial identity.

## Verdict: CORRECT
(The minor exposition gaps above should be fixed, but none affects the truth of any step.)

## Confidence in verdict
High. The two load-bearing identities were checked independently, one exactly and one at random rational
points, starting from the raw (r,a,g) data with my own Jacobian for (∂T/∂S)_{J,g}. The positivity argument is
elementary. The sharpness limits were computed exactly, and a raw-data grid scan agrees. Residual risk: the
cited sources (DKKMT eq. 5.16 and the others) were not fetched. The conventions used, though, are exactly the
ones the original statement fixes.
