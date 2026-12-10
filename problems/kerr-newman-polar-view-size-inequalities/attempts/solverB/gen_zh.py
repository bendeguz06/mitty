import json
from tools import *
e_txt = "(HSub.hSub (HSub.hSub (HPow.hPow m 2) (HPow.hPow a 2)) (HPow.hPow q 2))"
d_txt = f"(Real.sqrt {e_txt})"
atoms = ["m", "a", "q", "d"]
def sub(s):  # parse with d atom, then real-render replacing var d
    return s
def realD(e):
    return real(e, {"d": d_txt})
def ident(Ls, Rs):
    L, R = parse(Ls), parse(Rs)
    assert padd(topoly(L), topoly(R), -1) == {}
    idx = {x: j for j, x in enumerate(atoms)}
    ctx = rarray(["m", "a", "q", d_txt])
    return (f"(Eq.trans (Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {ctx} {render(L, idx)} "
            f"{render(R, idx)} (Eq.refl true)) (Eq.refl {realD(R)}))")
E = "(m ^ 2 - a ^ 2 - q ^ 2)"
hE = f"(le_of_le_of_eq (Iff.mpr sub_nonneg hdom) (Eq.symm (sub_sub (HPow.hPow m 2) (HPow.hPow a 2) (HPow.hPow q 2))))"
ID1 = ident("9 * ((m + d) ^ 2 + a ^ 2)", f"18 * m * d + 9 * (d ^ 2 - {E}) + 9 * (2 * m ^ 2 - q ^ 2)")
ID2 = ident("(18 * m * d) ^ 2", "324 * m ^ 2 * d ^ 2")
Z = f"(mul_eq_zero_of_right 9 (sub_eq_zero_of_eq (Real.sq_sqrt {hE})))"
steps = [
 "intro m a q B hm hdom hW hsq",
 f"apply le_of_eq_of_le {ID1}",
 "apply Iff.mp le_sub_iff_add_le",
 f"apply le_of_eq_of_le (Eq.trans (congrArg (HAdd.hAdd (HMul.hMul (HMul.hMul 18 m) {d_txt})) {Z}) (add_zero (HMul.hMul (HMul.hMul 18 m) {d_txt})))",
 "apply le_trans (le_abs_self (HMul.hMul (HMul.hMul 18 m) " + d_txt + "))",
 "apply abs_le_of_sq_le_sq",
 f"apply le_of_eq_of_le (Eq.trans {ID2} (congrArg (HMul.hMul (HMul.hMul (Nat.cast 324) (HPow.hPow m 2))) (Real.sq_sqrt {hE})))",
 "exact hsq",
 "exact hW",
]
json.dump(steps, open("z-horizon.steps.json", "w"), indent=1)
print([len(s) for s in steps])
