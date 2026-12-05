import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985.goal : Prop := (∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r → M < r ∧ 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 ∧ a ≤ M)
