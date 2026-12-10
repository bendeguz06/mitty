import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false

theorem main : ∀ x y : ℝ, x ≤ y → x ^ 3 ≤ y ^ 3 := by
  intro x y
  apply «Iff».«mpr» ( «Odd».«pow_le_pow» ( «Iff».«mpr» «Nat».«odd_iff» ( «Eq».«refl» 1 ) ) )
  exact «y»
#print axioms main
