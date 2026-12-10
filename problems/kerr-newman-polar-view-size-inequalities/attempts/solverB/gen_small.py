import json
from tools import *
L = "Lean.RArray.leaf U"
def R(n, k):  # term: n = k^2 (reflection)
    return f"(Lean.Grind.CommRing.Expr.eq_of_toPoly_eq ({L}) (Lean.Grind.CommRing.Expr.num {n}) (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.num {k}) 2) (Eq.refl true))"
S9 = f"(Eq.trans (congrArg Real.sqrt {R(9,3)}) (Real.sqrt_sq (le_of_lt zero_lt_three)))"
S4 = f"(Eq.trans (congrArg Real.sqrt {R(4,2)}) (Real.sqrt_sq (le_of_lt zero_lt_two)))"
H3 = f"(Eq.symm (Eq.trans (Real.sqrt_mul (Nat.ofNat_nonneg 9) U) (congrFun (congrArg HMul.hMul {S9}) (Real.sqrt U))))"
H2 = f"(Eq.trans (Real.sqrt_mul (Nat.ofNat_nonneg 4) V) (congrFun (congrArg HMul.hMul {S4}) (Real.sqrt V)))"
zr = ["intro U V hU h",
      "apply Iff.mpr (one_le_div (mul_pos zero_lt_three (Iff.mpr Real.sqrt_pos hU)))",
      f"exact le_of_eq_of_le {H3} (le_of_le_of_eq (Real.sqrt_le_sqrt h) {H2})"]
json.dump(zr, open("z-ratio.steps.json","w"), indent=1)
hp = ["intro m a q hm", "apply add_pos_of_pos_of_nonneg", "apply pow_pos", "apply add_pos_of_pos_of_nonneg hm",
      "apply Real.sqrt_nonneg", "apply sq_nonneg"]
json.dump(hp, open("horizon-pos.steps.json","w"), indent=1)
