import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false
def Target_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1.goal : Prop := (∀ (S1 S2 : Set ℝ) (t0 t1 : ℝ), (∃ t : ℝ, t ∈ S1) → (∀ t : ℝ, t ∈ S1 → t0 ≤ t) → (∀ t : ℝ, t ∈ S2 → 0 ≤ t) → t1 ∈ S2 → t1 < t0 → sInf S2 < sInf S1)
