"""Generate the extension targets ext-*.target.json and scratch/ExtTargets.lean.
Run from problems/kerr-newman-hod-orbital-period-bound/lean:  ../../../.venv/bin/python scratch/ext_gen.py
Scratch output is NOT evidence."""
import json, re
PID = "kerr-newman-hod-orbital-period-bound"
ALG = ["Mathlib.Analysis.SpecialFunctions.Pow.Real", "Mathlib.Analysis.SpecialFunctions.Sqrt"]
ANA = ALG + ["Mathlib.Analysis.Calculus.LocalExtr.Basic", "Mathlib.Analysis.Calculus.Deriv.Pow",
             "Mathlib.Topology.Order.IntermediateValue", "Mathlib.Topology.Order.Compact"]

def w(x):  # parenthesise non-atomic arguments
    return x if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_']*|\d+", x) else f"({x})"

def EQ4(M="M", a="a", Q="Q", r="r", T="T", pi="Real.pi"):
    M, a, Q, r, T, pi = map(w, (M, a, Q, r, T, pi))
    g = f"(2 * {M} * {r} - {Q} ^ 2)"
    return (f"-(1 - {g} / {r} ^ 2) * {T} ^ 2 - 4 * {pi} * {a} * {g} / {r} ^ 2 * {T} + "
            f"4 * {pi} ^ 2 * ({r} ^ 2 + {a} ^ 2 + {a} ^ 2 * {g} / {r} ^ 2)")

def PP(M="M", a="a", Q="Q", r="r", T="T", p="p"):
    M, a, Q, r, T, p = map(w, (M, a, Q, r, T, p))
    return (f"{r} ^ 2 * ({T} ^ 2 - 4 * {p} ^ 2 * ({r} ^ 2 + {a} ^ 2)) - "
            f"(2 * {M} * {r} - {Q} ^ 2) * ({T} - 2 * {p} * {a}) ^ 2")

def PE(M="M", a="a", r="r", T="T", p="p"):
    M, a, r, T, p = map(w, (M, a, r, T, p))
    return (f"{r} ^ 2 * ({T} ^ 2 - 4 * {p} ^ 2 * ({r} ^ 2 + {a} ^ 2)) - "
            f"(2 * {M} * {r} - {M} ^ 2 + {a} ^ 2) * ({T} - 2 * {p} * {a}) ^ 2")

def DPR(M="M", a="a", Q="Q", r="r", T="T", p="p"):
    M, a, Q, r, T, p = map(w, (M, a, Q, r, T, p))
    return (f"2 * {r} * {T} ^ 2 - 16 * {p} ^ 2 * {r} ^ 3 - 8 * {p} ^ 2 * {a} ^ 2 * {r} - "
            f"2 * {M} * ({T} - 2 * {p} * {a}) ^ 2")

def RP(M="M", a="a", Q="Q"):
    return f"{M} + Real.sqrt ({M} ^ 2 - {a} ^ 2 - {Q} ^ 2)"

def SET(a="a", Q="Q"):
    return f"{{T : ℝ | ∃ r : ℝ, {RP('M', a, Q)} < r ∧ 0 < T ∧ {EQ4('M', a, Q, 'r', 'T')} = 0}}"

Y = "2 * p * (r + M)"
U = "(r - M)"
E = f"(M - a) ^ 2 * (2 * {U} ^ 2 + 2 * {U} * (M - a) + 2 * M * {U} + (M - a) ^ 2)"
D0 = (f"{U} ^ 4 + 4 * M * {U} ^ 3 + (4 * M ^ 2 + a * (4 * M - a)) * {U} ^ 2 + "
      f"2 * a * ((M - a) ^ 2 + 4 * M ^ 2) * {U} + 4 * a * M * ((M - a) ^ 2 + a * M)")
L = f"2 * {U} * ({U} + a) * (r + M - a) + 2 * a * (M - a) ^ 2"
G = "(2 * M * r - Q ^ 2)"

