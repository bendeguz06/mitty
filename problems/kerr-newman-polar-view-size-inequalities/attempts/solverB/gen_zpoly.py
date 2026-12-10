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
hE = "(le_of_le_of_eq (Iff.mpr sub_nonneg hdom) (Eq.symm (sub_sub (HPow.hPow m 2) (HPow.hPow a 2) (HPow.hPow q 2))))"
steps = [
 "intro m a q r hm hdom h2 h3 hp",
 "apply Iff.mp sub_nonneg",
 f"apply Iff.mp (mul_nonneg_iff_of_pos_left (mul_pos (mul_pos two_pos {HR}) (pow_pos {HRM} 2)))",
 "apply Eq.mpr (congrArg (LE.le 0) (LEMMA:kn-size-z-id m a q r))",
 "apply add_nonneg",
 "apply mul_nonneg",
 # 0 <= 2mr - q^2
 f"apply Eq.mpr (congrArg (LE.le 0) {ident('2 * m * r - q ^ 2', '(m ^ 2 - a ^ 2 - q ^ 2) + a ^ 2 + 2 * m * (r - 2 * m) + 3 * m ^ 2')})",
 "apply add_nonneg",
 "apply add_nonneg",
 "apply add_nonneg",
 f"exact {hE}",
 "exact sq_nonneg a",
 "exact mul_nonneg (mul_nonneg (Nat.cast_nonneg 2) (le_of_lt hm)) (Iff.mpr sub_nonneg h2)",
 "exact mul_nonneg (Nat.cast_nonneg 3) (sq_nonneg m)",
 # 0 <= r^2(3m-r)(51m^2+50mr-r^2) + a^2(r+m)(r+9m)^2
 "apply add_nonneg",
 "apply mul_nonneg (mul_nonneg (sq_nonneg r) (Iff.mpr sub_nonneg h3))",
 f"apply Eq.mpr (congrArg (LE.le 0) {ident('51 * m ^ 2 + 50 * m * r - r ^ 2', '51 * m ^ 2 + 47 * m * r + r * (3 * m - r)')})",
 "apply add_nonneg",
 "apply add_nonneg",
 "exact mul_nonneg (Nat.cast_nonneg 51) (sq_nonneg m)",
 f"exact mul_nonneg (mul_nonneg (Nat.cast_nonneg 47) (le_of_lt hm)) (le_of_lt {HR})",
 f"exact mul_nonneg (le_of_lt {HR}) (Iff.mpr sub_nonneg h3)",
 "apply mul_nonneg (mul_nonneg (sq_nonneg a) (le_of_lt " + HRM + "))",
 "apply sq_nonneg",
 "apply le_of_eq",
 "apply Eq.symm",
 "apply mul_eq_zero_of_right",
 "exact hp",
]
json.dump(steps, open("z-poly.steps.json", "w"), indent=1)
print(max(map(len, steps)))
