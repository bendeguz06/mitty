import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt

example (A B C c T : ℝ) : A * c ^ 2 - B * c + C = Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 2 (Lean.RArray.branch 1 (Lean.RArray.leaf A) (Lean.RArray.leaf B)) (Lean.RArray.branch 3 (Lean.RArray.leaf C) (Lean.RArray.branch 4 (Lean.RArray.leaf c) (Lean.RArray.leaf T)))) (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.sub (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.var 3) 2)) (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.var 1) (Lean.Grind.CommRing.Expr.var 3))) (Lean.Grind.CommRing.Expr.var 2)) := by
  exact rfl

example (r x : ℝ) : (4:ℝ) * x / r ^ 2 - 1 = Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf (Inv.inv (HPow.hPow r 2)))) (Lean.Grind.CommRing.Expr.sub (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.natCast 4) (Lean.Grind.CommRing.Expr.var 0)) (Lean.Grind.CommRing.Expr.var 1)) (Lean.Grind.CommRing.Expr.num 1)) := by
  exact rfl

example (r x : ℝ) : (4:ℝ) * x = Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf (Inv.inv (HPow.hPow r 2)))) (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.num 4) (Lean.Grind.CommRing.Expr.var 0)) := by
  exact rfl

example (x y : ℝ) : (x + y) ^ 2 = x^2 + 2*x*y + y^2 := by
  apply Lean.Grind.CommRing.Expr.eq_of_toPoly_eq (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf y)) (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.var 1)) 2) (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.var 0) 2) (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.natCast 2) (Lean.Grind.CommRing.Expr.var 0)) (Lean.Grind.CommRing.Expr.var 1))) (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.var 1) 2))
  rfl