INTER = "Intermediate lemma for the extension of kerr-newman-hod-orbital-period-bound (problem = kerr-newman-hod-orbital-period-bound); not a claim from the source and cannot change the parent's status. See lean/EXT_PLAN.md. "
LIT_I = ["Extension of kerr-newman-hod-orbital-period-bound; see problems/kerr-newman-hod-orbital-period-bound/lean/EXT_PLAN.md and attempts/solverB.md."]
LIT_TOP = ["Mitty writeup problems/kerr-newman-hod-orbital-period-bound/writeup.tex (Theorems A and B) and attempts/solverB.md (prose proof, 3/3 verified, verification.md).",
           "Y. Peng, 'Lower bound on the orbital period of Kerr-Newman black holes', arXiv:2503.21218v1, eq. (4); EPJC 85 (2025) 1113.",
           "Y. Peng, arXiv:2504.09061 (withdrawn, merged into G. Liu, Y. Peng, H. Huang, F. Yang, arXiv:2505.23000): companion claim 'T_min/M decreasing in Q/M and a/M' (numerical)."]

T = {}  # key -> (id, statement, imports, original, literature, scratch_proof or None)
def add(key, tid, stmt, imports, orig, lit=None, proof=None, top=False):
    T[key] = dict(id=tid, statement=stmt, imports=imports,
                  original=(orig if top else INTER + orig), literature=lit or (LIT_TOP if top else LIT_I), proof=proof)

EQ4_TXT = ("Eq. (4) of arXiv:2503.21218v1 (verbatim, with divisions by r^2): -(1 - (2Mr - Q^2)/r^2) T^2 - 4 pi a (2Mr - Q^2)/r^2 T + 4 pi^2 [r^2 + a^2 + a^2 (2Mr - Q^2)/r^2] = 0. ")

# ---------------- Part A tops ----------------
A_ORIG = ("Writeup Theorem A (solverB Theorem A, verified 3/3 in prose): 'Let M>0 and let a,Q in R satisfy a^2+Q^2<=M^2. Let r>M (in particular, any r>r_+). "
          "Then every T>0 satisfying (4) obeys T >= 2 pi (r+M) > 4 pi M. Equality T = 2 pi (r+M) occurs if and only if a=M and Q=0, and then it occurs at every r. "
          "For a<0 the first inequality is strict.' " + EQ4_TXT)
add("sharp-period", "kn-hod-sharp-period",
    f"∀ M a Q : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M < r → ∀ T : ℝ, 0 < T → {EQ4()} = 0 → T ≥ 2 * Real.pi * (r + M)",
    ALG, A_ORIG + "FORMAL (extension A, non-strict part): for all real M, a, Q with M > 0 and a^2 + Q^2 <= M^2 (any sign of a: prograde a > 0, retrograde a < 0, a = 0), every r > M (weaker than r > r_+ = M + sqrt(M^2-a^2-Q^2), which implies r > M), and every T > 0 solving (4): T >= 2 pi (r + M). Implies the frozen parent (T >= 4 pi M) and extends it to a < 0.", top=True)
add("sharp-period-strict", "kn-hod-sharp-period-strict",
    f"∀ M a Q : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M < r → ∀ T : ℝ, 0 < T → {EQ4()} = 0 → 2 * Real.pi * (r + M) < T ∨ (a = M ∧ Q = 0)",
    ALG, A_ORIG + "FORMAL (extension A, strict part / 'only if' of the equality case): same hypotheses as kn-hod-sharp-period; conclusion: T > 2 pi (r + M) unless a = M and Q = 0 (extremal Kerr). In particular strict for a < 0 and for every non-extremal-Kerr configuration.", top=True)
