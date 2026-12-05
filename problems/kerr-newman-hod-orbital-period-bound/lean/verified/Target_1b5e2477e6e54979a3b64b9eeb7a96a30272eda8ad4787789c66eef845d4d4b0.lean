import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_1b5e2477e6e54979a3b64b9eeb7a96a30272eda8ad4787789c66eef845d4d4b0.goal : Prop := (∀ M a r T p : ℝ, 0 < M → 0 < p → 0 ≤ a → a ≤ M → M < r → 0 ≤ T → T < 2 * p * (r + M) → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - M ^ 2 + a ^ 2) * (T - 2 * p * a) ^ 2 < 0)
