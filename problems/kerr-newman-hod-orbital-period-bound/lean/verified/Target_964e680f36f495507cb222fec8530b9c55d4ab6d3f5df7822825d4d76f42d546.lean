import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_964e680f36f495507cb222fec8530b9c55d4ab6d3f5df7822825d4d76f42d546.goal : Prop := (∀ M a Q p T r0 rl : ℝ, rl < r0 → (∀ r : ℝ, rl < r → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 ≤ r0 ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a ^ 2)) - (2 * M * r0 - Q ^ 2) * (T - 2 * p * a) ^ 2) → 2 * r0 * T ^ 2 - 16 * p ^ 2 * r0 ^ 3 - 8 * p ^ 2 * a ^ 2 * r0 - 2 * M * (T - 2 * p * a) ^ 2 = 0)
