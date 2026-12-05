import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f.goal : Prop := (∀ M a Q r p : ℝ, 0 < M → 0 < p → Q ^ 2 ≤ M ^ 2 → M ≤ r → r ^ 2 * (0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (0 - 2 * p * a) ^ 2 < 0)
