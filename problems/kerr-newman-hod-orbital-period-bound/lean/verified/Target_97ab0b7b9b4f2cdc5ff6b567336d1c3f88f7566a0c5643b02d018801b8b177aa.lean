import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_97ab0b7b9b4f2cdc5ff6b567336d1c3f88f7566a0c5643b02d018801b8b177aa.goal : Prop := (∀ M a Q r : ℝ, r ≠ 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 = -(4 * Real.pi * ((M - a) * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (r ^ 2 - M * a + a ^ 2)) / r ^ 2))
