import Target_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec
import Mitty_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea
set_option autoImplicit false
theorem Mitty_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec.result : Target_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec.goal := by
  intro A hA
  apply «div_eq_of_eq_mul»
  apply «mul_ne_zero»
  apply «ne_of_gt»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «ne_of_gt»
  exact «hA»
  apply «Eq».«trans»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congrArg»
  apply «Real».«one_rpow»
  apply «mul_one»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «mul_assoc»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «mul_div_assoc»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «mul_comm»
  apply «Eq».«trans»
  apply «mul_div_assoc»
  apply «Eq».«trans»
  apply «congrArg»
  apply «div_self»
  apply «ne_of_gt»
  apply «mul_pos»
  exact «Nat».«ofNat_pos»
  exact «Real».«pi_pos»
  apply «mul_one»
  apply «Eq».«trans»
  apply «congrArg»
  exact «Mitty_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea».«result»
  apply «Eq».«trans»
  apply «mul_comm»
  apply «congrArg»
  apply «mul_comm»
