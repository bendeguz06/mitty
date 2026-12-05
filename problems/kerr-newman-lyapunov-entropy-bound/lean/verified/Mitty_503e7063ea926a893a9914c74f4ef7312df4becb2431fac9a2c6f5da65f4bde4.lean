import Target_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4
set_option autoImplicit false
theorem Mitty_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4.result : Target_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4.goal := by
  intro m x Q hm hx hQ hQm
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» «hQ» 2
  apply «mul_nonneg»
  exact «hx»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 4
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» «hx» 4
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «hm»
  exact «hx»
  apply «add_nonneg»
  apply «sq_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  apply «sq_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «add_nonneg»
  exact «hx»
  exact «le_of_lt» «hm»
  apply «sq_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  exact «pow_nonneg» «hx» 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «le_of_lt» «hm»
  exact «hx»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «Iff».«mpr» «sub_nonneg» «hQm»
  exact «hQ»
  apply «mul_nonneg»
  exact «hx»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 4
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» «hx» 4
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «hm»
  exact «hx»
  apply «add_nonneg»
  apply «sq_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 3
  exact «Iff».«mpr» «sub_nonneg» «hQm»
  exact «pow_nonneg» «hQ» 2
