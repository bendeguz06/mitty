import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false

theorem main : ∀ U V : ℝ, 0 < U → 9 * U ≤ 4 * V → 2 * Real.sqrt V / (3 * Real.sqrt U) ≥ 1 := by
  intro U V hU h
  apply «Iff».«mpr» ( «one_le_div» ( «mul_pos» «zero_lt_three» ( «Iff».«mpr» «Real».«sqrt_pos» «hU» ) ) )
  exact «le_of_eq_of_le» ( «Eq».«symm» ( «Eq».«trans» ( «Real».«sqrt_mul» ( «Nat».«ofNat_nonneg» 9 ) «U» ) ( «congrFun» ( «congrArg» «HMul».«hMul» ( «Eq».«trans» ( «congrArg» «Real».«sqrt» ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «U» ) ( «Lean».«Grind».«CommRing».«Expr».«num» 9 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) 2 ) ( «Eq».«refl» «true» ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «zero_lt_three» ) ) ) ) ( «Real».«sqrt» «U» ) ) ) ) ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» «h» ) ( «Eq».«trans» ( «Real».«sqrt_mul» ( «Nat».«ofNat_nonneg» 4 ) «V» ) ( «congrFun» ( «congrArg» «HMul».«hMul» ( «Eq».«trans» ( «congrArg» «Real».«sqrt» ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «U» ) ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) 2 ) ( «Eq».«refl» «true» ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «zero_lt_two» ) ) ) ) ( «Real».«sqrt» «V» ) ) ) )
#print axioms main
