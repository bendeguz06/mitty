import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false
def Target_b423d8381416f0a39e1d152df6c08baea6f1a440494707e71d2fe4d0ee13325c.goal : Prop := (∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 3 * Real.sqrt 3 * m / Real.sqrt ((6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m) / (r - m)) ≥ 1)
