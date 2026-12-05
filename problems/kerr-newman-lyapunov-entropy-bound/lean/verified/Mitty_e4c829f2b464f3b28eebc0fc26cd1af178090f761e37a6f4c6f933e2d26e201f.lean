import Target_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f
set_option autoImplicit false
theorem Mitty_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f.result : Target_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f.goal := by
  intro L S hS h
  apply «le_of_le_of_eq'»
  apply «div_le_div_of_nonneg_right»
  exact «le_of_le_of_eq» ( «mul_le_mul_of_nonneg_left» «h» ( «le_of_lt» «Real».«pi_pos» ) ) ( «mul_comm» «Real».«pi» 4 )
  exact «le_of_lt» ( «mul_pos» «Nat».«ofNat_pos» ( «mul_pos» «Real».«pi_pos» «hS» ) )
  apply «Iff».«mpr» ( «eq_div_iff» ( «ne_of_gt» ( «mul_pos» «Nat».«ofNat_pos» ( «mul_pos» «Real».«pi_pos» «hS» ) ) ) )
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «L» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «S» ) ( «Lean».«RArray».«leaf» «Real».«pi» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 27 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 27 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) «rfl»
