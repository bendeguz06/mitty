import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_75faafb149d0fa5ca1967caa05859aedf37735852f65cd4220b7d7d32356967d.goal : Prop := (∀ M a Q : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r → ∀ T : ℝ, 0 < T → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 → T ≥ 4 * Real.pi * M)
