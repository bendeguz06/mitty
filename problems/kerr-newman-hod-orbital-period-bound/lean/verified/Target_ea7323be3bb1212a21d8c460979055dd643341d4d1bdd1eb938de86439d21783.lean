import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_ea7323be3bb1212a21d8c460979055dd643341d4d1bdd1eb938de86439d21783.goal : Prop := (∀ M a Q p T r0 : ℝ, HasDerivAt (fun r : ℝ => r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2) (2 * r0 * T ^ 2 - 16 * p ^ 2 * r0 ^ 3 - 8 * p ^ 2 * a ^ 2 * r0 - 2 * M * (T - 2 * p * a) ^ 2) r0)
