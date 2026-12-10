import json
from tools import *
def ident(Ls, Rs, atoms=("m", "a", "q", "r")):
    L, R = parse(Ls), parse(Rs)
    assert padd(topoly(L), topoly(R), -1) == {}, (Ls, Rs)
    idx = {x: j for j, x in enumerate(atoms)}
    ctx = rarray(list(atoms))
    return (f"(Eq.trans (Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {ctx} {render(L, idx)} "
            f"{render(R, idx)} (Eq.refl true)) (Eq.refl {real(R)}))")
HR = "(lt_of_lt_of_le (mul_pos two_pos hm) h2)"
HRM = f"(add_pos {HR} hm)"
steps = [
 "intro m a q r hm hdom h2 h3 hp",
 f"apply Iff.mp (mul_nonneg_iff_of_pos_left {HRM})",
 "apply Eq.mpr (congrArg (LE.le 0) (LEMMA:kn-size-w-id m a q r))",
 "apply add_nonneg",
 "apply add_nonneg",
 "apply mul_nonneg (le_of_lt (mul_pos two_pos hm))",
 f"apply Eq.mpr (congrArg (LE.le 0) {ident('8 * r ^ 2 - 9 * m * r - 9 * m ^ 2', '8 * (r - 2 * m) ^ 2 + 23 * m * (r - 2 * m) + 5 * m ^ 2')})",
 "apply add_nonneg",
 "apply add_nonneg",
 "exact mul_nonneg (Nat.cast_nonneg 8) (sq_nonneg (HSub.hSub r (HMul.hMul (Nat.cast 2) m)))",
 "exact mul_nonneg (mul_nonneg (Nat.cast_nonneg 23) (le_of_lt hm)) (Iff.mpr sub_nonneg h2)",
 "exact mul_nonneg (Nat.cast_nonneg 5) (sq_nonneg m)",
 f"exact mul_nonneg (sq_nonneg q) (le_of_lt (add_pos {HR} (mul_pos Nat.ofNat_pos hm)))",
 "apply le_of_eq",
 "apply Eq.symm",
 "exact mul_eq_zero_of_right 4 hp",
]
json.dump(steps, open("w-pos.steps.json", "w"), indent=1)
