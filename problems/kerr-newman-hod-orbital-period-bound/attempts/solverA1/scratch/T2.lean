import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt

example (r x : ℝ) : x / r ^ 2 = Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf (Inv.inv (HPow.hPow r 2)))) (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.var 1)) := by
  exact rfl

example (r x : ℝ) : x - (1:ℝ) = Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf (Inv.inv (HPow.hPow r 2)))) (Lean.Grind.CommRing.Expr.sub (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.num 1)) := by
  exact rfl
example (r x : ℝ) : x - (4:ℝ) = Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf (Inv.inv (HPow.hPow r 2)))) (Lean.Grind.CommRing.Expr.sub (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.natCast 4)) := by
  exact rfl