add("sharp-period-attained", "kn-hod-sharp-period-attained",
    f"∀ M a Q r : ℝ, 0 < M → M < r → a = M → Q = 0 → {EQ4(T='2 * Real.pi * (r + M)')} = 0",
    ALG, A_ORIG + "FORMAL (extension A, 'if' of the equality case: sharpness): for extremal Kerr (a = M, Q = 0) and every r > M, T = 2 pi (r + M) solves (4). (T > 0 is automatic.)", top=True)

# ---------------- Part B tops ----------------
B_ORIG = ("Source companion claim (Peng, arXiv:2504.09061, merged into 2505.23000): the minimum T_min = min_r T(r) of the KN light-speed orbital period has T_min/M decreasing in Q/M and a/M "
          "('This equation is too complex and numerical methods are needed'). Writeup Theorem B (solverB Theorems B and C, verified 3/3 in prose): fix M>0, K = {(a,Q): a>=0, a^2+Q^2<=M^2}, r_+(a,Q) = M + sqrt(M^2-a^2-Q^2), "
          "m(a,Q) := inf{x>0 : P(x)=0 for some r>r_+}, T_min = 2 pi m(a,Q) (an infimum; not attained in general). (B1) (a,Q),(a,Q') in K, Q'^2>Q^2 => m(a,Q') < m(a,Q). (B2) (a,Q),(a',Q) in K, a<a' => m(a',Q) < m(a,Q). " + EQ4_TXT +
          "FORMAL encoding: S(a,Q) := {T : R | exists r, r_+(a,Q) < r and 0 < T and (4) holds} is the set of all positive periods of equatorial light-speed circular orbits outside the horizon (both roots in the ergoregion included; the infimum equals the infimum of the shorter-period branch (5), because the larger root exceeds the smaller one and the smaller root x1 = N/D is continuous through the ergosurface where (5) is 0/0). "
          "T_min(a,Q) := sInf S(a,Q). S is nonempty and bounded below by 0, so Real sInf is the true infimum (the junk value sInf of an empty/unbounded set never arises; nonemptiness is proved, not assumed). M is fixed, so strict decrease of T_min at fixed M is the same as strict decrease of T_min/M in |Q|/M (resp. a/M) by homogeneity; the rescaling is not formalised. ")
add("tmin-mono-charge", "kn-hod-tmin-mono-charge",
    f"∀ M a Q Q2 : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → a ^ 2 + Q2 ^ 2 ≤ M ^ 2 → Q ^ 2 < Q2 ^ 2 → sInf {SET('a', 'Q2')} < sInf {SET('a', 'Q')}",
    ANA, B_ORIG + "FORMAL (B1): for M > 0, a >= 0, (a,Q) and (a,Q2) both (sub)extremal, Q^2 < Q2^2: sInf S(a,Q2) < sInf S(a,Q), i.e. T_min strictly decreasing in |Q| at fixed a.", top=True)
add("tmin-mono-spin", "kn-hod-tmin-mono-spin",
    f"∀ M a a2 Q : ℝ, 0 < M → 0 ≤ a → a < a2 → a ^ 2 + Q ^ 2 ≤ M ^ 2 → a2 ^ 2 + Q ^ 2 ≤ M ^ 2 → sInf {SET('a2', 'Q')} < sInf {SET('a', 'Q')}",
    ANA, B_ORIG + "FORMAL (B2): for M > 0, 0 <= a < a2, (a,Q) and (a2,Q) both (sub)extremal: sInf S(a2,Q) < sInf S(a,Q), i.e. T_min strictly decreasing in a at fixed Q (prograde a >= 0, as in the source). The hypothesis a^2+Q^2 <= M^2 is implied by the others and kept for literal match with '(a,Q),(a',Q) in K'.", top=True)

# ---------------- shared algebra ----------------
add("eq4-scale", "kn-hod-ext-eq4-scale",
    f"∀ M a Q r T p : ℝ, r ≠ 0 → {EQ4(pi='p')} = -({PP()}) / r ^ 2",
    ALG, "Eq. (4) with pi replaced by a parameter p equals -Pp/r^2, where Pp(T) := r^2 (T^2 - 4p^2(r^2+a^2)) - (2Mr-Q^2)(T-2pa)^2 = 4p^2 P(T/(2p)) (solverB identity I0, T-scaled).",
    proof="intro M a Q r T p hr\n  field_simp\n  ring")
