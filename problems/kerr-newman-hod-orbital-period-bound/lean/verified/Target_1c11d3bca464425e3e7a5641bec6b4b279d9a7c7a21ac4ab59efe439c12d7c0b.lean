import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_1c11d3bca464425e3e7a5641bec6b4b279d9a7c7a21ac4ab59efe439c12d7c0b.goal : Prop := (∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M + 4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 ≤ 0)
