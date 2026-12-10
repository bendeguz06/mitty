import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false

theorem main : ∀ m a q : ℝ, 0 < m → 0 < (m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2 := by
  intro m a q hm
  apply «add_pos_of_pos_of_nonneg»
  apply «pow_pos»
  apply «add_pos_of_pos_of_nonneg» «hm»
  apply «Real».«sqrt_nonneg»
  apply «sq_nonneg»
#print axioms main
