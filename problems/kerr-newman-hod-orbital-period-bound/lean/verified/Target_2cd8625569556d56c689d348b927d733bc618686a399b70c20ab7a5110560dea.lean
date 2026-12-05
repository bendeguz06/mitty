import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_2cd8625569556d56c689d348b927d733bc618686a399b70c20ab7a5110560dea.goal : Prop := (∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ≤ M → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 ≤ 0)
