import Target_5a0f482db3d371b45f006becbac95c139c30b915d694ac5a3d0caa0c585ed7d4
import Mitty_3ebbddcd583641ecb38c9adb9064f8241b96489492afb21de34adaf050cbe96b
import Mitty_474ddf09353cb2755af75114ffe9e66f70a6ffe97e72e3eec9a3f5255257dcc0
set_option autoImplicit false
theorem Mitty_5a0f482db3d371b45f006becbac95c139c30b915d694ac5a3d0caa0c585ed7d4.result : Target_5a0f482db3d371b45f006becbac95c139c30b915d694ac5a3d0caa0c585ed7d4.goal := by
  intro m a q hm hdom
  apply «Exists».«elim» ( «intermediate_value_Icc» ( «mul_le_mul_of_nonneg_right» ( «Iff».«mpr» «Nat».«ofNat_le» ( «Nat».«le_succ» 2 ) ) ( «le_of_lt» «hm» ) ) ( «Continuous».«continuousOn» ( «Continuous».«comp» ( «continuous_add_right» ( «Mul».«mul» ( «Monoid».«npow» 2 «a» ) «m» ) ) ( «Continuous».«add» ( «Continuous».«sub» ( «continuous_pow» 3 ) ( «Continuous».«comp» ( «continuous_mul_left» ( «Mul».«mul» 3 «m» ) ) ( «continuous_pow» 2 ) ) ) ( «continuous_mul_left» ( «Add».«add» ( «Monoid».«npow» 2 «a» ) ( «Mul».«mul» 2 ( «Monoid».«npow» 2 «q» ) ) ) ) ) ) ) ( «And».«intro» ( «Mitty_3ebbddcd583641ecb38c9adb9064f8241b96489492afb21de34adaf050cbe96b».«result» «m» «a» «q» «hm» «hdom» ) ( «Mitty_474ddf09353cb2755af75114ffe9e66f70a6ffe97e72e3eec9a3f5255257dcc0».«result» «m» «a» «q» ( «le_of_lt» «hm» ) ) ) )
  intro r hr
  exact «Exists».«intro» «r» ( «And».«intro» ( «And».«left» ( «And».«left» «hr» ) ) ( «And».«intro» ( «And».«right» ( «And».«left» «hr» ) ) ( «And».«right» «hr» ) ) )