add("eq4-iff", "kn-hod-ext-eq4-iff",
    f"∀ M a Q r T p : ℝ, r ≠ 0 → ({EQ4(pi='p')} = 0 ↔ {PP()} = 0)",
    ALG, "For r != 0, eq. (4) (pi replaced by a parameter p) holds iff Pp(T) = 0 (solverB Step 1).")
add("charge-reduction", "kn-hod-ext-charge-reduction",
    f"∀ M a Q r T p : ℝ, a ^ 2 + Q ^ 2 ≤ M ^ 2 → {PP()} ≤ {PE()}",
    ALG, "Reduction to extremal charge: Pp = Pe - (M^2-a^2-Q^2)(T-2pa)^2 <= Pe, where Pe is Pp with Q^2 replaced by M^2 - a^2 (solverB I4).")
add("retro-shift", "kn-hod-ext-retro-shift",
    f"∀ M a Q r T p : ℝ, a ≤ 0 → 0 ≤ T → 0 ≤ p → 0 ≤ 2 * M * r - Q ^ 2 → {PP()} ≤ {PP(a='-a')}",
    ALG, "Retrograde shift: Pp(a) = Pp(-a) + 8 p a (2Mr-Q^2) T <= Pp(-a) for a <= 0, T >= 0 (solverB 'Retrograde case').")
add("pe-cert", "kn-hod-ext-pe-cert",
    f"∀ M a r T p : ℝ, ({Y}) ^ 2 * -({PE()}) = 4 * p ^ 2 * ({Y}) ^ 2 * ({E}) + 4 * p ^ 2 * ({Y} - T) ^ 2 * ({D0}) + 2 * p * ({Y}) * T * ({Y} - T) * ({L})",
    ALG, "Certificate for the Key Lemma (replaces solverB's convex/concave case split): with Y = 2p(r+M), u = r-M, Y^2 (-Pe(T)) = 4p^2 Y^2 (M-a)^2(2u^2+2u(M-a)+2Mu+(M-a)^2) + 4p^2 (Y-T)^2 D0 + 2pYT(Y-T) L, where D0 = Pe_x(X) - Pe_x(0) and L = Pe_x'(X) in solverB's x-variables (I2, I3, I-P0).",
    proof="intro M a r T p\n  ring")
add("pe-key", "kn-hod-ext-pe-key",
    f"∀ M a r T p : ℝ, 0 < M → 0 < p → 0 ≤ a → a ≤ M → M < r → 0 ≤ T → T < {Y} → {PE()} < 0",
    ALG, "solverB Key Lemma (T-scaled): for 0 <= a <= M, r > M, 0 <= T < 2p(r+M): Pe(T) < 0.")
add("key", "kn-hod-ext-key",
    f"∀ M a Q r T p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 ≤ T → T < {Y} → {PP()} < 0",
    ALG, "Key Lemma for all real a: for a^2+Q^2 <= M^2, r > M, 0 <= T < 2p(r+M): Pp(T) < 0 (solverB Steps 2-3 plus the retrograde shift).")
add("pe-endpoint", "kn-hod-ext-pe-endpoint",
    f"∀ M a r p : ℝ, {PE(T=Y)} = -(4 * p ^ 2 * ({E}))",
    ALG, "solverB I2 (T-scaled): Pe(2p(r+M)) = -4p^2 (M-a)^2 (2u^2 + 2u(M-a) + 2Mu + (M-a)^2), u = r - M.",
    proof="intro M a r p\n  ring")
add("endpoint-eq", "kn-hod-ext-endpoint-eq",
    f"∀ M a Q r p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → {PP(T=Y)} = 0 → a = M ∧ Q = 0",
    ALG, "Equality case of Theorem A (T-scaled): if T = 2p(r+M) is a root of Pp then a = M and Q = 0 (solverB Step 4).")

