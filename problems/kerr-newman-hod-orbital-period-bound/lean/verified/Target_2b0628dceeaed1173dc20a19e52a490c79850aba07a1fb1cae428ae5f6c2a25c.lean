import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c.goal : Prop := (∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∃ r0 T0 : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r0 ∧ 0 < T0 ∧ 0 ≤ r0 ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a ^ 2)) - (2 * M * r0 - Q ^ 2) * (T0 - 2 * p * a) ^ 2 ∧ ∀ r T : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r → 0 < T → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → T0 ≤ T)
