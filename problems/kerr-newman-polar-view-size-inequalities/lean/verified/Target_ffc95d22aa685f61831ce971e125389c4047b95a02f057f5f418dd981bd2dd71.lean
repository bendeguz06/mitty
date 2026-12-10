import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false
def Target_ffc95d22aa685f61831ce971e125389c4047b95a02f057f5f418dd981bd2dd71.goal : Prop := (∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → (∀ s : ℝ, s ^ 3 - 3 * m * s ^ 2 + (a ^ 2 + 2 * q ^ 2) * s + a ^ 2 * m = 0 → s ≤ r) → 2 * m ≤ r)
