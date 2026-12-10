"""Generate the draft target JSONs (revision 1) for cclp-ads5-reverse-isoperimetric-abq-negative from shared
expression strings, and cross-check every Lean expression string against sympy (strings are parsed after
replacing 'Real.pi' -> 'pi' and '^' -> '**').  Run from repo root:
   .venv/bin/python problems/cclp-ads5-reverse-isoperimetric-abq-negative/lean/scratch/gen_targets.py [--write]
"""
import json
import os
import sys
import sympy as sp

SLUG = "cclp-ads5-reverse-isoperimetric-abq-negative"
OUT = os.path.join("problems", SLUG, "lean")
IMPORTS = ["Mathlib.Analysis.SpecialFunctions.Pow.Real"]

# ---------------------------------------------------------------- shared expression strings (Lean syntax)
XA = "(1 - a ^ 2 * g ^ 2)"
XB = "(1 - b ^ 2 * g ^ 2)"
NN = "((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q)"
# CGKP (3.38) right-hand side (= 2m) and CCLP (3) Delta_r at radius r
TWOM = "((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (1 + g ^ 2 * rp ^ 2) + q ^ 2 + 2 * a * b * q) / rp ^ 2"
DELTA_R = "((r ^ 2 + a ^ 2) * (r ^ 2 + b ^ 2) * (1 + g ^ 2 * r ^ 2) + q ^ 2 + 2 * a * b * q) / r ^ 2 - 2 * m"
# horizon area A (statement.md; = 4 S with S of CGKP (3.37), CCLP (9))
AREA = f"(2 * Real.pi ^ 2 * {NN} / ({XA} * {XB} * rp))"
# thermodynamic volume V (statement.md, three terms; = AFH eqs. (39)-(43); = -(16 pi/3) Theta of CGKP (3.39))
DEN6 = f"(6 * {XA} ^ 2 * {XB} ^ 2 * rp ^ 2)"
DEN3 = f"(3 * {XA} ^ 2 * {XB} ^ 2 * rp ^ 2)"
VOL = ("(Real.pi ^ 2 * (rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (3 * rp ^ 2 + (a ^ 2 + b ^ 2) * (1 - 2 * g ^ 2 * rp ^ 2)"
       " + a ^ 2 * b ^ 2 * g ^ 2 * (g ^ 2 * rp ^ 2 - 2)) / " + DEN6 +
       " - Real.pi ^ 2 * a * b * q * (-2 * rp ^ 2 + (a ^ 2 + b ^ 2) * (g ^ 2 * rp ^ 2 - 1) + 2 * a ^ 2 * b ^ 2 * g ^ 2) / "
       + DEN3 +
       " + Real.pi ^ 2 * q ^ 2 * (a ^ 2 + b ^ 2 - 2 * a ^ 2 * b ^ 2 * g ^ 2) / " + DEN6 + ")")
# corrected temperature numerator (CCLP eq. (8)) = B(rp^2)
TNUM = "(rp ^ 4 * (1 + g ^ 2 * (2 * rp ^ 2 + a ^ 2 + b ^ 2)) - (a * b + q) ^ 2)"
# polynomial objects (W = 3 Xa^2 Xb^2 rp^2 (2V/pi^2), N = Xa Xb rp A/(2 pi^2))
WW = ("((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (3 * rp ^ 2 + (a ^ 2 + b ^ 2) * (1 - 2 * g ^ 2 * rp ^ 2)"
      " + a ^ 2 * b ^ 2 * g ^ 2 * (g ^ 2 * rp ^ 2 - 2))"
      " - 2 * a * b * q * (-2 * rp ^ 2 + (a ^ 2 + b ^ 2) * (g ^ 2 * rp ^ 2 - 1) + 2 * a ^ 2 * b ^ 2 * g ^ 2)"
      " + q ^ 2 * (a ^ 2 + b ^ 2 - 2 * a ^ 2 * b ^ 2 * g ^ 2))")
FF = f"({WW} ^ 3 - 27 * rp ^ 2 * {NN} ^ 4 * {XA} ^ 2 * {XB} ^ 2)"
W0 = ("((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (3 * rp ^ 2 + (a ^ 2 + b ^ 2) * (1 - 2 * g ^ 2 * rp ^ 2)"
      " + a ^ 2 * b ^ 2 * g ^ 2 * (g ^ 2 * rp ^ 2 - 2)))")
