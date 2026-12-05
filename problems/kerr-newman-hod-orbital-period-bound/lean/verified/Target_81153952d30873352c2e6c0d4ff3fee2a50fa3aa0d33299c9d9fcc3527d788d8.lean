import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_81153952d30873352c2e6c0d4ff3fee2a50fa3aa0d33299c9d9fcc3527d788d8.goal : Prop := (∀ M a Q Q2 : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → a ^ 2 + Q2 ^ 2 ≤ M ^ 2 → Q ^ 2 < Q2 ^ 2 → sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q2 ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q2 ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q2 ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q2 ^ 2) / r ^ 2) = 0} < sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0})
