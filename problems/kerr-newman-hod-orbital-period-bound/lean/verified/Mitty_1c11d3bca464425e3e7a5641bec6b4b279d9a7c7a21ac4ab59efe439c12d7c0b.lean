import Target_1c11d3bca464425e3e7a5641bec6b4b279d9a7c7a21ac4ab59efe439c12d7c0b
import Mitty_50df8a5d46b6d99a27c45e12dd720498afe403f5574c872bb9a7f2efeb5dce34
import Mitty_c6667bceb66cba868ffd9f492e7b5687e9a4d0b375fe510f43f6f3ada48ed35c
set_option autoImplicit false
theorem Mitty_1c11d3bca464425e3e7a5641bec6b4b279d9a7c7a21ac4ab59efe439c12d7c0b.result : Target_1c11d3bca464425e3e7a5641bec6b4b279d9a7c7a21ac4ab59efe439c12d7c0b.goal := by
  intro M a Q r hM ha hQ hr hD
  apply «le_of_eq_of_le» ( «Mitty_50df8a5d46b6d99a27c45e12dd720498afe403f5574c872bb9a7f2efeb5dce34».«result» «M» «a» «Q» «r» ( «ne_of_gt» ( «lt_trans» «hM» «hr» ) ) )
  apply «neg_nonpos».«mpr»
  exact «div_nonneg» ( «mul_nonneg» ( «mul_nonneg» ( «le_of_lt» «four_pos» ) ( «le_of_lt» «Real».«pi_pos» ) ) ( «Mitty_c6667bceb66cba868ffd9f492e7b5687e9a4d0b375fe510f43f6f3ada48ed35c».«result» «M» «a» «Q» «r» «hM» «ha» «hQ» «hr» «hD» ) ) ( «le_of_lt» ( «pow_pos» ( «lt_trans» «hM» «hr» ) 2 ) )