N0 = "((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2))"
F0 = f"({W0} ^ 3 - 27 * rp ^ 2 * {N0} ^ 4 * {XA} ^ 2 * {XB} ^ 2)"
# Delta factorisation pieces, x = r^2, y = rp^2
PX = "((r ^ 2 + a ^ 2) * (r ^ 2 + b ^ 2) * (1 + g ^ 2 * r ^ 2) + q ^ 2 + 2 * a * b * q)"
PY = "((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (1 + g ^ 2 * rp ^ 2) + q ^ 2 + 2 * a * b * q)"
BX = "(g ^ 2 * r ^ 2 * rp ^ 2 * (r ^ 2 + rp ^ 2 + a ^ 2 + b ^ 2) + r ^ 2 * rp ^ 2 - (a * b + q) ^ 2)"

R_OF = lambda A, V: (f"(4 * {V} / (2 * Real.pi ^ 2)) ^ ((1:ℝ) / 4) * (2 * Real.pi ^ 2 / {A}) ^ ((1:ℝ) / 3)")
DOMAIN = "0 < rp → 0 < g → a ^ 2 * g ^ 2 < 1 → b ^ 2 * g ^ 2 < 1 → a * b * q < 0 → "
HORIZON = (f"2 * m = {TWOM} → (∀ r : ℝ, 0 < r → {DELTA_R} = 0 → r ≤ rp) → ")

LIT = [
    "M. Cvetic, G.W. Gibbons, D. Kubiznak, C.N. Pope, 'Black Hole Enthalpy and an Entropy Inequality for the "
    "Thermodynamic Volume', PRD 84 (2011) 024037, arXiv:1012.2888: eq. (4.2) (R), Sec. 4.2 (conjecture R >= 1), "
    "Sec. 3.3 eqs. (3.37)-(3.39) (CCLP thermodynamics; the printed T has g^2(r+^2+a^2+b^2), a typo), Sec. 4.2.3 "
    "(abq >= 0 claimed proved, abq < 0 numerical only), eq. (1.11) (Theta = -(D-2)V/(16 pi)).",
    "Z.W. Chong, M. Cvetic, H. Lu, C.N. Pope, 'General non-extremal rotating black holes in minimal five-dimensional "
    "gauged supergravity', PRL 95 (2005) 161301, arXiv:hep-th/0506029: eq. (3) (Delta_r), text after eq. (6) "
    "(r+ = 'the largest positive root of Delta_r = 0'), eq. (8) (kappa with g^2(2r+^2+a^2+b^2)), eq. (9) (S).",
    "M. Amo, A.M. Frassino, R.A. Hennigar, 'Entropy Bounds for Rotating AdS Black Holes', arXiv:2307.03011, "
    "Supplement Sec. E, eqs. (39)-(44) (A, V written out; r+ must be the largest root of Delta_5).",
    "Mitty problem record problems/cclp-ads5-reverse-isoperimetric-abq-negative/ (statement.md, lit_check.md, "
    "compute/report.md, lean/scratch/check_identities.out, lean/scratch/check_AV_positive.out, "
    "lean/scratch/check_W_disc*.out).",
]

