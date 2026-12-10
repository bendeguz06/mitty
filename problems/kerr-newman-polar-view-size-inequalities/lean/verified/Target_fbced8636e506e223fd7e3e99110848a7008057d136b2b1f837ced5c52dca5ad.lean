import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false
def Target_fbced8636e506e223fd7e3e99110848a7008057d136b2b1f837ced5c52dca5ad.goal : Prop := (∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 2 * Real.sqrt (r ^ 2 + a ^ 2) / (3 * Real.sqrt ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)) ≥ 1)
