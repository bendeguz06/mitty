import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_fb16498354a494ce638979712d9a49ba52236a2829298d8fa71ca251c3139eea.goal : Prop := (∀ M a Q r : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * (4 * Real.pi * M) + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2))
