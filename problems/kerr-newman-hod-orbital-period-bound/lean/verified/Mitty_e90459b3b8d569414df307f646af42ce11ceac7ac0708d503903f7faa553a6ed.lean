import Target_e90459b3b8d569414df307f646af42ce11ceac7ac0708d503903f7faa553a6ed
set_option autoImplicit false
theorem Mitty_e90459b3b8d569414df307f646af42ce11ceac7ac0708d503903f7faa553a6ed.result : Target_e90459b3b8d569414df307f646af42ce11ceac7ac0708d503903f7faa553a6ed.goal := by
  intro M a Q r hM hQ hr
  apply «add_pos_of_pos_of_nonneg»
  apply «add_pos_of_nonneg_of_pos»
  exact «add_nonneg» ( «add_nonneg» ( «add_nonneg» ( «Even».«pow_nonneg» ( «even_two_mul» 2 ) ( «HSub».«hSub» «M» «a» ) ) ( «mul_nonneg» ( «mul_nonneg» ( «mul_nonneg» ( «le_of_lt» «four_pos» ) ( «le_of_lt» «hM» ) ) ( «sq_nonneg» ( «HSub».«hSub» «M» «a» ) ) ) ( «le_of_lt» ( «sub_pos».«mpr» «hr» ) ) ) ) ( «mul_nonneg» ( «add_nonneg» ( «sq_nonneg» «a» ) ( «mul_nonneg» «zero_le_two» ( «sq_nonneg» «M» ) ) ) ( «sq_nonneg» ( «HSub».«hSub» «r» «M» ) ) ) ) ( «mul_nonneg» ( «mul_nonneg» ( «le_of_lt» «four_pos» ) ( «le_of_lt» «hM» ) ) ( «pow_nonneg» ( «le_of_lt» ( «sub_pos».«mpr» «hr» ) ) 3 ) )
  exact «pow_pos» ( «sub_pos».«mpr» «hr» ) 4
  apply «mul_nonneg»
  apply «sq_nonneg»
  apply «le_of_le_of_eq» ( «sub_nonneg».«mpr» «hQ» )
  apply «Eq».«symm»
  apply «sub_sub»
