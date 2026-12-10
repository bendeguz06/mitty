"""Generate the revision-1 target JSON files for kerr-newman-polar-view-size-inequalities.

Usage (from the repo root):
    .venv/bin/python problems/kerr-newman-polar-view-size-inequalities/lean/scratch/gen.py

Writes problems/kerr-newman-polar-view-size-inequalities/lean/<key>.target.json and
scratch/stmts.json (key -> (id, statement)). Do not hand-edit a single JSON file; edit this
script and regenerate, so scratch/identity_checks.py and scratch/Targets.lean stay in sync.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEAN = HERE.parent
PID = "kerr-newman-polar-view-size-inequalities"
IMPORTS = ["Mathlib.Analysis.SpecialFunctions.Pow.Real"]
IMPORTS_IVT = ["Mathlib.Analysis.SpecialFunctions.Pow.Real", "Mathlib.Topology.Order.IntermediateValue"]

LIT = [
    "X.-H. Feng, H. Lu, 'On the Size of Rotating Black Holes', Eur. Phys. J. C 80 (2020) 551, "
    "arXiv:1911.12368 (v1 only): eq. (2.26) (polar shadow radius sqrt(a^2+eta) at xi=0), eq. (2.33) "
    "(X, Y, Z), Sec. 4 eqs. (4.2)-(4.4) (Kerr-Newman X, Delta, R_+, r_+, xi, eta), Sec. 4.1 eqs. (4.5) "
    "(cubic, largest root), (4.6), (4.7) (R_sh), (4.8)-(4.11) (lambda, sigma; closed forms; numerical claim).",
    "Mitty problem record problems/kerr-newman-polar-view-size-inequalities/ (statement.md, lit_check.md).",
]


def P(x):
    """Feng-Lu eq. (4.5) cubic, literally, at the Lean term x."""
    return f"{x} ^ 3 - 3 * m * {x} ^ 2 + (a ^ 2 + 2 * q ^ 2) * {x} + a ^ 2 * m"


N = "6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m"
RSH = f"Real.sqrt (({N}) / (r - m))"
RPH = "Real.sqrt (r ^ 2 + a ^ 2)"
RP = "Real.sqrt ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)"
X = f"3 * Real.sqrt 3 * m / {RSH}"
Y = f"{RSH} / (Real.sqrt 3 * {RPH})"
Z = f"2 * {RPH} / (3 * {RP})"
W = "4 * (r ^ 2 + a ^ 2) - 9 * (2 * m ^ 2 - q ^ 2)"
H = f"0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → {P('r')} = 0 →"
MAXH = f"(∀ s : ℝ, {P('s')} = 0 → s ≤ r)"

PARENT_ORIGINAL = (
    "Source claim (X.-H. Feng, H. Lu, arXiv:1911.12368 v1 = EPJC 80 (2020) 551). Sec. 2, eq. (2.33), verbatim: "
    "\"we define X = 3 sqrt3 M / R_sh, Y = R_sh / (sqrt3 R_ph), Z = 2 R_ph / (3 R_+) and verify that X >= 1, Y >= 1 "
    "and Z >= 1.\" Sec. 4 (Kerr-Newman in the class-one form, F = G = 1 - 2mr/rho^2 + q^2/rho^2, H = rho^2): "
    "\"X = r^2 + a^2, Delta = r^2 - 2mr + a^2 + q^2 (4.2). The horizon mean radius is R_+ = sqrt(r_+^2 + a^2), "
    "r_+ = m + sqrt(m^2 - a^2 - q^2) (4.3).\" Sec. 4.1 (theta_0 = 0, observer on the rotation axis): \"The radius of "
    "the relevant photon orbits R_ph = sqrt(r_ph^2 + a^2) is determined by the largest root of the cubic polynomial "
    "r_ph^3 - 3m r_ph^2 + (a^2 + 2q^2) r_ph + a^2 m = 0 (4.5) ... The shadow remains a round disk, and the radius is "
    "R_sh = sqrt((6m r_ph^2 - 4q^2 r_ph - 2a^2 m)/(r_ph - m)) (4.7) ... We introduce the dimensionless parameters "
    "(lambda, sigma) by a/m = lambda sqrt(1 - sigma^2), q/m = lambda sigma (4.8). Both parameters lie in the region "
    "[0,1]. ... Our numerical contour plots indicate that X >= 1, Y >= 1 and Z >= 1 for all lambda, sigma in [0,1].\" "
    "The paper says \"The general proof appears to be formidable\" and gives numerics only. "
    "FORMAL TARGET = that Kerr-Newman theta_0 = 0 claim, all three inequalities. "
    "LEAN ENCODING (all variables real, G = c = 1): m = mass parameter, a = rotation parameter, q = charge, "
    "r = r_ph. MASS: M = m (Sec. 3 'The solution has mass M = m'; the KN metric (4.1) has the same ADM mass), so "
    "M is written as m. DOMAIN: 0 < m and a^2 + q^2 <= m^2 (black hole, extremal lambda = 1 included); a and q "
    "of any sign. The paper's (lambda, sigma) in [0,1]^2 maps onto {a >= 0, q >= 0, a^2 + q^2 <= m^2} "
    "(lambda = sqrt(a^2+q^2)/m, sigma = q/(lambda m)), and the cubic, r_+, R_+, R_ph and R_sh depend on a and q "
    "only through a^2 and q^2, so allowing both signs states exactly the same claim. "
    "LARGEST ROOT: encoded literally by two hypotheses, p(r) = 0 and (forall s, p(s) = 0 -> s <= r), with "
    "p(x) = x^3 - 3 m x^2 + (a^2 + 2 q^2) x + a^2 m written exactly as (4.5). No derived characterisation "
    "(r >= 2m, r in [2m, 3m], the trigonometric closed form (4.6)) is assumed; r >= 2m is a lemma "
    "(kn-size-ph-ge-2m) proved from the maximality hypothesis. Existence of a largest root at every domain point "
    "(non-vacuity of the universally quantified statement) is the separate companion target "
    "kerr-newman-polar-photon-root-exists; it is not part of this target. "
    "CONCLUSION: X >= 1 /\\ Y >= 1 /\\ Z >= 1 with X = 3 * sqrt 3 * m / R_sh, Y = R_sh / (sqrt 3 * R_ph), "
    "Z = 2 * R_ph / (3 * R_+), R_sh = sqrt((6 m r^2 - 4 q^2 r - 2 a^2 m)/(r - m)) (4.7 verbatim), "
    "R_ph = sqrt(r^2 + a^2), R_+ = sqrt((m + sqrt(m^2 - a^2 - q^2))^2 + a^2) (4.3 verbatim), all written out "
    "literally: no squaring, no cancellation, no substitution of the cubic. NOT included: the equality case "
    "(a = q = 0; not stated in the source), the monotonicity remark ('the bigger the angular momentum, the smaller "
    "is the black hole size'), and the theta_0 = pi/2 case (Sec. 4.2). "
    "SOURCE-FORMULA CHECKS (formalizer, exact sympy, scratch/identity_checks.py): (i) the numerator of -xi in (4.4) "
    "equals the cubic (4.5), so xi(r_ph) = 0 <=> (4.5) for a != 0, matching the general rule xi(r^0_ph) = 0 of Sec. 2; "
    "(ii) (4.7) agrees with the general definition (2.26) R_sh = sqrt(a^2 + eta(r^0_ph)): (a^2 + eta)(r - m) - "
    "(6mr^2 - 4q^2 r - 2a^2 m) has numerator divisible by the cubic; (iii) at a = 0 (Reissner-Nordstrom, where "
    "(4.4) is singular) (4.7) at the largest root r = (3m + sqrt(9m^2 - 8q^2))/2 equals the RN shadow radius "
    "r^2/sqrt(r^2 - 2mr + q^2); (iv) the literal X, Y, Z agree numerically with the paper's closed forms "
    "(4.9)-(4.10), its extremal forms (4.11), and its extremal Kerr values X = 1.0762, Y = 1.0668, Z = 1.2318 "
    "(Sec. 3.1); (v) the largest real root of (4.5) agrees with (4.6) numerically. "
    "LEAN CONVENTIONS (Real.sqrt of a negative = 0, x/0 = 0) play no role on the domain: m^2 - a^2 - q^2 >= 0 "
    "by hypothesis; every largest root satisfies 2m <= r <= 3m (lemmas kn-size-ph-ge-2m, kn-size-ph-le-3m), "
    "so r - m >= m > 0; (r + m)(6mr^2 - 4q^2 r - 2a^2 m) = 4 r^2 (2mr - q^2) - 2m p(r) (exact identity) and "
    "2mr - q^2 >= 4m^2 - m^2 > 0, so the R_sh radicand is > 0 and R_sh > 0; r^2 + a^2 >= 4m^2 > 0, so "
    "sqrt 3 * R_ph > 0; R_+^2 >= m^2 > 0, so 3 R_+ > 0. Hence all radicands are nonnegative and all three "
    "denominators are strictly positive (checked symbolically, on a numerical grid, and by the full-tactic "
    "scratch proof scratch/Targets.lean, which is not evidence)."
)


def inter(text):
    return ("Intermediate lemma for kerr-newman-polar-view-size-inequalities (not a claim of the source). " + text)


T = {}
T["parent"] = (PID, f"∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → {P('r')} = 0 → {MAXH} → {X} ≥ 1 ∧ {Y} ≥ 1 ∧ {Z} ≥ 1",
               PARENT_ORIGINAL, IMPORTS)

T["existence"] = (
    "kerr-newman-polar-photon-root-exists",
    f"∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → ∃ r : ℝ, {P('r')} = 0 ∧ ∀ s : ℝ, {P('s')} = 0 → s ≤ r",
    "Non-vacuity companion for kerr-newman-polar-view-size-inequalities (not a claim of the source and not needed "
    "for its proof): for every m > 0 and a, q with a^2 + q^2 <= m^2 the Feng-Lu cubic (4.5) "
    "p(x) = x^3 - 3 m x^2 + (a^2 + 2 q^2) x + a^2 m has a largest real root, i.e. some r with p(r) = 0 and "
    "s <= r for every real root s, so the parent's hypotheses are satisfiable at every domain point. Proof idea: "
    "p(2m) <= 0 <= p(3m) and IVT give a root r in [2m, 3m] (kn-size-root-ivt); p is strictly increasing on "
    "[2m, infinity) (kn-size-cubic-mono), so no root exceeds r.",
    IMPORTS_IVT)

T["cubic-diff"] = (
    "kn-size-cubic-diff",
    f"∀ m a q r s : ℝ, ({P('s')}) - ({P('r')}) = (s - r) * (s ^ 2 + (r - 3 * m) * s + (r ^ 2 - 3 * m * r + a ^ 2 + 2 * q ^ 2))",
    inter("Polynomial identity: p(s) - p(r) = (s - r)(s^2 + (r - 3m) s + r^2 - 3mr + a^2 + 2q^2) for the cubic "
          "(4.5) p(x) = x^3 - 3mx^2 + (a^2+2q^2)x + a^2 m. Pure ring identity."),
    IMPORTS)

T["quad-root"] = (
    "kn-size-quad-root",
    "∀ b c x : ℝ, x ^ 2 + b * x + c ≤ 0 → ∃ s : ℝ, x ≤ s ∧ s ^ 2 + b * s + c = 0",
    inter("Generic: a monic real quadratic that is <= 0 at x has a root s >= x. Witness "
          "s = (-b + sqrt(b^2 - 4c))/2; b^2 - 4c >= (2x + b)^2 >= 0 and sqrt(b^2 - 4c) >= |2x + b| >= 2x + b."),
    IMPORTS)

T["cubic-2m-id"] = (
    "kn-size-cubic-2m-id",
    f"∀ m a q : ℝ, {P('(2 * m)')} = -(m * (4 * (m ^ 2 - a ^ 2 - q ^ 2) + a ^ 2))",
    inter("Polynomial identity: p(2m) = -m (4 (m^2 - a^2 - q^2) + a^2) for the cubic (4.5). Pure ring identity."),
    IMPORTS)

T["cubic-at-2m"] = (
    "kn-size-cubic-at-2m",
    f"∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → {P('(2 * m)')} ≤ 0",
    inter("p(2m) <= 0 on the domain, from kn-size-cubic-2m-id, m > 0, m^2 - a^2 - q^2 >= 0, a^2 >= 0."),
    IMPORTS)

T["ph-ge-2m"] = (
    "kn-size-ph-ge-2m",
    f"∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → {P('r')} = 0 → {MAXH} → 2 * m ≤ r",
    inter("The largest root of (4.5) is >= 2m. Hypotheses are exactly the parent's. Proof: suppose r < 2m. By "
          "kn-size-cubic-diff with p(r) = 0, p(2m) = (2m - r) g(2m) where g(s) = s^2 + (r - 3m)s + r^2 - 3mr + a^2 "
          "+ 2q^2; p(2m) <= 0 (kn-size-cubic-at-2m) and 2m - r > 0 give g(2m) <= 0; kn-size-quad-root gives s >= 2m "
          "with g(s) = 0, hence p(s) = 0 by kn-size-cubic-diff, so s <= r < 2m by maximality: contradiction. "
          "No intermediate value theorem is needed."),
    IMPORTS)

T["le3m-id"] = (
    "kn-size-le3m-id",
    f"∀ m a q r : ℝ, r ^ 2 * (3 * m - r) + ({P('r')}) = (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m",
    inter("Polynomial identity: r^2 (3m - r) + p(r) = (a^2 + 2q^2) r + a^2 m for the cubic (4.5). Pure ring identity."),
    IMPORTS)

T["ph-le-3m"] = (
    "kn-size-ph-le-3m",
    f"∀ m a q r : ℝ, 0 < m → 2 * m ≤ r → {P('r')} = 0 → r ≤ 3 * m",
    inter("Any root r >= 2m of (4.5) satisfies r <= 3m: by kn-size-le3m-id, r^2 (3m - r) = (a^2+2q^2) r + a^2 m "
          ">= 0 and r^2 > 0."),
    IMPORTS)

T["y-id"] = (
    "kn-size-y-id",
    f"∀ m a q r : ℝ, (r + m) * ({N} - 3 * (r ^ 2 + a ^ 2) * (r - m)) = 2 * r * (2 * m * r - q ^ 2) * (3 * m - r) + (m - 3 * r) * ({P('r')})",
    inter("Polynomial identity (exact sympy check, remainder 0): (r + m)(N - 3(r^2 + a^2)(r - m)) = "
          "2r(2mr - q^2)(3m - r) + (m - 3r) p(r), N = 6mr^2 - 4q^2 r - 2a^2 m the (4.7) numerator. Pure ring identity."),
    IMPORTS)

T["y-poly"] = (
    "kn-size-y-poly",
    f"∀ m a q r : ℝ, {H} 3 * (r ^ 2 + a ^ 2) * (r - m) ≤ {N}",
    inter("Y-inequality in polynomial form: 3(r^2 + a^2)(r - m) <= N. From kn-size-y-id with p(r) = 0: "
          "(r + m)(N - 3(r^2+a^2)(r-m)) = 2r(2mr - q^2)(3m - r) >= 0 (r >= 2m > 0, 2mr - q^2 >= 4m^2 - m^2 > 0, "
          "r <= 3m), and r + m > 0."),
    IMPORTS)

T["y-final"] = (
    "kn-size-y-final",
    "∀ A B d : ℝ, 0 < d → 0 < B → 3 * B * d ≤ A → Real.sqrt (A / d) / (Real.sqrt 3 * Real.sqrt B) ≥ 1",
    inter("Generic sqrt/division step for Y: if d > 0, B > 0 and 3Bd <= A then sqrt(A/d)/(sqrt 3 sqrt B) >= 1 "
          "(3B <= A/d, sqrt 3 sqrt B = sqrt(3B) <= sqrt(A/d), denominator > 0)."),
    IMPORTS)

T["y"] = (
    "kn-size-y",
    f"∀ m a q r : ℝ, {H} {Y} ≥ 1",
    inter("Y >= 1 (Feng-Lu (2.33), (4.7)) written literally, for a root r of (4.5) with 2m <= r <= 3m. From "
          "kn-size-y-poly and kn-size-y-final with A = N, B = r^2 + a^2, d = r - m (d >= m > 0, B >= 4m^2 > 0)."),
    IMPORTS)

T["x-id"] = (
    "kn-size-x-id",
    f"∀ m a q r : ℝ, (r + m) * (27 * m ^ 2 * (r - m) - ({N})) = m * (3 * m - r) * (8 * r ^ 2 - 3 * m * r - 9 * m ^ 2) + 4 * q ^ 2 * r ^ 2 + 2 * m * ({P('r')})",
    inter("Polynomial identity (exact sympy check): (r + m)(27 m^2 (r - m) - N) = m(3m - r)(8r^2 - 3mr - 9m^2) "
          "+ 4q^2 r^2 + 2m p(r). Pure ring identity."),
    IMPORTS)

T["x-poly"] = (
    "kn-size-x-poly",
    f"∀ m a q r : ℝ, {H} {N} ≤ 27 * m ^ 2 * (r - m)",
    inter("X-inequality in polynomial form: N <= 27 m^2 (r - m). From kn-size-x-id with p(r) = 0; "
          "8r^2 - 3mr - 9m^2 = 8(r - 2m)^2 + 29m(r - 2m) + 17m^2 > 0 for r >= 2m; 3m - r >= 0; r + m > 0."),
    IMPORTS)

T["x-final"] = (
    "kn-size-x-final",
    "∀ m A d : ℝ, 0 < m → 0 < d → 0 < A → A ≤ 27 * m ^ 2 * d → 3 * Real.sqrt 3 * m / Real.sqrt (A / d) ≥ 1",
    inter("Generic sqrt/division step for X: if m, d, A > 0 and A <= 27 m^2 d then 3 sqrt 3 m / sqrt(A/d) >= 1 "
          "(0 < A/d <= 27 m^2, sqrt(A/d) <= sqrt(27 m^2) = 3 sqrt 3 m)."),
    IMPORTS)

T["x"] = (
    "kn-size-x",
    f"∀ m a q r : ℝ, {H} {X} ≥ 1",
    inter("X >= 1 (Feng-Lu (2.33), (4.7)) written literally, for a root r of (4.5) with 2m <= r <= 3m. From "
          "kn-size-x-poly, kn-size-x-final (A = N, d = r - m) and N > 0, which follows from kn-size-y-poly "
          "(N >= 3(r^2 + a^2)(r - m) > 0)."),
    IMPORTS)

T["w-id"] = (
    "kn-size-w-id",
    f"∀ m a q r : ℝ, (r + m) * ({W}) = 2 * m * (8 * r ^ 2 - 9 * m * r - 9 * m ^ 2) + q ^ 2 * (r + 9 * m) + 4 * ({P('r')})",
    inter("Polynomial identity (exact sympy check): (r + m)(4(r^2 + a^2) - 9(2m^2 - q^2)) = "
          "2m(8r^2 - 9mr - 9m^2) + q^2 (r + 9m) + 4 p(r). Pure ring identity."),
    IMPORTS)

T["w-pos"] = (
    "kn-size-w-pos",
    f"∀ m a q r : ℝ, {H} 0 ≤ {W}",
    inter("W = 4(r^2 + a^2) - 9(2m^2 - q^2) >= 0. From kn-size-w-id with p(r) = 0; "
          "8r^2 - 9mr - 9m^2 = 8(r - 2m)^2 + 23m(r - 2m) + 5m^2 > 0 for r >= 2m; r + m > 0. "
          "(W = 4 R_ph^2 - 9 (R_+^2 - 2m sqrt(m^2 - a^2 - q^2)).)"),
    IMPORTS)

T["z-id"] = (
    "kn-size-z-id",
    f"∀ m a q r : ℝ, 2 * r * (r + m) ^ 2 * (({W}) ^ 2 - 324 * m ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2)) = (2 * m * r - q ^ 2) * (r ^ 2 * (3 * m - r) * (51 * m ^ 2 + 50 * m * r - r ^ 2) + a ^ 2 * (r + m) * (r + 9 * m) ^ 2) + (r + m) * (32 * a ^ 2 * r + 198 * m ^ 2 * r + 81 * m * q ^ 2 + 126 * m * r ^ 2 + 81 * q ^ 2 * r + 32 * r ^ 3) * ({P('r')})",
    inter("Polynomial identity (exact sympy check, the multiplier of p(r) computed by polynomial division with "
          "remainder 0): 2r(r + m)^2 (W^2 - 324 m^2 (m^2 - a^2 - q^2)) = (2mr - q^2)[r^2 (3m - r)(51m^2 + 50mr - r^2) "
          "+ a^2 (r + m)(r + 9m)^2] + (r + m)(32a^2 r + 198m^2 r + 81m q^2 + 126m r^2 + 81q^2 r + 32r^3) p(r), "
          "W = 4(r^2 + a^2) - 9(2m^2 - q^2). This is the squared Z-inequality (the lit-checker's D >= 0 with the "
          "bound q^2 <= r(3m - r)/2 made exact via a^2 (r + m) = 3mr^2 - r^3 - 2q^2 r at roots). Pure ring identity."),
    IMPORTS)

T["z-poly"] = (
    "kn-size-z-poly",
    f"∀ m a q r : ℝ, {H} 324 * m ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) ≤ ({W}) ^ 2",
    inter("Squared Z-inequality: 324 m^2 (m^2 - a^2 - q^2) <= W^2. From kn-size-z-id with p(r) = 0: RHS bracket "
          ">= 0 since 2mr - q^2 > 0, r^2 >= 0, 3m - r >= 0, 51m^2 + 50mr - r^2 = 51m^2 + 47mr + r(3m - r) > 0, "
          "a^2 >= 0, (r + m)(r + 9m)^2 >= 0; and 2r(r + m)^2 > 0."),
    IMPORTS)

T["horizon-id"] = (
    "kn-size-horizon-id",
    "∀ m a q d : ℝ, (m + d) ^ 2 + a ^ 2 = 2 * m ^ 2 - q ^ 2 + 2 * m * d + (d ^ 2 - (m ^ 2 - a ^ 2 - q ^ 2))",
    inter("Polynomial identity: (m + d)^2 + a^2 = 2m^2 - q^2 + 2md + (d^2 - (m^2 - a^2 - q^2)); with "
          "d = sqrt(m^2 - a^2 - q^2) the last bracket vanishes, giving R_+^2 = 2m^2 - q^2 + 2m d. Pure ring identity."),
    IMPORTS)

T["z-horizon"] = (
    "kn-size-z-horizon",
    "∀ m a q B : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 0 ≤ 4 * B - 9 * (2 * m ^ 2 - q ^ 2) → 324 * m ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) ≤ (4 * B - 9 * (2 * m ^ 2 - q ^ 2)) ^ 2 → 9 * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2) ≤ 4 * B",
    inter("Removing the inner square root: with d = sqrt(m^2 - a^2 - q^2) >= 0, d^2 = m^2 - a^2 - q^2, "
          "(18 m d)^2 <= V^2 and V >= 0 give 18 m d <= V, V = 4B - 9(2m^2 - q^2); then by kn-size-horizon-id "
          "9 R_+^2 = 9(2m^2 - q^2) + 18 m d <= 4B."),
    IMPORTS)

T["horizon-pos"] = (
    "kn-size-horizon-pos",
    "∀ m a q : ℝ, 0 < m → 0 < (m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2",
    inter("R_+^2 > 0: m + sqrt(...) >= m > 0."),
    IMPORTS)

T["z-ratio"] = (
    "kn-size-z-ratio",
    "∀ U V : ℝ, 0 < U → 9 * U ≤ 4 * V → 2 * Real.sqrt V / (3 * Real.sqrt U) ≥ 1",
    inter("Generic sqrt/division step for Z: if U > 0 and 9U <= 4V then 2 sqrt V / (3 sqrt U) >= 1 "
          "(3 sqrt U = sqrt(9U) <= sqrt(4V) = 2 sqrt V, 3 sqrt U > 0)."),
    IMPORTS)

T["z"] = (
    "kn-size-z",
    f"∀ m a q r : ℝ, {H} {Z} ≥ 1",
    inter("Z >= 1 (Feng-Lu (2.33), (4.3)) written literally, for a root r of (4.5) with 2m <= r <= 3m. From "
          "kn-size-z-ratio (U = R_+^2, V = r^2 + a^2), kn-size-horizon-pos, kn-size-z-horizon (B = r^2 + a^2), "
          "kn-size-w-pos and kn-size-z-poly."),
    IMPORTS)

T["cubic-at-3m"] = (
    "kn-size-cubic-at-3m",
    f"∀ m a q : ℝ, 0 ≤ m → 0 ≤ {P('(3 * m)')}",
    inter("p(3m) = m(4a^2 + 6q^2) >= 0 for the cubic (4.5). Used only for the existence companion."),
    IMPORTS)

T["cubic-mono"] = (
    "kn-size-cubic-mono",
    f"∀ m a q r s : ℝ, 0 < m → 2 * m ≤ r → r < s → {P('r')} < {P('s')}",
    inter("The cubic (4.5) is strictly increasing on [2m, infinity): by kn-size-cubic-diff, p(s) - p(r) = (s - r) g "
          "with g = s(s - 2m) + r(r - 2m) + (s - m)(r - m) - m^2 + a^2 + 2q^2 > 0 when s > r >= 2m. Used only for "
          "the existence companion."),
    IMPORTS)

T["root-ivt"] = (
    "kn-size-root-ivt",
    f"∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → ∃ r : ℝ, 2 * m ≤ r ∧ r ≤ 3 * m ∧ {P('r')} = 0",
    inter("The cubic (4.5) has a root in [2m, 3m]: intermediate value theorem (intermediate_value_Icc) for the "
          "continuous polynomial with p(2m) <= 0 <= p(3m) (kn-size-cubic-at-2m, kn-size-cubic-at-3m). Used only "
          "for the existence companion."),
    IMPORTS_IVT)


def main():
    stmts = {}
    for key, (tid, stmt, orig, imps) in T.items():
        rec = {"id": tid, "problem": PID, "revision": 1, "original": orig, "literature": LIT,
               "statement": stmt, "imports": imps, "assumptions": []}
        (LEAN / f"{key}.target.json").write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n")
        stmts[key] = [tid, stmt]
    (HERE / "stmts.json").write_text(json.dumps(stmts, ensure_ascii=False, indent=1) + "\n")
    print(len(T), "targets written")


if __name__ == "__main__":
    main()
