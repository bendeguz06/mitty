# Attempt: probe proof (ORCHESTRATOR §3b, carried forward by §3b″ cheap confirm)

Source: the "Argument / sketch" section of probe.md (prober, opus, 2026-12-11), copied verbatim by the orchestrator.
Cheap confirm passed:
- confirm-cas: CONFIRMED (compute/confirm/report.md)
- confirm verifier: CORRECT (verification_confirm.md)
- method re-check: NOVEL (novelty_check.md)

**Erratum (from confirm-cas and the confirm verifier):** in the side remark about N > 0, "a^2 b^2 G < ab" must read "< |ab|". The main argument does not use this remark.

## Argument / sketch (complete for TRIVIAL; crux and plan for TRACTABLE; best attempt for HARD)

Set r+ = 1, G = g^2, Xa = 1 - G a^2 > 0, Xb = 1 - G b^2 > 0, alpha = 1 + a^2, beta = 1 + b^2, s = a^2 + b^2, P = a^2 b^2.

**Step 0 (normal form).** From statement.md,
  A/(2pi^2) = N/(Xa Xb),  N := alpha beta + abq,
  2V/pi^2 = W/(3 Xa^2 Xb^2),
  W := alpha beta [3 + s(1-2G) + P G(G-2)] - 2abq [-2 + s(G-1) + 2PG] + q^2 [s - 2PG].
Hence R^12 = (2V/pi^2)^3 (2pi^2/A)^4 = W^3 / (27 N^4 Xa^2 Xb^2). This identity also appears in compute/report.md,
checked exactly at 50 points.

**Step 1 (the three brackets in terms of Xa, Xb).** Direct expansion:
  Xa Xb = 1 - Gs + G^2 P,
  alpha Xb = 1 + a^2 - G b^2 - GP,   beta Xa = 1 + b^2 - G a^2 - GP.
So
  (i)   Xa Xb + alpha Xb + beta Xa = 3 + s - 2Gs + G^2 P - 2GP = 3 + s(1-2G) + PG(G-2);
  (ii)  -(alpha Xb + beta Xa) = -2 - s + Gs + 2GP = -2 + s(G-1) + 2PG;
  (iii) a^2 Xb + b^2 Xa = s - 2GP.
Substituting:
  W = alpha beta Xa Xb + Xb [alpha^2 beta + 2 alpha abq + a^2 q^2] + Xa [alpha beta^2 + 2 beta abq + b^2 q^2].
Since alpha^2 beta = alpha^2 + (alpha b)^2 and beta^2 alpha = beta^2 + (beta a)^2,
  W = u + v + w, where
  u := alpha beta Xa Xb,
  v := Xb * Xq,  Xq := alpha^2 + (alpha b + a q)^2,
  w := Xa * Yq,  Yq := beta^2 + (beta a + b q)^2.
Hand check at a = 0.5, b = 0.3, q = -0.4, G = 1: the direct formula and u+v+w both give W = 3.40619375.

**Step 2 (AM-GM).** Xa, Xb > 0 gives u > 0, v >= 0, w >= 0. For nonnegative reals, (u+v+w)^3 >= 27 uvw, so
  W^3 >= 27 * alpha beta Xa Xb * Xb Xq * Xa Yq = 27 Xa^2 Xb^2 * (alpha beta Xq Yq).
G has dropped out.

**Step 3 (polynomial identity).**
  alpha beta Xq Yq - N^4 = q^2 [ (a^2 + b^2) N^2 + a^2 b^2 q^2 ].
Derivation. Put t = abq. Then Xq = alpha^2 beta + 2 alpha t + t^2/b^2 and Yq = alpha beta^2 + 2 beta t + t^2/a^2
(for a, b != 0; the final identity is polynomial, so it extends by continuity). Expanding:
  alpha beta Xq Yq = alpha^4 beta^4 + 4 alpha^3 beta^3 t + alpha^2 beta^2 (alpha/a^2 + 4 + beta/b^2) t^2
    + 2 alpha beta (alpha/a^2 + beta/b^2) t^3 + alpha beta t^4/(a^2 b^2),
  N^4 = (alpha beta + t)^4 = alpha^4 beta^4 + 4 alpha^3 beta^3 t + 6 alpha^2 beta^2 t^2 + 4 alpha beta t^3 + t^4.
Using alpha/a^2 = 1 + 1/a^2, beta/b^2 = 1 + 1/b^2 and alpha beta - a^2 b^2 = 1 + s, the difference is
  t^2 [ (s/P) alpha^2 beta^2 + 2 (s/P) alpha beta t + (1+s) t^2/P ]
  = (t^2/P) [ s (alpha beta + t)^2 + t^2 ] = q^2 [ s N^2 + a^2 b^2 q^2 ].
Hand checks: (a,b,q) = (1,1,-1): 100 - 81 = 19 = 1*(2*9 + 1). (2,1,-3): 1300 - 256 = 1044 = 9*(5*16 + 36).
(1,2,1): 21460 - 20736 = 724 = 5*144 + 4.

**Conclusion.** For every admissible point (in fact whenever Xa, Xb > 0 and N != 0):
  R^12 = W^3/(27 N^4 Xa^2 Xb^2) >= alpha beta Xq Yq / N^4 = 1 + q^2 [ (a^2+b^2) N^2 + a^2 b^2 q^2 ] / N^4 >= 1.
So R >= 1 whenever R is defined (A > 0, i.e. N > 0; then W = u+v+w > 0, so V > 0 is automatic).
- Equality case: R = 1 forces q^2 [s N^2 + P q^2] = 0 and u = v = w. If q = 0, u = v gives Xa = alpha, so a = 0, and
  likewise b = 0. If q != 0, then s = 0, so a = b = 0. Hence R = 1 iff a = b = 0, which is RN-AdS with any q. This
  matches compute/report.md (d).
- Consistency with GJN: at a = b = eps, q = e5, the lower bound is 1 + 2 e5^2 eps^2 + O(eps^4). This is exactly the
  GJN leading term (AM-GM loses only O(eps^4), because u, v, w differ by O(eps^2)).
- Side fact: N > 0 holds automatically on the outer-horizon domain. At the extreme q = -(ab+h), h^2 = 1 + G(2+s), we
  get N = 1 + s - ab h, and a^2 b^2 h^2 < a^2 b^2 + ab(2+s) <= 3s^2/4 + s < (1+s)^2, using a^2 b^2 G < ab. (Not
  needed for the main argument.)

Re-read check (rule for published conjectures). The argument uses only the printed A and V. Both are independently
confirmed against the first law in compute/report.md (a). It never uses the sign of abq, the value of g, or T, so
neither the T typo nor the "largest root" subtlety can hide a misreading. The one ingredient that could be wrong is the
V formula itself, and that was checked exactly against CCLP charges.

