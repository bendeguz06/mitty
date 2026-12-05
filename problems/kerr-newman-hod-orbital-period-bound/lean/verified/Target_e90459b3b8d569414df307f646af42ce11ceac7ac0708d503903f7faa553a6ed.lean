import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_e90459b3b8d569414df307f646af42ce11ceac7ac0708d503903f7faa553a6ed.goal : Prop := (∀ M a Q r : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < (M - a) ^ 4 + 4 * M * (M - a) ^ 2 * (r - M) + (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2 + 4 * M * (r - M) ^ 3 + (r - M) ^ 4 + (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2))
