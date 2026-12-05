import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_36094c850a71dcf7eb10312b960ed716cad3e6d3b72c53f64e363bc74a805d54.goal : Prop := (∀ M a a2 Q : ℝ, 0 < M → 0 ≤ a → a < a2 → a ^ 2 + Q ^ 2 ≤ M ^ 2 → a2 ^ 2 + Q ^ 2 ≤ M ^ 2 → sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a2 ^ 2 - Q ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a2 * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a2 ^ 2 + a2 ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0} < sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0})