# ---------------- Part B intermediates ----------------
add("p0-neg", "kn-hod-ext-p0-neg",
    f"∀ M a Q r p : ℝ, 0 < M → 0 < p → Q ^ 2 ≤ M ^ 2 → M ≤ r → {PP(T='0')} < 0",
    ALG, "Pp(0) = -4p^2 (r^4 + a^2 r^2 + a^2 (2Mr-Q^2)) < 0 for r >= M, Q^2 <= M^2 (solverB H3, I-P0).")
add("ivt", "kn-hod-ext-ivt",
    f"∀ M a Q r p T1 : ℝ, 0 ≤ T1 → {PP(T='0')} < 0 → 0 < {PP(T='T1')} → ∃ T : ℝ, 0 < T ∧ T < T1 ∧ {PP()} = 0",
    ANA, "Intermediate value step: Pp(0) < 0 < Pp(T1) gives a root strictly between 0 and T1 (used in solverB Theorems B, C).")
add("witness", "kn-hod-ext-witness",
    f"∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → {RP()} < 3 * M ∧ 0 < {PP(r='3 * M', T='20 * p * M')}",
    ALG, "Nonemptiness witness: r = 3M lies outside the horizon and Pp(20pM) > 0 there, so (with ivt) S(a,Q) is nonempty.")
add("horizon-delta", "kn-hod-ext-horizon-delta",
    f"∀ M a Q r : ℝ, a ^ 2 + Q ^ 2 ≤ M ^ 2 → r = {RP()} → r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 = 0",
    ALG, "At r = r_+, Delta = r^2 - 2Mr + a^2 + Q^2 = 0.")
add("horizon-mono", "kn-hod-ext-horizon-mono",
    f"∀ M a Q a2 Q2 : ℝ, 0 ≤ M ^ 2 - a2 ^ 2 - Q2 ^ 2 → M ^ 2 - a2 ^ 2 - Q2 ^ 2 < M ^ 2 - a ^ 2 - Q ^ 2 → {RP('M', 'a2', 'Q2')} < {RP()}",
    ALG, "r_+ strictly decreases when M^2 - a^2 - Q^2 strictly decreases (so the minimiser radius r* >= r_+(a,Q) is admissible for (a2,Q2)).")
add("pp-continuous", "kn-hod-ext-pp-continuous",
    f"∀ M a Q p : ℝ, Continuous (fun z : ℝ × ℝ => {PP(r='z.1', T='z.2')})",
    ANA, "Pp is jointly continuous in (r, T).")
add("box-min", "kn-hod-ext-box-min",
    f"∀ M a Q p r1 R T1 : ℝ, (∃ r T : ℝ, r1 ≤ r ∧ r ≤ R ∧ 0 ≤ T ∧ T ≤ T1 ∧ 0 ≤ {PP()}) → ∃ r0 T0 : ℝ, r1 ≤ r0 ∧ r0 ≤ R ∧ 0 ≤ T0 ∧ T0 ≤ T1 ∧ 0 ≤ {PP(r='r0', T='T0')} ∧ ∀ r T : ℝ, r1 ≤ r → r ≤ R → 0 ≤ T → T ≤ T1 → 0 ≤ {PP()} → T0 ≤ T",
    ANA, "Compactness: on the box [r1,R] x [0,T1], the closed set {Pp >= 0}, if nonempty, has a point minimising T.")
