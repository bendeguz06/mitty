import Target_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c
import Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f
import Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f
import Mitty_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122
import Mitty_e107637f3fef67a6ba8c9def0fdc5eceafed37e7e32bfc2e90a2bf17050519f4
set_option autoImplicit false
theorem Mitty_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c.result : Target_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c.goal := by
  intro M a Q p hM hp hK
  apply «Exists».«elim» ( «Mitty_e107637f3fef67a6ba8c9def0fdc5eceafed37e7e32bfc2e90a2bf17050519f4».«result» «M» «a» «Q» «p» ( «HAdd».«hAdd» «M» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «HMul».«hMul» 9 «M» ) ( «HMul».«hMul» ( «HMul».«hMul» 20 «p» ) «M» ) ( «Exists».«intro» ( «HMul».«hMul» 3 «M» ) ( «Exists».«intro» ( «HMul».«hMul» ( «HMul».«hMul» 20 «p» ) «M» ) ( «And».«intro» ( «le_of_lt» ( «And».«left» ( «Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f».«result» «M» «a» «Q» «p» «hM» «hp» «hK» ) ) ) ( «And».«intro» ( «le_of_lt» ( «lt_of_sub_pos» ( «lt_of_lt_of_eq» ( «add_pos» ( «mul_pos» «four_pos» «hM» ) ( «add_pos» «hM» «hM» ) ) ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «M» ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 9 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) «rfl» ) ) ) ) ( «And».«intro» ( «le_of_lt» ( «mul_pos» ( «mul_pos» «Nat».«ofNat_pos» «hp» ) «hM» ) ) ( «And».«intro» ( «le_refl» ( «HMul».«hMul» ( «HMul».«hMul» 20 «p» ) «M» ) ) ( «le_of_lt» ( «And».«right» ( «Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f».«result» «M» «a» «Q» «p» «hM» «hp» «hK» ) ) ) ) ) ) ) ) ) )
  intro r0 h
  apply «Exists».«elim» «h»
  intro T0 hT
  apply «Exists».«intro» «r0»
  apply «Exists».«intro» «T0»
  apply «And».«intro»
  exact «And».«left» «hT»
  apply «And».«intro»
  apply «lt_of_le_of_ne» ( «And».«left» ( «And».«right» ( «And».«right» «hT» ) ) )
  intro h0
  apply «absurd» ( «And».«left» ( «And».«right» ( «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) ) ) )
  apply «not_le_of_gt»
  apply «Eq».«subst» «h0»
  exact «Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f».«result» «M» «a» «Q» «r0» «p» «hM» «hp» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «hK» ) ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «And».«left» «hT» ) )
  apply «And».«intro»
  exact «And».«left» ( «And».«right» ( «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) ) )
  intro r T hr hT0 hP
  apply «Or».«elim» ( «le_or_gt» «r» ( «HMul».«hMul» 9 «M» ) )
  intro hR
  apply «Or».«elim» ( «le_or_gt» «T» ( «HMul».«hMul» ( «HMul».«hMul» 20 «p» ) «M» ) )
  intro hT1
  exact «And».«right» ( «And».«right» ( «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) ) ) «r» «T» «hr» «hR» ( «le_of_lt» «hT0» ) «hT1» «hP»
  intro hT1
  exact «le_of_lt» ( «lt_of_le_of_lt» ( «And».«left» ( «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) ) ) «hT1» )
  intro hR
  apply «le_trans» ( «And».«left» ( «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) ) )
  apply «le_of_lt»
  apply «lt_of_lt_of_le» ( «lt_of_sub_pos» ( «lt_of_lt_of_eq» ( «mul_pos» ( «mul_pos» «two_pos» «hp» ) ( «Iff».«mpr» «sub_pos» «hR» ) ) ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «M» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «p» ) ( «Lean».«RArray».«leaf» «r» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 9 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 20 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) «rfl» ) ) )
  apply «le_of_not_gt»
  intro hlt
  exact «absurd» «hP» ( «not_le_of_gt» ( «Mitty_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122».«result» «M» «a» «Q» «r» «T» «p» «hM» «hp» «hK» ( «lt_trans» ( «lt_of_sub_pos» ( «lt_of_lt_of_eq» ( «add_pos» ( «mul_pos» «four_pos» «hM» ) ( «mul_pos» «four_pos» «hM» ) ) ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «M» ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 9 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) «rfl» ) ) ) «hR» ) ( «le_of_lt» «hT0» ) «hlt» ) )
