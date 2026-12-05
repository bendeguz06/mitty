import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122.goal : Prop := (∀ M a Q r T p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 ≤ T → T < 2 * p * (r + M) → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 < 0)