add("minimiser", "kn-hod-ext-minimiser",
    f"∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∃ r0 T0 : ℝ, {RP()} ≤ r0 ∧ 0 < T0 ∧ 0 ≤ {PP(r='r0', T='T0')} ∧ ∀ r T : ℝ, {RP()} ≤ r → 0 < T → 0 ≤ {PP()} → T0 ≤ T",
    ANA, "Existence of the minimiser (solverB 'Attainment', in a form avoiding x1 = N/D and its continuity): there is (r*, T*) with r* >= r_+ (horizon allowed), T* > 0, Pp(r*,T*) >= 0, and T* <= T for every (r,T) with r >= r_+, T > 0, Pp(r,T) >= 0. Proof: box-min on [r_+, 9M] x [0, 20pM] (witness), key excludes r > 9M, p0-neg gives T* > 0.")
add("max-property", "kn-hod-ext-max-property",
    f"∀ M a Q p T0 : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → 0 < T0 → (∀ r T : ℝ, {RP()} ≤ r → 0 < T → 0 ≤ {PP()} → T0 ≤ T) → ∀ r : ℝ, {RP()} ≤ r → {PP(T='T0')} ≤ 0",
    ANA, "At the minimal period T*, r -> Pp(r, T*) is <= 0 on [r_+, oo) (else ivt gives a smaller root). Combined with Pp(r*,T*) >= 0, r* maximises Pp(., T*).")
add("pp-hasderiv", "kn-hod-ext-pp-hasderiv",
    f"∀ M a Q p T r0 : ℝ, HasDerivAt (fun r : ℝ => {PP()}) ({DPR(r='r0')}) r0",
    ANA, "dPp/dr = 2rT^2 - 16p^2 r^3 - 8p^2 a^2 r - 2M(T-2pa)^2 (solverB P_r, T-scaled).")
add("fermat", "kn-hod-ext-fermat",
    f"∀ M a Q p T r0 rl : ℝ, rl < r0 → (∀ r : ℝ, rl < r → {PP()} ≤ {PP(r='r0')}) → {DPR(r='r0')} = 0",
    ANA, "Fermat: an interior maximiser of r -> Pp(r,T) on (rl, oo) is stationary (replaces solverB's implicit differentiation f'(r*) = 0 => P_r = 0).")
add("light-ring", "kn-hod-ext-light-ring",
    f"∀ M a Q r T p : ℝ, r * ({DPR()}) - 2 * ({PP()}) = 2 * ((M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 - 4 * p ^ 2 * r ^ 4)",
    ALG, "solverB I8 (T-scaled): r P_r - 2P = 2(s y^2 - r^4), s = Mr - Q^2, so at a stationary root s (T-2pa)^2 = 4p^2 r^4 (light-ring relation).",
    proof="intro M a Q r T p\n  ring")
add("amgm", "kn-hod-ext-amgm",
    "∀ M Q r p Y : ℝ, 0 < M → 0 < p → M ≤ r → 0 < M * r - Q ^ 2 → 0 ≤ Y → (M * r - Q ^ 2) * Y ^ 2 = 4 * p ^ 2 * r ^ 4 → 4 * p * M * r ^ 2 ≤ (2 * M * r - Q ^ 2) * Y",
    ALG, "AM-GM step of solverB Theorem C: g = Mr + s, g/sqrt(s) >= 2 sqrt(Mr) >= 2M, stated without sqrt: s Y^2 = 4p^2 r^4 implies g Y >= 4pM r^2.")
add("spin-diff", "kn-hod-ext-spin-diff",
    f"∀ M a a2 Q r T p : ℝ, {PP(a='a2')} - ({PP()}) = 4 * p * (a2 - a) * ({G} * (T - 2 * p * a) - 2 * p * a * r ^ 2) - 4 * p ^ 2 * (r ^ 2 + {G}) * (a2 - a) ^ 2",
    ALG, "solverB I7 (T-scaled): the a-difference identity.", proof="intro M a a2 Q r T p\n  ring")
add("spin-gain-interior", "kn-hod-ext-spin-gain-interior",
    f"∀ M a a2 Q r T p : ℝ, 0 < M → 0 < p → 0 ≤ a → a < a2 → a2 ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → {Y} ≤ T → {PP()} = 0 → {DPR()} = 0 → 0 < {PP(a='a2')}",
    ALG, "solverB Theorem C case (i): at a stationary root (interior minimiser), increasing a to a2 makes Pp positive (bracket >= r^2(M+a) > 0).")
