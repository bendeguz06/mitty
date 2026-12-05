import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_b60e1cd040a8694a179a21fdae1d2b4195710f73e26354c55b287ccfe2638739.goal : Prop := (∀ M a Q a2 Q2 : ℝ, 0 ≤ M ^ 2 - a2 ^ 2 - Q2 ^ 2 → M ^ 2 - a2 ^ 2 - Q2 ^ 2 < M ^ 2 - a ^ 2 - Q ^ 2 → M + Real.sqrt (M ^ 2 - a2 ^ 2 - Q2 ^ 2) < M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2))
