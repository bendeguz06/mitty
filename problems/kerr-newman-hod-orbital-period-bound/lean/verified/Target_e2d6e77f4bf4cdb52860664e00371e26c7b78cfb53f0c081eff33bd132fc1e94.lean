import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_e2d6e77f4bf4cdb52860664e00371e26c7b78cfb53f0c081eff33bd132fc1e94.goal : Prop := (∀ M a Q : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M < r → ∀ T : ℝ, 0 < T → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 → 2 * Real.pi * (r + M) < T ∨ (a = M ∧ Q = 0))
