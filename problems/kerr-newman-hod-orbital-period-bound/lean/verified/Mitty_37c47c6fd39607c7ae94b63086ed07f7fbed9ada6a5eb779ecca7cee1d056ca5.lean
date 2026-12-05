import Target_37c47c6fd39607c7ae94b63086ed07f7fbed9ada6a5eb779ecca7cee1d056ca5
set_option autoImplicit false
theorem Mitty_37c47c6fd39607c7ae94b63086ed07f7fbed9ada6a5eb779ecca7cee1d056ca5.result : Target_37c47c6fd39607c7ae94b63086ed07f7fbed9ada6a5eb779ecca7cee1d056ca5.goal := by
  intro M a Q r hM ha haM hr hD
  exact «add_nonneg» ( «mul_nonneg» ( «sub_nonneg».«mpr» «haM» ) ( «le_of_lt» «hD» ) ) ( «mul_nonneg» «ha» ( «add_nonneg» ( «sub_nonneg».«mpr» ( «le_trans» ( «mul_le_mul_of_nonneg_left» «haM» ( «le_of_lt» «hM» ) ) ( «le_of_le_of_eq» ( «mul_self_le_mul_self» ( «le_of_lt» «hM» ) ( «le_of_lt» «hr» ) ) ( «Eq».«symm» ( «pow_two» «r» ) ) ) ) ) ( «sq_nonneg» «a» ) ) )
