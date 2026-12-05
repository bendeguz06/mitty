import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_50df8a5d46b6d99a27c45e12dd720498afe403f5574c872bb9a7f2efeb5dce34.goal : Prop := (∀ M a Q r : ℝ, r ≠ 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M + 4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 = -(4 * Real.pi * (2 * M * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (2 * M * r - 2 * M * a - Q ^ 2)) / r ^ 2))
