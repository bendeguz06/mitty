# Attempt: complete self-contained prose proof (solverB)

## Summary (3 lines)
Attempted: a referee-level proof of the frozen parent target (fingerprint 75faafb1...967d), by reducing eq. (4) to a quadratic P(x)=0 (x = T/2pi) and dominating P by its extremal-charge version.
Proved: a sharper pointwise bound T >= 2pi(r+M) for every positive root of (4), every r > M, every real a with a^2+Q^2 <= M^2. Equality holds iff a = M, Q = 0. This gives T > 4piM strictly, with infimum 4piM approached only as (a,Q,r) -> (M,0,M). Also proved: T_min/M is strictly decreasing in |Q|/M at fixed a/M and in a/M at fixed Q/M, which is Peng's open companion claim.
Verdict: FULL PROOF CLAIMED (parent target plus the strengthenings above). No [GAP] markers.

## Context receipt
`.venv/bin/python -m mitty research context kerr-newman-hod-orbital-period-bound 75faafb149d0fa5ca1967caa05859aedf37735852f65cd4220b7d7d32356967d` succeeded.
It gave fingerprint `75faafb149d0fa5ca1967caa05859aedf37735852f65cd4220b7d7d32356967d` and offer `d367ec18ab0d47e45d4c493c5fd90532982b0506db785b60038eabf624c65b24`.
Imports: Mathlib.Analysis.SpecialFunctions.Pow.Real, Mathlib.Analysis.SpecialFunctions.Sqrt. Assumptions: none. The bounded premises returned were unrelated Myers-Perry lemmas, and none is used.
(The form `.../parent` was rejected with "No elaborated, fidelity-approved frozen target"; the bare problem id worked.)

## Statement as attacked (verbatim, Lean goal)
```
∀ M a Q : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r →
  ∀ T : ℝ, 0 < T → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * T
    + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 → T ≥ 4 * Real.pi * M
```

## Argument

### Notation
- g := 2Mr - Q^2.
- Δ := r^2 - 2Mr + a^2 + Q^2 = r^2 - g + a^2.
- e := M^2 - a^2 - Q^2. This is >= 0 by hypothesis.
- g_e := 2Mr - M^2 + a^2. This is g with Q^2 replaced by its maximum M^2 - a^2, so g = g_e + e.
- u := r - M.
- b := M - a.

For real x define
  P(x) := r^2 (x^2 - r^2 - a^2) - g (x - a)^2
       = (r^2 - g) x^2 + 2 a g x - (r^4 + a^2 r^2 + a^2 g).   (I0b)
Define P_e(x) := r^2 (x^2 - r^2 - a^2) - g_e (x - a)^2.

### Step 0: elementary consequences of the hypotheses
(H1) 0 <= a <= M, because a^2 <= M^2 - Q^2 <= M^2 and a >= 0. Hence b >= 0.
(H2) r > M: Real.sqrt(...) >= 0, so r > M + sqrt(...) >= M. Hence r > 0, r^2 > 0 and u > 0. Only r > M is used below. The full hypothesis r > r_+ is needed only for the final strict comparison with 4piM, and even that needs only r > M.
(H3) g > 0. Indeed Q^2 <= M^2 < Mr <= 2Mr, so g = 2Mr - Q^2 > Mr - Q^2 > 0. Also s := Mr - Q^2 > 0.
(H4) g_e = M^2 + 2Mu + a^2 > 0.

### Step 1: eq. (4) is P(T/2pi) = 0
Put p = pi, so p > 0, and x := T/(2p). Write LHS(4) for the left side of (4). Then for r != 0:
  r^2 * LHS(4) = -4 p^2 P(x).   (I0)
To check, expand. r^2 LHS(4) = -(r^2 - g) T^2 - 4 p a g T + 4 p^2 (r^4 + a^2 r^2 + a^2 g). Substituting T = 2px gives -4p^2[(r^2-g)x^2 + 2agx - (r^4+a^2r^2+a^2g)].
Since r^2 > 0 and p > 0, (4) holds iff P(x) = 0, and T > 0 iff x > 0. The goal T >= 4piM is the statement x >= 2M.

### Step 2: reduction to extremal charge
For all x,
  P(x) = P_e(x) - e (x - a)^2.   (I4)
This holds because g = g_e + e. Since e >= 0, we get P(x) <= P_e(x) for every real x.