add("horizon-square", "kn-hod-ext-horizon-square",
    f"∀ M a Q r T p : ℝ, {PP()} = (T - 2 * p * a) ^ 2 * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) - (a * T - 2 * p * (r ^ 2 + a ^ 2)) ^ 2",
    ALG, "Identity Pp = (T-2pa)^2 Delta - (aT - 2p(r^2+a^2))^2; at the horizon (Delta = 0) Pp >= 0 forces aT = 2p(r^2+a^2) (solverB I9).",
    proof="intro M a Q r T p\n  ring")
add("spin-gain-horizon", "kn-hod-ext-spin-gain-horizon",
    f"∀ M a a2 Q r T p : ℝ, 0 < M → 0 < p → 0 ≤ a → a < a2 → a2 ^ 2 + Q ^ 2 ≤ M ^ 2 → M ≤ r → r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 = 0 → 0 ≤ {PP()} → 0 < {PP(a='a2')}",
    ALG, "solverB Theorem C case (ii): minimiser on the horizon (Delta = 0, forces a > 0, aT = 2p(r^2+a^2)); increasing a makes Pp positive since 2r^2 > 3a(M-a).")
add("charge-gain", "kn-hod-ext-charge-gain",
    f"∀ M a Q Q2 r T p : ℝ, 0 < p → 0 < r → Q ^ 2 < Q2 ^ 2 → 0 ≤ {PP()} → 0 < {PP(Q='Q2')}",
    ALG, "solverB Theorem B: Pp_{Q2} = Pp_Q + (Q2^2-Q^2)(T-2pa)^2, and T != 2pa because Pp_Q(2pa) = -4p^2 r^4 < 0.")
add("sinf-compare", "kn-hod-ext-sinf-compare",
    "∀ (S1 S2 : Set ℝ) (t0 t1 : ℝ), (∃ t : ℝ, t ∈ S1) → (∀ t : ℝ, t ∈ S1 → t0 ≤ t) → (∀ t : ℝ, t ∈ S2 → 0 ≤ t) → t1 ∈ S2 → t1 < t0 → sInf S2 < sInf S1",
    ANA, "Generic infimum comparison: sInf S2 <= t1 < t0 <= sInf S1.")

ORDER = list(T)
if __name__ == "__main__":
    for key, d in T.items():
        rec = {"id": d["id"], "problem": PID, "revision": 1, "original": d["original"], "literature": d["literature"],
               "statement": d["statement"], "imports": d["imports"], "assumptions": []}
        with open(f"ext-{key}.target.json", "w") as f:
            json.dump(rec, f, ensure_ascii=False, indent=2); f.write("\n")
    imps = sorted(set(ANA))
    out = ["-- scratch elaboration check for ext targets; NOT evidence. Generated by ext_gen.py", *[f"import {i}" for i in imps], ""]
    for key, d in T.items():
        nm = "t_" + key.replace("-", "_")
        pf = d["proof"] or "sorry"
        out.append(f"theorem {nm} : {d['statement']} := by\n  {pf}\n")
    names = ["intermediate_value_Icc", "IsCompact.exists_isMinOn", "IsLocalMax.hasDerivAt_eq_zero", "IsMaxOn.isLocalMax",
             "isMaxOn_iff", "Ioi_mem_nhds", "HasDerivAt.congr_deriv", "csInf_le", "le_csInf", "Real.sqrt_lt_sqrt",
             "Real.sq_sqrt", "isCompact_Icc", "IsCompact.inter_right", "isClosed_le", "Lean.Grind.CommRing.Expr.eq_of_toPoly_eq"]
    out += [f"#check @{n}" for n in names]
    open("scratch/ExtTargets.lean", "w").write("\n".join(out) + "\n")
    print(len(T), "targets")
