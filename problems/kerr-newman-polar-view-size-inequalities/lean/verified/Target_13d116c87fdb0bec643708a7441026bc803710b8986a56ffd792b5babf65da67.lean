import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Order.IntermediateValue
set_option autoImplicit false
def Target_13d116c87fdb0bec643708a7441026bc803710b8986a56ffd792b5babf65da67.goal : Prop := (∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → ∃ r : ℝ, r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 ∧ ∀ s : ℝ, s ^ 3 - 3 * m * s ^ 2 + (a ^ 2 + 2 * q ^ 2) * s + a ^ 2 * m = 0 → s ≤ r)
