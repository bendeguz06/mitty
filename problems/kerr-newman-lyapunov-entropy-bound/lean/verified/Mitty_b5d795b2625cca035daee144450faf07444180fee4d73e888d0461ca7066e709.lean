import Target_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709
set_option autoImplicit false
theorem Mitty_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709.result : Target_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709.goal := by
  intro L S B hS hSB h
  apply «Or».«elim» ( «le_total» 0 «L» )
  intro hL
  exact «le_trans» ( «mul_le_mul_of_nonneg_right» ( «mul_le_mul_of_nonneg_left» «hSB» ( «le_of_lt» «Nat».«ofNat_pos» ) ) «hL» ) «h»
  intro hL
  exact «le_trans» ( «mul_nonpos_of_nonneg_of_nonpos» ( «mul_nonneg» ( «le_of_lt» «Nat».«ofNat_pos» ) «hS» ) «hL» ) ( «le_of_lt» «Nat».«ofNat_pos» )
