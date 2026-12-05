import Target_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985
set_option autoImplicit false
theorem Mitty_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985.result : Target_6eaea6643dcf3181c00b4c0a36ddb5fd909db8fe38d1bb620e97c5ed0e68a985.goal := by
  intro M a Q r hM ha hQ hr
  constructor
  apply «lt_of_lt_of_le'» «hr»
  apply «le_add_of_nonneg_right»
  apply «Real».«sqrt_nonneg»
  constructor
  apply «lt_of_lt_of_eq» ( «sub_pos».«mpr» ( «Iff».«mp» ( «Real».«sqrt_lt'» ( «sub_pos».«mpr» ( «lt_of_lt_of_le'» «hr» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ) ) ) ( «lt_sub_iff_add_lt'».«mpr» «hr» ) ) )
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «sub_sq»
  apply «Eq».«trans»
  apply «sub_sub_eq_add_sub»
  apply «Eq».«trans»
  apply «sub_sub_eq_add_sub»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «congrFun»
  apply «congrArg»
  apply «add_right_comm»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «add_right_comm»
  apply «Eq».«trans»
  apply «add_sub_cancel_right»
  apply «Eq».«trans»
  apply «add_right_comm»
  apply «congrFun»
  apply «congrArg»
  apply «congrFun»
  apply «congrArg»
  apply «congrArg»
  apply «mul_right_comm»
  exact «le_trans» ( «le_abs_self» «a» ) ( «le_of_le_of_eq» ( «sq_le_sq».«mp» ( «le_trans» ( «le_add_of_nonneg_right» ( «sq_nonneg» «Q» ) ) «hQ» ) ) ( «abs_of_pos» «hM» ) )
