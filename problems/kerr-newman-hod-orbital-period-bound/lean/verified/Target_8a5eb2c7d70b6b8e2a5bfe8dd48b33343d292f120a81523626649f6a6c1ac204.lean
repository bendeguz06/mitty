import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204.goal : Prop := (∀ M a Q r p T1 : ℝ, 0 ≤ T1 → r ^ 2 * (0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (0 - 2 * p * a) ^ 2 < 0 → 0 < r ^ 2 * (T1 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T1 - 2 * p * a) ^ 2 → ∃ T : ℝ, 0 < T ∧ T < T1 ∧ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 = 0)
