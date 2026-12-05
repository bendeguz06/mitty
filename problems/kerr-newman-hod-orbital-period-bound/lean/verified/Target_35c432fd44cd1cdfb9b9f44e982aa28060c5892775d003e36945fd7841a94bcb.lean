import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_35c432fd44cd1cdfb9b9f44e982aa28060c5892775d003e36945fd7841a94bcb.goal : Prop := (∀ M a Q r p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → r ^ 2 * ((2 * p * (r + M)) ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * ((2 * p * (r + M)) - 2 * p * a) ^ 2 = 0 → a = M ∧ Q = 0)
