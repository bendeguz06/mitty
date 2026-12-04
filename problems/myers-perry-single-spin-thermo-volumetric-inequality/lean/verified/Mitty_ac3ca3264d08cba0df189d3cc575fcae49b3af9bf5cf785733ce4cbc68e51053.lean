import Target_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053
import Mitty_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea
set_option autoImplicit false
theorem Mitty_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053.result : Target_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053.goal := by
  apply «Eq».«symm»
  apply «Eq».«trans» ( «Nat».«cast_mul» 101 26 )
  apply «Eq».«symm»
  apply «congr»
  apply «congrArg»
  exact «Mitty_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea».«result»
  apply «Eq».«symm»
  apply «Eq».«trans» ( «Nat».«cast_add» 1 25 )
  apply «congr»
  apply «congrArg»
  exact «Nat».«cast_one»
  apply «Eq».«symm»
  apply «div_eq_of_eq_mul»
  apply «mul_ne_zero»
  apply «ne_of_gt»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «pow_ne_zero»
  exact «one_ne_zero»
  apply «Eq».«trans» ( «Eq».«symm» ( «Nat».«cast_pow» 10 2 ) )
  apply «Eq».«trans» ( «Nat».«cast_mul» 25 4 )
  apply «congrArg»
  apply «Eq».«symm»
  apply «Eq».«trans»
  apply «congrArg»
  apply «one_pow»
  apply «Eq».«trans»
  apply «mul_one»
  apply «sub_eq_of_eq_add»
  exact «Nat».«cast_add» 4 2
