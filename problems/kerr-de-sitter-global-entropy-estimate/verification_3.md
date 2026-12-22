# Verification report (verifier 3: independent (z,h) route)

Inputs I read: `scripts/statement_view.py kerr-de-sitter-global-entropy-estimate --original` and `problems/kerr-de-sitter-global-entropy-estimate/writeup.tex`. I did not read `verify.py`. I wrote my own SymPy scripts in a scratch directory outside the repository (v1.py to v4.py). They are described below so the checks can be rerun.

## Independent computation

I started from the statement's data in (r,a) at fixed g: m from Δ(r)=0, J=ma/Ξ², S=π(r²+a²)/Ξ and the given T. U is the Jacobian ratio ∂(T,J)/∂(r,a) ÷ ∂(S,J)/∂(r,a). I then substituted a=r√z, g=√h/r. This gives, exactly:

- B = √2 [h²z³+6h²z²+9h²z − hz³−13hz²−23hz−3h + 3z²+6z−1] / [4(1+z)^{3/2}(1+hz)^{1/2}]
- τ = √2 [1−z−(3+z)h] / [2(1+z)^{1/2}(1+hz)^{1/2}]
- u = h(1+z)/(1+hz)
- ∂(S,J)/∂(r,a) = π r²(1−h)(1+z)²/(1+hz)⁴ > 0 on the domain. So (S,J) is a valid chart and U is finite everywhere. There is no Davies-type pole of U, and B is smooth on the closed domain.
- Δ'(r) = 4π r² V T holds identically, so T>0 ⇔ Δ crosses zero upwards at r.

F(z,h) = 1 − B − (3/2)τ − (3/8)τ² − (17/4)u on 0≤h≤1/3, 0≤z≤(1−3h)/(1+h):

- Grid (2001×2001): minimum 0, attained only at (z,h)=(1,0). Away from a disc of radius 0.01 about the corner, the minimum is 3.2e-8 > 0. Such small values are expected, since F ~ (1−x)³ along w≈1.
- Corner expansion (z=1−s, h=t, scaled by ε): F = [ε²(112 st + 40 t²) + ε³(2s³ − 13s²t − 376st² − 172t³)]/64 + O(ε⁴). On the domain s ≳ 4t ≥ 0, so the quadratic part is ≥ 0 and vanishes only at t=0. There the cubic part is s³/32 > 0. This agrees with the certificate's leading term (1−x)³·16/8.
- T=0 slice: B(z₀(h),h) = (1−6h−3h²)/[(1+h)√(1+3h)] and u=2h/(1+3h) hold exactly, as the draft states.

## Checking the draft's steps against my formulas

- (data): agrees with the statement (m, J, S, T).
- Intrinsic coordinates: w=z(1−u), 1+w=V/X and n=[1−z−(3+z)h]/X all check. τ = n/(2x) holds (verified symbolically after clearing radicals, and numerically).
- (intrinsic): the difference between 8x³(B+3/2 τ) and 2+6w−u(12+21w+w²/(1−u)) simplifies to 0 exactly in (z,h).
- (cert): LHS − RHS simplifies to 0 exactly in (z,h), with B, τ, u computed independently by the Jacobian route.
- Signs: 1−x ≥ 0 because x ≤ 1. P(x) ≥ 61/2 − 23 > 0 on [1/√2,1]. u ≥ 0, n ≥ 0, and 0 ≤ u < 1 because 1−u=(1−h)/X. So every term is ≥ 0. Equality forces x=1, so w=1, so (from n=1−3u−w ≥ 0) u=n=0, i.e. z=1, h=0: extremal flat Kerr. Correct.
- Horizon branch: Descartes' sign count needs the ρ² coefficient 1−a²g² = 1−zh > 0. This holds because z ≤ 1 and h ≤ 1/3, but the draft does not say so. m>0 also holds. The middle positive root is the up-crossing, i.e. the event horizon. Correct.
- Converse surjectivity: n>0 forces u<1/3, so h=u/(1+w) and z=w/(1−u) are well defined. Correct.
- Sharpness, path 1 (w=1−ε, u=ε³): F = ε³/32 + O(ε⁴), τ ~ ε/2, (1−B)/τ → 3/2, n>0. Path 2 (w=1−4ε, u=ε): F = 89ε²/32 + O(ε³), u ~ ε, n>0. Both paths have g>0 and T>0.
- Optimality test: raising any one coefficient by 10⁻³ gives LHS − 1 > 0 at points on these paths (+5.0e-6, +2.2e-10 and +7.2e-8 respectively; 40-digit mpmath). So no coefficient can be increased with the other two fixed.

## Statement fidelity: MATCHES
The theorem in the draft repeats the original claim word for word: the setting, the definitions of B, τ, u, the inequality, the equality case and the optimality clause including the g>0, T>0 restriction. The domain T ≥ 0 at positive area is exactly the closed region above.

## Issues found
1. Proof, "Domain and horizon branch": the sign pattern (−,0,+,−,+) needs 1−a²g²>0 and m>0. Both are true on the domain (zh<1, h<1) but are not stated. Severity: MINOR.
2. The event-horizon argument is given only for g>0. The g=0 Kerr case, where T>0 means the outer root of a quadratic, is left implicit. Severity: MINOR.
3. "Exact checks" relies on an external script. I did not use it; every identity was re-derived independently above. Severity: none for correctness.
4. Bibliography: the first author of arXiv:2505.02674 is Francesca Mariani, not "M. Mariani", and the title is missing. I did not check the cited equation numbers inside LL (55),(58), MT (2.19),(2.21),(3.5)–(3.7) or AA Sec. 3/App. A. Those citations are used only in the "Relation to earlier work" remarks, not in the proof. I did confirm the T=0 slice formula myself. Severity: MINOR (attribution only).
5. The novelty claim ("What we add…") is not something this check can verify. It is separate from mathematical correctness.

## Verdict: CORRECT
(The mathematics is correct; only minor exposition and bibliography issues remain.)

## Confidence in verdict
High. Both key identities hold exactly when B, τ, u are computed by a route independent of the draft (Jacobian in (r,a), with no intrinsic coordinates). The sign argument is elementary. A fine grid and a corner expansion confirm F ≥ 0 with its only zero at (z,h)=(1,0). The sharpness and optimality claims hold on explicit g>0, T>0 paths. I found no error, even though the brief said the proof was probably wrong.
