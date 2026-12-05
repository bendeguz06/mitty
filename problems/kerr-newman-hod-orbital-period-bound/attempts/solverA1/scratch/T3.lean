import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt

example (x y : ℝ) : (x + y) ^ 2 = x^2 + 2*x*y + y^2 := by
  apply Exists.elim (Exists.intro (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.var 1)) 2) (Eq.refl (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.var 1)) 2)))
  intro x1 h1
  apply Eq.trans (Eq.symm (congrArg (Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf y))) h1))
  apply Eq.trans (congrArg (Lean.Grind.CommRing.Expr.denote (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf y))) (Eq.symm h1))
  apply Lean.Grind.CommRing.Expr.eq_of_toPoly_eq (Lean.RArray.branch 1 (Lean.RArray.leaf x) (Lean.RArray.leaf y)) (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.var 0) (Lean.Grind.CommRing.Expr.var 1)) 2) (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.add (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.var 0) 2) (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.mul (Lean.Grind.CommRing.Expr.natCast 2) (Lean.Grind.CommRing.Expr.var 0)) (Lean.Grind.CommRing.Expr.var 1))) (Lean.Grind.CommRing.Expr.pow (Lean.Grind.CommRing.Expr.var 1) 2))
  rfl