PARENT_ORIGINAL = (
    "Source conjecture (CGKP arXiv:1012.2888, Sec. 4.2, verbatim): \"we make the conjecture that the ratio R defined in "
    "(4.2) actually satisfies the Reverse Isoperimetric Inequality R >= 1 for all black holes, if one uses the "
    "'thermodynamic' definition of the volume V.\" Eq. (4.2): R = ((D-1)V/A_{D-2})^{1/(D-1)} (A_{D-2}/A)^{1/(D-2)}, "
    "A_{D-2} = 2 pi^{(D-1)/2}/Gamma((D-1)/2), A the area of the outer horizon. Sec. 4.2.3 (verbatim): \"In the case of "
    "the rotating black hole in five-dimensional gauged minimal supergravity, we have constructed an analytical proof "
    "that R >= 1 in the case that the product abq is non-negative. Numerical investigations indicate that R >= 1 also "
    "if abq is negative.\" FORMAL TARGET = the open case: D = 5 CCLP black hole (hep-th/0506029) with g > 0 and abq < 0. "
    "Lean encoding (all variables real; G = 1): rp = r_+ (horizon radius), a, b = rotation parameters, q = charge "
    "parameter, g = gauge coupling (g = 1/l), m = mass parameter, r = radial coordinate. Hypotheses, each as an "
    "implication: (1) 0 < rp; (2) 0 < g (gauged case; g = 0 is the separately claimed ungauged case and is NOT part of "
    "this target); (3) a^2 g^2 < 1 and b^2 g^2 < 1 (Xi_a, Xi_b > 0, the standard CCLP parameter range); (4) a*b*q < 0 "
    "(the open sign case; abq >= 0 is CGKP's unpublished claimed proof and is NOT part of this target); (5) horizon "
    "condition CGKP eq. (3.38) verbatim: 2m = [(rp^2+a^2)(rp^2+b^2)(1+g^2 rp^2) + q^2 + 2abq]/rp^2, which makes "
    "Delta_r(rp) = 0; (6) outer horizon, encoded LITERALLY as in CCLP ('r_+, the largest positive root of Delta_r = 0'): "
    "every r > 0 with Delta_r(r) = 0 satisfies r <= rp, where Delta_r(r) = [(r^2+a^2)(r^2+b^2)(1+g^2 r^2) + q^2 + "
    "2abq]/r^2 - 2m is CCLP eq. (3) verbatim. Not encoded as 'T >= 0': CGKP (3.37) prints T with g^2(r+^2+a^2+b^2), "
    "a typo (CCLP eq. (8) has g^2(2 r+^2+a^2+b^2); only the latter satisfies the first law, lean/scratch/"
    "check_identities.out); the equivalence 'largest root <=> CCLP T-numerator >= 0' is split off as the reviewed "
    "lemmas cclp-rii-horizon-forward / cclp-rii-horizon-converse. Conclusion: R >= 1 with D = 5, written literally as "
    "1 <= (4V/(2 pi^2))^{1/4} (2 pi^2/A)^{1/3} (Real.rpow, exponents (1:R)/4 and (1:R)/3), A_3 = 2 pi^2/Gamma(2) = "
    "2 pi^2 written out, A = 2 pi^2 [(rp^2+a^2)(rp^2+b^2)+abq]/(Xi_a Xi_b rp) (= 4S, S of CGKP (3.37)/CCLP (9)), V = the "
    "three-term thermodynamic volume of statement.md (= AFH 2307.03011 Suppl. E; = -(16 pi/3) Theta with CGKP "
    "(3.39), (1.11); checked against the first law with the CCLP charges, lean/scratch/check_identities.out). "
    "Xi_a = 1 - a^2 g^2 and Xi_b = 1 - b^2 g^2 are written out inline; no algebraic pre-simplification, pi not "
    "cancelled. A > 0 and V > 0 are NOT hypotheses: both are implied by the hypotheses (A > 0 from the outer-horizon "
    "condition, V > 0 for every real q given g > 0, a^2 g^2 < 1, b^2 g^2 < 1; separately stated lemmas "
    "cclp-rii-area-pos and cclp-rii-volume-pos), so rpow is only applied to positive bases and Lean's x/0 = 0 "
    "convention plays no role (rp > 0, r > 0, Xi_a, Xi_b > 0). Absence of naked CTCs is NOT imposed: CCLP state it "
    "only qualitatively (B_phi, B_psi >= 0 outside the horizon, worked out only for the supersymmetric case) and "
    "CGKP/AFH do not impose it; omitting a hypothesis can only make the target stronger. Physical m > 0 and T > 0 "
    "are not separately imposed (T >= 0 follows from (6)); the extremal boundary T = 0 is included.")


def target(tid, original, statement, extra_lit=None):
    return {"id": tid, "problem": SLUG, "revision": 1, "original": original,
            "literature": LIT + (extra_lit or []), "statement": statement, "imports": IMPORTS, "assumptions": []}


INTER = "Intermediate lemma for cclp-ads5-reverse-isoperimetric-abq-negative (not a claim of the source). "
T = {}
T["parent"] = target(
    SLUG, PARENT_ORIGINAL,
    f"∀ rp a b q g m : ℝ, {DOMAIN}{HORIZON}1 ≤ {R_OF(AREA, VOL)}")
