# Verification report

Verifier 1, 2026-12-21. Inputs read: `scripts/statement_view.py ... --original` output, and `writeup.tex`. Nothing else in `problems/` or `examples/` was read, including the cited `verify.py`. Every check below was redone in fresh SymPy/mpmath scripts written from scratch (in the session scratchpad, not committed). The cited arXiv sources were **not** fetched. They only support the "Relation to earlier work" paragraph and the novelty claims, which this report does not assess.

## Statement fidelity: MATCHES
Theorem 1 restates the original claim exactly. It uses the same Λ = 3g² ≥ 0, Ξ = 1 + a²g², Δ, S, T, J = ma/Ξ², U = (∂T/∂S)_{J,g}, α, B, τ, u, the same inequality and coefficients, the same equality case, and the same optimality claim restricted to g > 0, T > 0. Two small points:
- The draft takes a ≥ 0. Every quantity depends on a only through a² or J², so a < 0 is covered by symmetry. The draft does not say this.
- Equations (data) were re-derived independently. Δ(r) = 0 holds identically with m = rV(1−h)/2. T = Δ'(r)/(4π(r²+a²)) agrees with the statement's T (residual 0). S and J match the statement.

## Independent checks (all passed)
1. **Horizon data and intrinsic relations** (exact SymPy, residual 0):
   - w = z(1−u)
   - 1+w = V/X
   - u = hV/X
   - n = [1−z−(3+z)h]/X
2. **τ = n/(2x).** SymPy could not simplify this symbolically because of square-root branches. A numerical check at 3000 random physical points gave a maximum residual of 3e-16.
3. **(intrinsic).** U was computed directly from (data) by Jacobians at fixed (J, g): U = ∂(T,J)/∂(r,a) ÷ ∂(S,J)/∂(r,a). B was formed from this U. Identity (intrinsic) then holds to 5e-15 at 3000 random points. The Jacobian ∂(S,J)/∂(r,a) stayed positive in the sample (min ∂(S,J)/∂(r,a)/r² ≈ 2.1), so U is finite there. In any case T is an explicit function of (S, J, g) through τ = n/(2x), so U is well defined throughout.
4. **(cert)** as a rational identity in (x, u) with w = 2x²−1: exact residual 0. The full chain 1 − F = cert/(8x³), computed from the Jacobian U, agrees to 7e-16 numerically.
5. **P(x) = −8x³ + 69x² − 7x − 16.** The draft's bound P ≥ 61/2 − 23 uses 61x² ≥ 61/2 and (1−x)(8x²+7) ≥ 0, and it is valid. The true minimum on [1/√2, 1] is P(1/√2) ≈ 10.72, because P' > 0 between its roots 0.051 and 5.70.
6. **Positivity of the remaining terms.** u ≥ 0, n ≥ 0, 1−u = (1−h)/X > 0 and x ≤ 1 all hold. The step "x = 1 ⇒ w = 1 ⇒ u = n = 0" is correct, since n = −3u ≥ 0.
7. **Event-horizon root count (redone by hand).** Δ(ρ) = −g²ρ⁴ + (1−a²g²)ρ² − 2mρ + a². Here 1−a²g² = 1−zh > 2/3 and m > 0 on the domain, so the sign pattern is (−,0,+,−,+) and there are at most 3 positive roots. Combined with Δ(0) = a² > 0, Δ'(r) > 0 and Δ → −∞, r is the middle root, which is the event horizon. For a = 0 the cubic factor has 2 sign changes and value −2m at 0, so r is again the event horizon.
8. **Direct numerical test of F = B + 3τ/2 + 3τ²/8 + 17u/4 ≤ 1.** U was computed from (data) by Jacobians at 30-digit precision. The sample had 20,000 points: uniform in h ∈ [0, 1/3) and in z up to the T = 0 boundary, with oversampling near T → 0 (relative distance 1e-8), h → 1/3, h → 0 (down to 1e-8) and z = 0 (a = 0). The maximum was F = 0.99999999869, reached at h ≈ 9e-7, z ≈ 0.99916, which is near extremal flat Kerr as claimed. No violations.
9. **Sharpness paths** (exact SymPy limits):
   - On w = 1−ε, u = ε³: (1−B)/τ → 3/2 and (R − 17u/4)/τ² → 3/8.
   - On w = 1−4ε, u = ε: (R − 3τ²/8)/u → 17/4.
   - Both paths have u > 0, n > 0 and w ≥ 0, so by the draft's inverse map (checked) they are regular event horizons with g > 0, T > 0.
   - The slack is O(ε³) against δτ ~ δε/2 and δτ² ~ δε²/4 on path 1, and O(ε²) against δu = δε on path 2. Each coefficient is therefore the largest possible with the other two held fixed.
10. **Cold-branch formula in "Relation to earlier work".** At T = 0, B = (1−6h−3h²)/[(1+h)√(1+3h)] and u = 2h/(1+3h) were confirmed (u exactly, B numerically to 3e-16), as was B = 1 − 17u/4 + O(u²). The attribution to Mariani–Toldo was not checked.

## Issues found
1. **Domain paragraph: g = 0 not treated (MINOR).** The event-horizon argument is written only for g > 0. The theorem also covers g = 0 (Λ ≥ 0), where Δ is quadratic and the claim is standard: Δ'(r) > 0 makes r the outer root. The algebra (intrinsic) and (cert) holds at u = 0 without change.
2. **Positive sign of 1 − a²g² is asserted, not shown (MINOR).** The Descartes sign pattern needs 1 − a²g² > 0. This follows from zh ≤ h(1−3h)/(1+h) < 1/3. The bound "at most three positive roots" holds whatever this sign is, so the conclusion is unaffected.
3. **Zero-temperature boundary (MINOR, presentation).** The closed boundary n = 0 contains cold (inner = event) points and Nariai-type (event = cosmological, h → 1/3) points. The draft handles it only "by continuity". This is enough, because B is a continuous rational function of (u, x) on x ∈ [1/√2, 1], and the inequality and the equality analysis hold on all of n = 0. The draft does not say which boundary points count as part of "the event-horizon branch".
4. **a < 0 not mentioned (MINOR).** See Statement fidelity.
5. **Citations and novelty not verified (out of scope).** The "What we add" novelty claim and the statements attributed to LL, LLY, MT and AA rest on sources that were not fetched. They are not used in the proof.

No FATAL issue or GAP was found. Every computational step was reproduced independently, and the logic from (cert) to the theorem is complete.

## Verdict: CORRECT

## Confidence in verdict
High (about 90%) for the mathematics. The two identities that carry the proof were checked exactly or to machine precision. One of these checks started from an independent Jacobian computation of U, so it does not rely on the draft's intrinsic-coordinate shortcut. A dense, boundary-weighted numerical scan found no counterexample and placed the maximum at the claimed equality point. The remaining uncertainty is in the citations and the novelty claim, which were not checked, and in the minor presentation points above.
