import Target_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf
import Mitty_f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1
import Mitty_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b
set_option autoImplicit false
theorem Mitty_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf.result : Target_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf.goal := by
  intro m a q hm h
  apply «Iff».«mp» «sub_nonpos»
  apply «Eq».«trans_le»
  apply «Mitty_f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1».«result»
  apply «Eq».«trans_le»
  apply «congrArg»
  apply «sub_eq_zero_of_eq»
  apply «Real».«sq_sqrt»
  exact ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) )
  apply «Eq».«trans_le»
  apply «add_zero»
  apply «le_of_le_of_eq'»
  apply «Iff».«mpr» «sub_nonpos»
  exact «Mitty_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b».«result» «m» «a» «q» «hm» «h»
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) «rfl»