T["delta-factor"] = target(
    "cclp-rii-delta-factor",
    INTER + "Polynomial identity behind the outer-horizon reduction: with x = r^2, y = rp^2, P(z) = (z+a^2)(z+b^2)"
    "(1+g^2 z) + q^2 + 2abq (so Delta_r(r) = P(x)/x - 2m and the horizon condition is 2m = P(y)/y), "
    "y P(x) - x P(y) = (x - y) B(x) with B(x) = g^2 x y (x + y + a^2 + b^2) + x y - (ab+q)^2. "
    "Hence Delta_r(r) = (r^2 - rp^2) B(r^2)/(r^2 rp^2). Division-free, all variables real, no hypotheses.",
    f"∀ r rp a b q g : ℝ, rp ^ 2 * {PX} - r ^ 2 * {PY} = (r ^ 2 - rp ^ 2) * {BX}")
T["horizon-forward"] = target(
    "cclp-rii-horizon-forward",
    INTER + "If rp > 0 is the largest positive root of CCLP's Delta_r (eq. (3)) with m fixed by the horizon "
    "condition CGKP (3.38) (hypotheses written exactly as in the parent target), then the numerator of the CCLP "
    "surface gravity eq. (8), rp^4 [1 + g^2 (2 rp^2 + a^2 + b^2)] - (ab+q)^2, is >= 0. (Proof idea: B(x) of "
    "cclp-rii-delta-factor equals that numerator at x = rp^2 and tends to +infinity; if it were negative there "
    "would be a root x* > rp^2, i.e. a root r = sqrt(x*) > rp of Delta_r.) Variables real; no hypothesis on g, a, b, q.",
    f"∀ rp a b q g m : ℝ, 0 < rp → {HORIZON}0 ≤ {TNUM}")
T["horizon-converse"] = target(
    "cclp-rii-horizon-converse",
    INTER + "Companion of cclp-rii-horizon-forward (documents that the literal outer-horizon hypothesis of the "
    "parent is equivalent to the CCLP eq. (8) temperature numerator being >= 0; not needed for the parent proof): "
    "if rp > 0, 2m is given by CGKP (3.38) and rp^4 [1 + g^2 (2 rp^2 + a^2 + b^2)] - (ab+q)^2 >= 0, then every "
    "r > 0 with Delta_r(r) = 0 satisfies r <= rp. (B(r^2) - B(rp^2) = rp^2 (r^2 - rp^2)(1 + g^2 (r^2 + 2 rp^2 + a^2 + "
    "b^2)) > 0 for r > rp.)",
    f"∀ rp a b q g m : ℝ, 0 < rp → 2 * m = {TWOM} → 0 ≤ {TNUM} → ∀ r : ℝ, 0 < r → {DELTA_R} = 0 → r ≤ rp")
T["area-pos"] = target(
    "cclp-rii-area-pos",
    INTER + "The horizon area A (literal expression of the parent) is positive when rp > 0, a^2 g^2 < 1, "
    "b^2 g^2 < 1 and the CCLP eq. (8) temperature numerator is >= 0 (no sign condition on abq or g needed). "
    "Proof sketch: WLOG ab > 0 >= q; with p = ab, s = a^2+b^2, y = rp^2, h^2 = 1 + g^2 (2y + s), the numerator "
    "condition gives -q <= p + y h, so N >= y (y + s - p h), and p^2 h^2 < p^2 + 2py + ps <= (y + s)^2 because "
    "g^2 p < 1 and p <= s/2.",
    f"∀ rp a b q g : ℝ, 0 < rp → a ^ 2 * g ^ 2 < 1 → b ^ 2 * g ^ 2 < 1 → 0 ≤ {TNUM} → 0 < {AREA}")
