import Target_81153952d30873352c2e6c0d4ff3fee2a50fa3aa0d33299c9d9fcc3527d788d8
import Mitty_1e2861abc211277e7dc255bd3c6a210367b16e5b51a271eb860d5086253bf334
import Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f
import Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f
import Mitty_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c
import Mitty_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1
import Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e
import Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204
import Mitty_b60e1cd040a8694a179a21fdae1d2b4195710f73e26354c55b287ccfe2638739
set_option autoImplicit false
theorem Mitty_81153952d30873352c2e6c0d4ff3fee2a50fa3aa0d33299c9d9fcc3527d788d8.result : Target_81153952d30873352c2e6c0d4ff3fee2a50fa3aa0d33299c9d9fcc3527d788d8.goal := by
  intro M a Q Q2 hM ha hK hK2 hQQ
  apply «Exists».«elim» ( «Mitty_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c».«result» «M» «a» «Q» «Real».«pi» «hM» «Real».«pi_pos» «hK» )
  intro r0 h
  apply «Exists».«elim» «h»
  intro T0 hT
  apply «Exists».«elim» ( «Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204».«result» «M» «a» «Q2» «r0» «Real».«pi» «T0» ( «le_of_lt» ( «And».«left» ( «And».«right» «hT» ) ) ) ( «Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f».«result» «M» «a» «Q2» «r0» «Real».«pi» «hM» «Real».«pi_pos» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «hK2» ) ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «And».«left» «hT» ) ) ) ( «Mitty_1e2861abc211277e7dc255bd3c6a210367b16e5b51a271eb860d5086253bf334».«result» «M» «a» «Q» «Q2» «r0» «T0» «Real».«pi» «Real».«pi_pos» ( «lt_of_lt_of_le» «hM» ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «And».«left» «hT» ) ) ) «hQQ» ( «And».«left» ( «And».«right» ( «And».«right» «hT» ) ) ) ) )
  intro T1 hT1
  apply «Exists».«elim» ( «Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204».«result» «M» «a» «Q» ( «HMul».«hMul» 3 «M» ) «Real».«pi» ( «HMul».«hMul» ( «HMul».«hMul» 20 «Real».«pi» ) «M» ) ( «le_of_lt» ( «mul_pos» ( «mul_pos» «Nat».«ofNat_pos» «Real».«pi_pos» ) «hM» ) ) ( «Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f».«result» «M» «a» «Q» ( «HMul».«hMul» 3 «M» ) «Real».«pi» «hM» «Real».«pi_pos» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «hK» ) ( «le_of_lt» ( «lt_of_sub_pos» ( «lt_of_lt_of_eq» ( «add_pos» «hM» «hM» ) ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «M» ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) «rfl» ) ) ) ) ) ( «And».«right» ( «Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f».«result» «M» «a» «Q» «Real».«pi» «hM» «Real».«pi_pos» «hK» ) ) )
  intro Tw hTw
  apply «Mitty_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1».«result»
  exact «Exists».«intro» «Tw» ( «Exists».«intro» ( «HMul».«hMul» 3 «M» ) ( «And».«intro» ( «And».«left» ( «Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f».«result» «M» «a» «Q» «Real».«pi» «hM» «Real».«pi_pos» «hK» ) ) ( «And».«intro» ( «And».«left» «hTw» ) ( «Iff».«mpr» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q» ( «HMul».«hMul» 3 «M» ) «Tw» «Real».«pi» ( «ne_of_gt» ( «lt_trans» «hM» ( «lt_of_sub_pos» ( «lt_of_lt_of_eq» ( «add_pos» «hM» «hM» ) ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «M» ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) «rfl» ) ) ) ) ) ) ( «And».«right» ( «And».«right» «hTw» ) ) ) ) ) )
  intro t ht
  apply «Exists».«elim» «ht»
  intro r hr
  exact «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) «r» «t» ( «le_of_lt» ( «And».«left» «hr» ) ) ( «And».«left» ( «And».«right» «hr» ) ) ( «le_of_eq» ( «Eq».«symm» ( «Iff».«mp» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q» «r» «t» «Real».«pi» ( «ne_of_gt» ( «lt_of_lt_of_le» «hM» ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «le_of_lt» ( «And».«left» «hr» ) ) ) ) ) ) ( «And».«right» ( «And».«right» «hr» ) ) ) ) )
  intro t ht
  apply «Exists».«elim» «ht»
  intro r hr
  exact «le_of_lt» ( «And».«left» ( «And».«right» «hr» ) )
  exact «Exists».«intro» «r0» ( «And».«intro» ( «lt_of_lt_of_le» ( «Mitty_b60e1cd040a8694a179a21fdae1d2b4195710f73e26354c55b287ccfe2638739».«result» «M» «a» «Q» «a» «Q2» ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «hK2» ) ) ( «sub_lt_sub_left» «hQQ» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ) ) ( «And».«left» «hT» ) ) ( «And».«intro» ( «And».«left» «hT1» ) ( «Iff».«mpr» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q2» «r0» «T1» «Real».«pi» ( «ne_of_gt» ( «lt_of_lt_of_le» «hM» ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «And».«left» «hT» ) ) ) ) ) ( «And».«right» ( «And».«right» «hT1» ) ) ) ) )
  exact «And».«left» ( «And».«right» «hT1» )
