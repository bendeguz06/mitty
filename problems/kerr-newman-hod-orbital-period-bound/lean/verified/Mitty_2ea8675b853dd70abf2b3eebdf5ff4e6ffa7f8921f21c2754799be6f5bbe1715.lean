import Target_2ea8675b853dd70abf2b3eebdf5ff4e6ffa7f8921f21c2754799be6f5bbe1715
set_option autoImplicit false
theorem Mitty_2ea8675b853dd70abf2b3eebdf5ff4e6ffa7f8921f21c2754799be6f5bbe1715.result : Target_2ea8675b853dd70abf2b3eebdf5ff4e6ffa7f8921f21c2754799be6f5bbe1715.goal := by
  intro A B c T h0 h1 hW hV
  apply «Or».«elim» ( «le_total» 0 «A» )
  intro hA
  exact «le_trans» ( «sub_le_sub_right» ( «mul_le_mul_of_nonneg_left» ( «add_le_add_left» «h1» «c» ) «hA» ) «B» ) «hV»
  intro hA
  exact «le_trans» ( «sub_le_sub_right» ( «mul_le_mul_of_nonpos_left» ( «le_add_of_nonneg_right» «h0» ) «hA» ) «B» ) «hW»
