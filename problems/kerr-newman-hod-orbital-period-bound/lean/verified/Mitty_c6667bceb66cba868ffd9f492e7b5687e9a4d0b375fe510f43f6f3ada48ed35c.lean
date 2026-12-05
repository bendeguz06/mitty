import Target_c6667bceb66cba868ffd9f492e7b5687e9a4d0b375fe510f43f6f3ada48ed35c
set_option autoImplicit false
theorem Mitty_c6667bceb66cba868ffd9f492e7b5687e9a4d0b375fe510f43f6f3ada48ed35c.result : Target_c6667bceb66cba868ffd9f492e7b5687e9a4d0b375fe510f43f6f3ada48ed35c.goal := by
  intro M a Q r hM ha hQ hr hD
  apply «add_nonneg»
  exact «mul_nonneg» ( «mul_nonneg» «zero_le_two» ( «le_of_lt» «hM» ) ) ( «le_of_lt» «hD» )
  apply «mul_nonneg» «ha»
  apply «sub_nonneg».«mpr»
  apply «le_trans» ( «le_sub_left_of_add_le» «hQ» )
  apply «sub_le_sub_iff».«mpr»
  apply «le_trans»
  apply «add_le_add_left»
  apply «two_mul_le_add_sq»
  apply «le_of_eq_of_le»
  apply «Eq».«symm»
  apply «add_assoc»
  apply «add_le_add_right»
  apply «le_of_eq_of_le»
  apply «Eq».«symm»
  apply «two_mul»
  apply «le_of_le_of_eq» ( «mul_le_mul_of_nonneg_left» ( «le_of_eq_of_le» ( «pow_two» «M» ) ( «mul_le_mul_of_nonneg_left» ( «le_of_lt» «hr» ) ( «le_of_lt» «hM» ) ) ) «zero_le_two» )
  apply «Eq».«symm»
  apply «mul_assoc»
