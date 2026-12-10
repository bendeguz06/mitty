import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false
def Target_55636b0d8abd4afef1ba457072b00ccf0d0cf09e577bf606229682325b6e9e27.goal : Prop := (∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → Real.sqrt ((6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m) / (r - m)) / (Real.sqrt 3 * Real.sqrt (r ^ 2 + a ^ 2)) ≥ 1)