### Step 3 (Key Lemma): P_e(x) < 0 for 0 <= x < r + M, and P_e(r+M) <= 0
Write X := r + M. Three exact identities hold, with r = M + u:
  P_e(0)  = -(r^4 + a^2 r^2 + a^2 g_e)                    (I-P0)
  P_e(X)  = -b^2 (2u^2 + 2ub + 2Mu + b^2)                    (I2)
  P_e'(X) = 2u (r^2 - b^2) + 2 a b^2                        (I3)
The leading coefficient of P_e is r^2 - g_e = u^2 - a^2.        (I-lc)
(Here P_e'(x) = 2(r^2 - g_e)x + 2a g_e.)

Signs:
- By (H2) and (H4), P_e(0) < 0.
- By (H1) and (H2), b >= 0 and u > 0, so every term in the bracket of (I2) is >= 0 and P_e(X) <= 0.
- Since r > M >= M - a = b >= 0, we have r^2 - b^2 > 0. So P_e'(X) >= 0.

Case c := u^2 - a^2 >= 0 (P_e convex or linear). For x = tX with t in [0,1), convexity gives P_e(x) <= (1-t) P_e(0) + t P_e(X). Here (1-t) P_e(0) < 0 and t P_e(X) <= 0, so P_e(x) < 0.

Case c < 0 (P_e strictly concave). P_e' is strictly decreasing, so P_e'(x) > P_e'(X) >= 0 for x < X. Thus P_e is strictly increasing on [0, X], and P_e(x) < P_e(X) <= 0 for x in [0, X).

This proves the Key Lemma. []

### Step 4: Theorem A (pointwise sharp bound)
Assume M > 0, 0 <= a, a^2 + Q^2 <= M^2, r > M. If x > 0 and P(x) = 0, then x >= r + M. Equality x = r + M forces a = M and Q = 0.

Proof. By Steps 2 and 3, P(x) <= P_e(x) < 0 for x in [0, r+M), so no root lies there. If x = r + M is a root, then 0 = P(X) = P_e(X) - e(X - a)^2. Both terms are <= 0, so both vanish. X - a >= r > 0 gives e = 0. Next, b^2(2u^2 + ...) = 0 with u > 0 makes the bracket positive, so b = 0. Hence a = M, and Q^2 = M^2 - a^2 - e = 0.

Conversely, for a = M, Q = 0 we have P(r+M) = 0 (exact check "extremal Kerr root"), so the bound is attained at every r for extremal Kerr. []

### Step 5: the parent target
Under the hypotheses of the target, let T > 0 satisfy (4). By Step 1, x = T/(2pi) > 0 is a root of P. By (H2) we have r > M, so Theorem A gives x >= r + M. Then
  T = 2pi x >= 2pi(r + M) > 2pi(M + M) = 4piM.
The middle step is strict because r > M. So T >= 4piM, and in fact T > 4piM. []

### Case structure (ergoregion)
The proof is uniform in where r lies. For the record:
- The roots of P are x = (-ag ± r^2 sqrt(Δ))/(r^2 - g). The discriminant is (I1): (ag)^2 + (r^2-g)(r^4+a^2r^2+a^2g) = r^4 Δ.
- Outside the ergoregion (r^2 > g): P is convex with P(0) < 0, so there is exactly one positive root.
- On the ergosurface (r^2 = g, which needs a > 0): P is linear, and the unique root is (r^4 + a^2r^2 + a^2g)/(2ag) > 0.
- Inside the ergoregion (r^2 < g, a > 0): P is concave with P(0) < 0, and there are two positive roots.

Theorem A says every positive root is >= r + M in all three cases. Note that the case split used inside the Key Lemma is on the sign of u^2 - a^2, the ergoregion of the extremal comparison metric, not on r^2 - g. This is harmless, since P <= P_e for all x.

A uniform closed form for the smaller positive root, valid for Δ >= 0 and D > 0 (including the ergosurface, where (5) is 0/0), is
  x1 = N/D, with N := r^4 + a^2(r^2 + g) and D := r^2 sqrt(Δ) + a g.   (I5, I6)
This follows from (r^2 - g) N = r^4 Δ - a^2 g^2 = (r^2 sqrt(Δ) - ag) D, and P(N/D) = 0. Also P'(x1) = 2 r^2 sqrt(Δ).
When r^2 < g, the other root is x2 = (ag + r^2 sqrt(Δ))/(g - r^2) >= x1.

### Infimum and equality configuration
- Not attained. For r > r_+ >= M we have T >= 2pi(r+M) > 4piM.
- Value 4piM approached. Take extremal Kerr (a = M, Q = 0, r_+ = M). Then the smaller root is exactly T = 2pi(r + M), which tends to 4piM as r -> M+.
- Only configuration approaching it. Suppose admissible (a_n, Q_n, r_n, x_n) with M = 1 have x_n -> 2. From x_n >= r_n + 1 we get r_n -> 1, i.e. u_n -> 0. By (I4), 0 = P(x_n) <= P_e(x_n) - e_n(x_n - a_n)^2. Pass to any limit point (a, e), which exists since a ∈ [0,1] and e ∈ [0,1]. P_e is a polynomial in (u, a, x), and at u = 0, x = 2 it equals -(1-a)^4 (identity "Pe(2M)"). So 0 <= -(1-a)^4 - e(2-a)^2. Hence a = 1 and e = 0, i.e. (a, Q, r) -> (M, 0, M).

### Retrograde case a < 0
Let a = -α with α > 0. Then
  P_{-α}(x) = P_α(x) - g[(x+α)^2 - (x-α)^2] = P_α(x) - 4 g α x,
and this is < P_α(x) for x > 0, because g > 0. Since α^2 + Q^2 <= M^2, Steps 2 and 3 give P_α < 0 on [0, r+M), and so P_{-α} < 0 on (0, r+M]. At x = 0, P_{-α}(0) = P_α(0) < 0. Hence every positive root satisfies x > r + M, so T > 2pi(r+M) > 4piM, strictly, for every r > M.

Conclusion: the claim extends to all real a with a^2 + Q^2 <= M^2. Moreover, inside the ergoregion with a < 0, P is concave with P(0) < 0 and vertex at ag/(g - r^2) < 0, so P has no positive root there (no retrograde light-speed orbit), as expected.

### Generalisation: monotonicity of T_min (Peng's open companion claim)
Fix M > 0. Let K = {(a, Q): a >= 0, a^2 + Q^2 <= M^2} and r_+(a,Q) = M + sqrt(M^2 - a^2 - Q^2). Define
  m(a,Q) := inf{ x > 0 : P(x) = 0 for some r > r_+ } = inf_{r > r_+} x1(r).
The second equality holds because every positive root is >= x1(r). So T_min = 2pi m.

**Attainment.** f(r) := x1(r) = N/D is continuous on [r_+, ∞) if a > 0, since D(r_+) = a g > 0. If a = 0 it is continuous on (r_+, ∞), where f = r^2/sqrt(Δ) -> ∞ as r -> r_+. Theorem A gives f(r) >= r + M -> ∞. Hence min f is attained at some r* in [r_+, ∞), with r* > r_+ if a = 0. By continuity, m = f(r*), and f(r*) >= r* + M > a.

**Theorem B (|Q|).** If (a, Q), (a, Q') ∈ K with Q'^2 > Q^2, then m(a, Q') < m(a, Q).

Proof. r_+(a, Q') < r_+(a, Q) <= r*, so r* is admissible for Q'. Let x* = f(r*). Then P_Q(x*) = 0 at r* (I5; at r* = r_+ also, since Δ = 0 there). Now
  P_{Q'}(x*) = P_Q(x*) + (Q'^2 - Q^2)(x* - a)^2 > 0,
and P_{Q'}(0) < 0 by (H3). By the IVT, P_{Q'} has a root in (0, x*) at radius r*, so m(a, Q') < x* = m(a, Q). []

**Theorem C (a).** If (a, Q), (a', Q) ∈ K with a < a', then m(a', Q) < m(a, Q).

Proof. r_+(a', Q) < r_+(a, Q) <= r*, so r* is admissible for a'. Let x* = f(r*) and y = x* - a > 0. Then
  P_{a'}(x*) - P_a(x*) = (a' - a)[2(g y - a r^2) - (r^2 + g)(a' - a)].   (I7)
Bound the second term first. It is <= (r^2 + 2Mr)(M - a) <= 3 r^2 (M - a), using g <= 2Mr <= 2r^2 and a' <= M.

(i) r* > r_+ (interior minimum). Here Δ > 0 and D > 0, so f is C^1 near r*. Differentiating P(f(r), r) = 0 gives P_x f' + P_r = 0, with P_x = 2r^2 sqrt(Δ) > 0. So f'(r*) = 0 implies P_r(x*, r*) = 0, where P_r = 2r x^2 - 4r^3 - 2a^2 r - 2M(x - a)^2. The identity
  r P_r/2 - P = s y^2 - r^4,   with s = Mr - Q^2 > 0,   (I8)
then gives y^2 = r^4/s, so y = r^2/sqrt(s). This is the light-ring relation b_ph = a + r^2/sqrt(Mr - Q^2). Using g = Mr + s and AM-GM:
  g/sqrt(s) >= 2 sqrt(Mr) >= 2M.
Hence 2(g y - a r^2) = 2r^2(g/sqrt(s) - a) >= 2r^2(2M - a), and the bracket in (I7) is >= 2r^2(2M - a) - 3r^2(M - a) = r^2(M + a) > 0.

(ii) r* = r_+ (only possible if a > 0). Here Δ = 0, g = r^2 + a^2, x* = (r^2 + a^2)/a and y = r^2/a (I9). The first term 2(gy - ar^2) equals 2r^4/a. Then 2r^4/a > 3r^2(M - a) holds because 2r^2 >= 2M^2 > (3/4)M^2 >= 3a(M - a).

In both cases P_{a'}(x*) > 0 and P_{a'}(0) < 0. By the IVT, m(a', Q) < x* = m(a, Q). []

Since m is homogeneous of degree 1 in (M, a, Q), Theorems B and C say: T_min/M is strictly decreasing in |Q|/M at fixed a/M, and in a/M at fixed Q/M, on the whole KN parameter region. This is the monotonicity claim of Peng / Liu et al. (2505.23000), which the lit-check lists as open (numerical only).

Further consequences:
- m(a, Q) > 2M except at extremal Kerr, where the infimum 2M is not attained.
- On the extremal boundary, f(r_+ = M) = (M^2 + a^2)/a. This matches the lit-check's 2pi(2M^2 - Q^2)/a.
- The bound T(r) >= 2pi(r + M) is the natural sharp pointwise strengthening: it is equality for extremal Kerr at every r.

## What was actually proved (precise)
1. The parent target exactly as frozen, with the strict conclusion T > 4piM. Only r > M was used.
2. Theorem A: for M > 0, a ∈ ℝ, a^2 + Q^2 <= M^2, r > M, every T > 0 solving (4) satisfies T >= 2pi(r + M). Equality holds iff a = M and Q = 0. For a < 0 the inequality is strict.
3. Infimum over the admissible set is 4piM, approached only as (a, Q, r) -> (M, 0, M).
4. Theorems B and C: strict monotonicity of T_min/M in |Q|/M and in a/M.

## What blocks the rest
Nothing for the stated target.

Lean candidate steps (all elementary, nlinarith/field_simp level):
- (s1) r > M from Real.sqrt_nonneg.
- (s2) clear denominators with r^2 > 0 to get P(T/(2pi)) = 0, via identity I0.
- (s3) the bound a <= M.
- (s4) the identity P = P_e - e(x-a)^2.
- (s5) the Key Lemma, split on the sign of u^2 - a^2, using the explicit I2/I3 forms. Alternatively, a single nlinarith certificate: for x < r + M, write P_e(x) = P_e(X) + P_e'(X)(x - X) + c(x - X)^2. If c >= 0, use the convex combination with P_e(0) instead.
- (s6) the conclusion T >= 2pi(r+M) > 4piM.

## Useful lemmas (independently checkable)
- (I1) discriminant = r^4 Δ.
- (I2) P_e(r+M) = -(M-a)^2(2u^2 + 2u(M-a) + 2Mu + (M-a)^2).
- (I3) P_e'(r+M) = 2u(r^2 - (M-a)^2) + 2a(M-a)^2.
- (I5/I6) closed form x1 = N/D, valid through the ergosurface.
- (I7) the a-difference identity.
- (I8) the light-ring identity r P_r/2 - P = (Mr - Q^2)(x-a)^2 - r^4.
Proofs are the expansions, all checked exactly in the script below.

## Computational evidence
- `problems/kerr-newman-hod-orbital-period-bound/attempts/solverB/check_identities.py` (stdlib Fractions). Every identity above was checked at 3000 random rational points each, and all pass.
- `problems/kerr-newman-hod-orbital-period-bound/attempts/solverB/check_numeric.py`, floating point, with these results:
  - Over 3e5 random configurations, including a < 0 and 1.2e5 ergoregion samples, the minimum of (x - (r+M))/(r+M) is +4e-8.
  - The P_r formula agrees with finite differences.
  - On a 41x41 grid, m(a, Q) has no monotonicity violations.
  - At interior minimisers, (x - a)^2 (Mr - Q^2) = r^4 holds to 7e-8.
  - m(1, 0) = 2 and m(0, 0) = 3 sqrt(3), as expected.
- `problems/kerr-newman-hod-orbital-period-bound/attempts/solverB/poly.py` is a small exact polynomial expander, used to discover I2 and I3.
