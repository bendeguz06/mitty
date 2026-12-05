import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f.goal : Prop := (∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < 3 * M ∧ 0 < (3 * M) ^ 2 * ((20 * p * M) ^ 2 - 4 * p ^ 2 * ((3 * M) ^ 2 + a ^ 2)) - (2 * M * (3 * M) - Q ^ 2) * ((20 * p * M) - 2 * p * a) ^ 2)
