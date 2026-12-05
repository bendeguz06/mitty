import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false
def Target_f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1.goal : Prop := (∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → r0 ^ 2 - 3 * m * r0 + 2 * q ^ 2 - 2 * |a| * Real.sqrt (m * r0 - q ^ 2) = 0 → (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) ≤ Real.pi / (4 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))))
