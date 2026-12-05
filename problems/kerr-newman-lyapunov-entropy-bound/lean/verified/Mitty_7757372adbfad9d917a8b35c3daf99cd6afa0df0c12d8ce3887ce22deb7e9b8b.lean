import Target_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b
set_option autoImplicit false
theorem Mitty_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b.result : Target_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b.goal := by
  intro m a q hm h
  apply «le_of_sq_le_sq»
  apply «Eq».«trans_le»
  apply «Eq».«trans»
  apply «mul_pow»
  apply «congrArg»
  apply «Real».«sq_sqrt»
  exact ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) )
  apply «Iff».«mp» «sub_nonneg»
  apply «Eq».«trans_ge»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) 2 ) ) «rfl» )
  apply «add_nonneg»
  apply «sq_nonneg»
  apply «sq_nonneg»
  exact «Iff».«mpr» «sub_nonneg» ( «le_trans» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h» ) ( «le_mul_of_one_le_left» ( «sq_nonneg» «m» ) «one_le_two» ) )
