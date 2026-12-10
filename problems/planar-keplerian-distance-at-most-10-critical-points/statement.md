# planar-keplerian-distance-at-most-10-critical-points

**Slug:** `planar-keplerian-distance-at-most-10-critical-points`
**Source:** G. F. Gronchi, G. Baù, C. Grassi, "Revisiting the computation of the critical points of the Keplerian distance", Celest. Mech. Dyn. Astron. 135 (2023), art. 48, https://arxiv.org/abs/2305.13900 (v2, 24 May 2023), Sect. 7 (eqs. (35)-(41) and the paragraph after (41)).
**Source type:** arXiv paper; conjecture supported by numerical tests; extends Problem 8 of Albouy-Cabral-Santos, Celest. Mech. 113 (2012), arXiv:1305.3191.
**Recorded:** 2026-12-04 (scout); statement file written 2026-12-10 (lit-checker triage).

**STATUS NOTE (2026-12-10): the conjecture as stated appears to be FALSE.** See lit_check.md (Goel, Hexagon 2612.00926, explicit rational 12-point example; independently reproduced numerically by the lit-checker). Do not attack the "<= 10" statement as an open proof target.

## Exact statement (verbatim from the source, Sect. 7)

"... the trigonometric polynomial in (41) has, in general, degree 5 in cos f1, sin f1. Therefore, we can not have more than 10 critical points which do not correspond to trajectory intersections. Then, the maximum number of critical points of d^2 (including intersections) for two elliptic orbits in the planar case is at most 12. However, we remark that this bound has never been reached in our numerical tests, where we got at most 10 critical points that we think is the maximum number. This conjecture adds a new question to Problem 8 in [1]."

## Definitions (from Sects. 2 and 7)

- Two confocal Keplerian ellipses E1, E2 with common focus at the origin, in the same plane, eccentricities 0 < e1, e2 < 1, semilatus recta p1, p2 > 0.
- X1 = (r1 cos f1, r1 sin f1), r1 = p1/(1 + e1 cos f1) (omega1 = 0 w.l.o.g. by rotation);
  X2 = (r2 cos(f2 + w2), r2 sin(f2 + w2)), r2 = p2/(1 + e2 cos f2); f1, f2 true anomalies, w2 the relative argument of perihelion.
- Keplerian distance d = |X1 - X2|; the object is the squared distance d^2 on the torus (f1, f2) in (R/2piZ)^2, equivalently in eccentric anomalies (u1, u2). "Critical points" = zeros of grad d^2, **including** crossing points (d = 0, which are minima of d^2). In the source's Table 3 (the 10-point example) two of the ten critical points are the two crossing points with d = 0.
- Non-crossing critical points: tau1 and tau2 parallel and both orthogonal to X2 - X1, giving system (35)-(36) -> (38)-(41); (41) is a trigonometric polynomial in f1 of degree 5, so at most 10 such points, plus at most 2 crossings: total <= 12 (proved).

## Conjecture as recorded

For two coplanar confocal ellipses (0 < e1, e2 < 1, any p1, p2, any w2) with finitely many critical points of d^2, the total number of critical points (crossings included) is at most 10. (Proved bound: 12. Attained: 10, Table 2 of the source: q1 = 0.16582, e1 = 0.84577, q2 = 1, e2 = 0.2, omega1 = 9.09466 deg, omega2 = 10 deg, i = Omega = 0.) Circle-ellipse planar case: maximum 6 (proved in the same paper). The sentence "this conjecture" is informal ("we think is the maximum number"); the 10 is a numerical belief, not a formal Conjecture environment.

## Interpretation notes

- Count includes crossings; generic (nondegenerate) count is even and equals 2 x #saddles by Morse theory on the torus (chi = 0: #min + #max = #saddle).
- Degenerate cases (coinciding ellipses; concentric circles) give infinitely many critical points and are excluded.
- The source's "(41) has degree 5" counts roots in f1 only; each f1-root fixes f2 uniquely via (38)-(39), which is why the cap is 10.

## Known partial results

- Upper bound 12 (source). Example with 10 (source Table 2). Circle-ellipse coplanar: exactly 6 max.
- 3D ellipse-ellipse: <= 16 (Gronchi 2002, 2005), examples with 12.
- **Goel (2026, Hexagon 2612.00926, AI-assisted, unrefereed): coplanar ellipse pair with 12 nondegenerate critical points (4 min, 2 max, 6 saddles); coplanar maximum is exactly 12.**
