"""Solver E generator: existence companion + helpers. Reuses solverA helpers (read-only import)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import importlib.util
sys.path.insert(0, os.path.join(HERE, "..", "solverA"))  # for solverA's reflect.py
_spec = importlib.util.spec_from_file_location("genA", os.path.join(HERE, "..", "solverA", "gen.py"))
A = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(A)
FP, L, pre, refl_steps, ident = A.FP, A.L, A.pre, A.refl_steps, A.ident
LEAN = A.LEAN
ROOT = A.ROOT

def P(x):
    return f"{x} ^ 3 - 3 * m * {x} ^ 2 + (a ^ 2 + 2 * q ^ 2) * {x} + a ^ 2 * m"

S = {}
# E1: p(3m) = m(4a^2 + 2(3 q^2)) >= 0
S["cubic-at-3m"] = [
    "intro m a q hm",
    "apply le_of_le_of_eq (mul_nonneg hm (add_nonneg (mul_nonneg zero_le_four (sq_nonneg a)) "
    "(mul_nonneg zero_le_two (mul_nonneg zero_le_three (sq_nonneg q)))))",
] + refl_steps("m * (4 * a ^ 2 + 2 * (3 * q ^ 2))", P("(3 * m)"), ["m", "a", "q"])

# E2: p(s) - p(r) = (s - r) * g, g = s(s-2m) + r(r-2m) + (s-2m)(r-m) + m(r-2m) + a^2 + 2 q^2
HS2 = "(lt_of_le_of_lt h2 hrs)"
HS = f"(lt_trans (mul_pos two_pos hm) {HS2})"
HU = f"(Iff.mpr sub_pos {HS2})"
HR = "(le_trans (le_of_lt (mul_pos two_pos hm)) h2)"
HV = "(Iff.mpr sub_nonneg h2)"
HRM = "(Iff.mpr sub_nonneg (le_trans (le_of_lt (lt_two_mul_self hm)) h2))"
G = (f"(add_pos_of_pos_of_nonneg (mul_pos {HS} {HU}) (add_nonneg (add_nonneg (add_nonneg (add_nonneg "
     f"(mul_nonneg {HR} {HV}) (mul_nonneg (le_of_lt {HU}) {HRM})) (mul_nonneg (le_of_lt hm) {HV})) (sq_nonneg a)) "
     f"(mul_nonneg zero_le_two (sq_nonneg q))))")
S["cubic-mono"] = [
    "intro m a q r s hm h2 hrs",
    "apply Iff.mp sub_pos",
    f"apply lt_of_lt_of_eq (mul_pos (Iff.mpr sub_pos hrs) {G})",
] + ident("(s - r) * (s * (s - 2 * m) + ((((r * (r - 2 * m) + (s - 2 * m) * (r - m)) + m * (r - 2 * m)) + a ^ 2) + 2 * q ^ 2))",
          "(" + P("s") + ") - (" + P("r") + ")", ["m", "a", "q", "r", "s"])

# E3: IVT
C3m = "(Mul.mul 3 m)"
CA = "(Add.add (Monoid.npow 2 a) (Mul.mul 2 (Monoid.npow 2 q)))"
CC = "(Mul.mul (Monoid.npow 2 a) m)"
CONT = (f"(Continuous.comp (continuous_add_right {CC}) (Continuous.add (Continuous.sub (continuous_pow 3) "
        f"(Continuous.comp (continuous_mul_left {C3m}) (continuous_pow 2))) (continuous_mul_left {CA})))")
HAB = "(mul_le_mul_of_nonneg_right (Iff.mpr Nat.ofNat_le (Nat.le_succ 2)) (le_of_lt hm))"
S["root-ivt"] = [
    "intro m a q hm hdom",
    f"apply Exists.elim (intermediate_value_Icc {HAB} (Continuous.continuousOn {CONT}) "
    f"(And.intro ({L('cubic-at-2m')} m a q hm hdom) ({L('cubic-at-3m')} m a q (le_of_lt hm))))",
    "intro r hr",
    "exact Exists.intro r (And.intro (And.left (And.left hr)) (And.intro (And.right (And.left hr)) (And.right hr)))",
]

# E: existence
S["existence"] = [
    "intro m a q hm hdom",
    f"apply Exists.elim ({L('root-ivt')} m a q hm hdom)",
    "intro r hr",
    "apply Exists.intro r",
    "apply And.intro",
    "exact And.right (And.right hr)",
    "intro s hs",
    "apply le_of_not_gt",
    "intro hgt",
    f"exact ne_of_lt ({L('cubic-mono')} m a q r s hm (And.left hr) hgt) (Eq.trans (And.right (And.right hr)) (Eq.symm hs))",
]

DEPS = {"cubic-at-3m": [], "cubic-mono": [], "root-ivt": ["cubic-at-2m", "cubic-at-3m"],
        "existence": ["root-ivt", "cubic-mono"]}

if __name__ == "__main__":
    for k, v in S.items():
        for st in v:
            assert len(st) <= 2048 and st.isascii(), (k, len(st))
        json.dump(v, open(os.path.join(HERE, "steps", k + ".json"), "w"), indent=1)
        print(k, len(v), max(len(s) for s in v))