T["volume-pos"] = target(
    "cclp-rii-volume-pos",
    INTER + "The thermodynamic volume V (literal three-term expression of the parent) is positive for every real q "
    "and a, b when rp > 0, g > 0, a^2 g^2 < 1, b^2 g^2 < 1 (no horizon or sign condition). Evidence: V = pi^2 W/"
    "(6 Xi_a^2 Xi_b^2 rp^2) and W = K0 + K1 q + K2 q^2 with K2 = a^2 Xi_b + b^2 Xi_a, K0 > 0, and the discriminant "
    "(at rp = 1, u = g^2 a^2, v = g^2 b^2) equals 4 g^{-3} (c2 g^4 + c1 g^2 + c0) with c2 = (2uv-u-v)(uv-2u-2v+3), "
    "c1 = 2(u+v-2)(u^2(1-v)^2 + v^2(1-u) + uv(1-v)), c0 = (2uv-u-v)(u^2(1-v)^2 + v^2(1-u) + uv(1-v)), all <= 0 on "
    "[0,1)^2 (lean/scratch/check_W_disc2.out); a = b = 0 gives W = 3 rp^6.",
    f"∀ rp a b q g : ℝ, 0 < rp → 0 < g → a ^ 2 * g ^ 2 < 1 → b ^ 2 * g ^ 2 < 1 → 0 < {VOL}")
T["core-poly"] = target(
    "cclp-rii-core-poly",
    INTER + "Polynomial core of the open case (this is where the mathematics is; not known to be proved): under the "
    "parent's domain hypotheses with the outer-horizon condition replaced by the CCLP eq. (8) temperature numerator "
    "being >= 0, F := W^3 - 27 rp^2 N^4 Xi_a^2 Xi_b^2 >= 0, where N = (rp^2+a^2)(rp^2+b^2) + abq = Xi_a Xi_b rp "
    "A/(2 pi^2) and W = 3 Xi_a^2 Xi_b^2 rp^2 (2V/pi^2) (W written out as V's numerator). Identity (2V/pi^2)^3 - "
    "(A/(2pi^2))^4 = F/(27 Xi_a^6 Xi_b^6 rp^6) checked symbolically (lean/scratch/check_identities.out (5c)); at "
    "rp = 1, g^2 = G, F equals compute/poly.py's F (check (5d)).",
    f"∀ rp a b q g : ℝ, {DOMAIN}0 ≤ {TNUM} → 0 ≤ {FF}")
T["clear-denominators"] = target(
    "cclp-rii-clear-denominators",
    INTER + "Clearing denominators: for rp > 0, a^2 g^2 < 1, b^2 g^2 < 1 and F >= 0 (F as in cclp-rii-core-poly), "
    "(A/(2 pi^2))^4 <= (2V/pi^2)^3 with A and V the literal expressions of the parent. Based on the identity "
    "(2V/pi^2)^3 - (A/(2 pi^2))^4 = F/(27 Xi_a^6 Xi_b^6 rp^6).",
    f"∀ rp a b q g : ℝ, 0 < rp → a ^ 2 * g ^ 2 < 1 → b ^ 2 * g ^ 2 < 1 → 0 ≤ {FF} → "
    f"({AREA} / (2 * Real.pi ^ 2)) ^ 4 ≤ (2 * {VOL} / Real.pi ^ 2) ^ 3")
T["rpow-reduction"] = target(
    "cclp-rii-rpow-reduction",
    INTER + "Power-free form of R >= 1 at D = 5: for real A > 0 and V > 0, (A/(2 pi^2))^4 <= (2V/pi^2)^3 implies "
    "1 <= (4V/(2 pi^2))^{1/4} (2 pi^2/A)^{1/3} (Real.rpow). Since R^12 = (4V/(2pi^2))^3 (2pi^2/A)^4 = (2V/pi^2)^3/"
    "(A/(2pi^2))^4 for A, V > 0, the two forms are equivalent there; only the needed direction is stated.",
    f"∀ A V : ℝ, 0 < A → 0 < V → (A / (2 * Real.pi ^ 2)) ^ 4 ≤ (2 * V / Real.pi ^ 2) ^ 3 → 1 ≤ {R_OF('A', 'V')}")
T["q0-sanity"] = target(
    "cclp-rii-q0-sanity",
    INTER + "Sanity slice q = 0 (Kerr-AdS5, R >= 1 proved in CGKP Sec. 4.2.1): F of cclp-rii-core-poly with q = 0 "
    "(all terms containing the factor q deleted) is >= 0 for rp > 0, g > 0, a^2 g^2 < 1, b^2 g^2 < 1, with no "
    "horizon condition. sympy: F(q=0) = (rp^2+a^2)^3 (rp^2+b^2)^3 (1+g^2 rp^2)^2 K (lean/scratch/check_identities.out "
    "(6)); K >= 0 on 30000 rational samples (lean/scratch/check_q0.out). Not on the parent's domain (abq < 0 excludes "
    "q = 0); it checks the encoding of W, N against a published proved case.",
    f"∀ rp a b g : ℝ, 0 < rp → 0 < g → a ^ 2 * g ^ 2 < 1 → b ^ 2 * g ^ 2 < 1 → 0 ≤ {F0}")


