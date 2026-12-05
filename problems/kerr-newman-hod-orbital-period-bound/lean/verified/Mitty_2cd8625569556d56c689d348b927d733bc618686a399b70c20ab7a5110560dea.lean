import Target_2cd8625569556d56c689d348b927d733bc618686a399b70c20ab7a5110560dea
import Mitty_37c47c6fd39607c7ae94b63086ed07f7fbed9ada6a5eb779ecca7cee1d056ca5
import Mitty_97ab0b7b9b4f2cdc5ff6b567336d1c3f88f7566a0c5643b02d018801b8b177aa
set_option autoImplicit false
theorem Mitty_2cd8625569556d56c689d348b927d733bc618686a399b70c20ab7a5110560dea.result : Target_2cd8625569556d56c689d348b927d733bc618686a399b70c20ab7a5110560dea.goal := by
  intro M a Q r hM ha haM hr hD
  apply «le_of_eq_of_le» ( «Mitty_97ab0b7b9b4f2cdc5ff6b567336d1c3f88f7566a0c5643b02d018801b8b177aa».«result» «M» «a» «Q» «r» ( «ne_of_gt» ( «lt_trans» «hM» «hr» ) ) )
  apply «neg_nonpos».«mpr»
  exact «div_nonneg» ( «mul_nonneg» ( «mul_nonneg» ( «le_of_lt» «four_pos» ) ( «le_of_lt» «Real».«pi_pos» ) ) ( «Mitty_37c47c6fd39607c7ae94b63086ed07f7fbed9ada6a5eb779ecca7cee1d056ca5».«result» «M» «a» «Q» «r» «hM» «ha» «haM» «hr» «hD» ) ) ( «le_of_lt» ( «pow_pos» ( «lt_trans» «hM» «hr» ) 2 ) )
