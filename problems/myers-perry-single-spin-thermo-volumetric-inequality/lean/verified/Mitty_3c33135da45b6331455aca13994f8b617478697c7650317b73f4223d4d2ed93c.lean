import Target_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c
import Mitty_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053
set_option autoImplicit false
theorem Mitty_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c.result : Target_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c.goal := by
  intro A hA
  apply «div_eq_of_eq_mul»
  apply «ne_of_gt»
  exact «hA»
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
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«one_lt_cast»
  decide
  apply «mul_one»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «Eq».«trans»
  apply «mul_one»
  apply «Eq».«trans»
  apply «congrArg»
  apply «Real».«one_rpow»
  apply «mul_one»
  apply «Eq».«trans»
  apply «mul_assoc»
  apply «Eq».«trans»
  apply «congrArg»
  exact «Mitty_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053».«result»
  apply «mul_comm»
