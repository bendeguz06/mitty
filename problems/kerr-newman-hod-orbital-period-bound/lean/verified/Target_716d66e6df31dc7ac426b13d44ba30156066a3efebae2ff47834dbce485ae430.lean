import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false
def Target_716d66e6df31dc7ac426b13d44ba30156066a3efebae2ff47834dbce485ae430.goal : Prop := (∀ M a Q r : ℝ, r ≠ 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * (4 * Real.pi * M) + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 4 * Real.pi ^ 2 * ((M - a) ^ 4 + 4 * M * (M - a) ^ 2 * (r - M) + (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2 + 4 * M * (r - M) ^ 3 + (r - M) ^ 4 + (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2)) / r ^ 2)
