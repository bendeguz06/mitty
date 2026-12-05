import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_e107637f3fef67a6ba8c9def0fdc5eceafed37e7e32bfc2e90a2bf17050519f4.goal : Prop := (∀ M a Q p r1 R T1 : ℝ, (∃ r T : ℝ, r1 ≤ r ∧ r ≤ R ∧ 0 ≤ T ∧ T ≤ T1 ∧ 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2) → ∃ r0 T0 : ℝ, r1 ≤ r0 ∧ r0 ≤ R ∧ 0 ≤ T0 ∧ T0 ≤ T1 ∧ 0 ≤ r0 ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a ^ 2)) - (2 * M * r0 - Q ^ 2) * (T0 - 2 * p * a) ^ 2 ∧ ∀ r T : ℝ, r1 ≤ r → r ≤ R → 0 ≤ T → T ≤ T1 → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → T0 ≤ T)
