import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_ebfc7479cb8125ccda182754339bcf5f9fb262ede4d9cb8ed53d7d113c7b6462.goal : Prop := (∀ M a Q r : ℝ, 0 < M → M < r → a = M → Q = 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (2 * Real.pi * (r + M)) ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * (2 * Real.pi * (r + M)) + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0)