# ---------------------------------------------------------------- sympy cross-check of the Lean strings
def S(s, **kw):
    s = s.replace("Real.pi", "pi").replace("^", "**").replace("((1:ℝ) / 4)", "(sp.Rational(1,4))") \
         .replace("((1:ℝ) / 3)", "(sp.Rational(1,3))")
    return eval(s, {"sp": sp, "pi": sp.pi, **kw})


rp, a, b, q, g, r, m = sp.symbols('rp a b q g r m', real=True)
env = dict(rp=rp, a=a, b=b, q=q, g=g, r=r, m=m)
pi = sp.pi
Xa = 1 - a**2*g**2; Xb = 1 - b**2*g**2
N_ref = (rp**2 + a**2)*(rp**2 + b**2) + a*b*q
A_ref = 2*pi**2*N_ref/(Xa*Xb*rp)
V_ref = (pi**2*(rp**2 + a**2)*(rp**2 + b**2)*(3*rp**2 + (a**2 + b**2)*(1 - 2*g**2*rp**2) + a**2*b**2*g**2*(g**2*rp**2 - 2))
         / (6*Xa**2*Xb**2*rp**2)
         - pi**2*a*b*q*(-2*rp**2 + (a**2 + b**2)*(g**2*rp**2 - 1) + 2*a**2*b**2*g**2)/(3*Xa**2*Xb**2*rp**2)
         + pi**2*q**2*(a**2 + b**2 - 2*a**2*b**2*g**2)/(6*Xa**2*Xb**2*rp**2))
checks = {
    "AREA == A(statement.md)": sp.simplify(S(AREA, **env) - A_ref) == 0,
    "VOL == V(statement.md)": sp.simplify(S(VOL, **env) - V_ref) == 0,
    "(2V/pi^2)^3-(A/2pi^2)^4 == FF/(27 Xa^6 Xb^6 rp^6)":
        sp.simplify((2*V_ref/pi**2)**3 - (A_ref/(2*pi**2))**4 - S(FF, **env)/(27*Xa**6*Xb**6*rp**6)) == 0,
    "F0 == FF at q=0": sp.expand(S(F0, **env) - S(FF, **env).subs(q, 0)) == 0,
    "delta-factor identity": sp.expand(rp**2*S(PX, **env) - r**2*S(PY, **env) - (r**2 - rp**2)*S(BX, **env)) == 0,
    "Delta_r with 2m=TWOM == (r^2-rp^2) BX/(r^2 rp^2)":
        sp.simplify(S(DELTA_R, **env).subs(m, S(TWOM, **env)/2) - (r**2 - rp**2)*S(BX, **env)/(r**2*rp**2)) == 0,
    "TNUM == BX at r=rp": sp.expand(S(TNUM, **env) - S(BX, **env).subs(r, rp)) == 0,
}
Asym, Vsym = sp.symbols('A V', positive=True)
R12 = sp.simplify(S(R_OF('A', 'V'), A=Asym, V=Vsym)**12)
checks["R^12 == (2V/pi^2)^3/(A/2pi^2)^4"] = sp.simplify(R12 - (2*Vsym/pi**2)**3/(Asym/(2*pi**2))**4) == 0
for k, v in checks.items():
    print(f"{k}: {v}")
assert all(checks.values())

if "--write" in sys.argv:
    for name, t in T.items():
        with open(os.path.join(OUT, f"{name}.target.json"), "w", encoding="utf-8") as fh:
            json.dump(t, fh, ensure_ascii=False, indent=2)
            fh.write("\n")
        print("wrote", name, len(t["statement"]))
if "--lean" in sys.argv:
    with open(os.path.join(OUT, "scratch", "Elab.lean"), "w", encoding="utf-8") as fh:
        fh.write("import Mathlib.Analysis.SpecialFunctions.Pow.Real\n\n")
        for name, t in T.items():
            fh.write(f"theorem elab_{name.replace('-', '_')} : {t['statement']} := by sorry\n\n")
    print("wrote scratch/Elab.lean")
