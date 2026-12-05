import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_d340bc75d064eff1051c3ba24fcdbf108cb133583b374c57c1a15d946accbb02.goal : Prop := (∀ M a Q p T0 : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → 0 < T0 → (∀ r T : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r → 0 < T → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → T0 ≤ T) → ∀ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r → r ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T0 - 2 * p * a) ^ 2 ≤ 0)
