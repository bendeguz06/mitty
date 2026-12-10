import Target_fb3fcb97c5339b2d5e09369aeb21d9aac624fa50c571543179db36a02f3e3672
set_option autoImplicit false
theorem Mitty_fb3fcb97c5339b2d5e09369aeb21d9aac624fa50c571543179db36a02f3e3672.result : Target_fb3fcb97c5339b2d5e09369aeb21d9aac624fa50c571543179db36a02f3e3672.goal := by
  intro A B d hd hB h
  apply «Iff».«mpr» ( «one_le_div» ( «mul_pos» ( «Iff».«mpr» «Real».«sqrt_pos» «three_pos» ) ( «Iff».«mpr» «Real».«sqrt_pos» «hB» ) ) )
  apply «le_of_eq_of_le» ( «Eq».«symm» ( «Real».«sqrt_mul» «zero_le_three» «B» ) )
  apply «Real».«sqrt_le_sqrt»
  apply «le_of_eq_of_le» ( «Eq».«symm» ( «Eq».«trans» ( «mul_div_assoc» ( «Mul».«mul» 3 «B» ) «d» «d» ) ( «Eq».«trans» ( «congrArg» ( «HMul».«hMul» ( «Mul».«mul» 3 «B» ) ) ( «div_self» ( «LT».«lt».«ne'» «hd» ) ) ) ( «mul_one» ( «Mul».«mul» 3 «B» ) ) ) ) )
  exact «Iff».«mpr» ( «div_le_div_iff_of_pos_right» «hd» ) «h»
