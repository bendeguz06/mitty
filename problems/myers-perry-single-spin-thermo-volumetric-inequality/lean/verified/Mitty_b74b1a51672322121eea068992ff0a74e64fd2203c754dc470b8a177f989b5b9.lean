import Target_b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9
import Mitty_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec
import Mitty_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c
import Mitty_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7
set_option autoImplicit false
theorem Mitty_b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9.result : Target_b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9.goal := by
  apply «Exists».«intro» 6
  constructor
  exact «Nat».«le_refl» 6
  apply «Exists».«intro» 1
  apply «Exists».«intro» 10
  constructor
  exact «zero_lt_one»
  constructor
  apply «div_pos»
  apply «add_pos»
  apply «mul_pos»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «pow_pos»
  exact «zero_lt_one»
  apply «mul_pos»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «pow_pos»
  exact «Nat».«ofNat_pos»
  apply «mul_pos»
  apply «mul_pos»
  apply «mul_pos»
  exact «Nat».«ofNat_pos»
  exact «Real».«pi_pos»
  exact «zero_lt_one»
  apply «add_pos»
  apply «pow_pos»
  exact «zero_lt_one»
  apply «pow_pos»
  exact «Nat».«ofNat_pos»
  intro A hA
  constructor
  apply «mul_pos»
  apply «mul_pos»
  apply «div_pos»
  apply «mul_pos»
  exact «hA»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «mul_pos»
  exact «Nat».«ofNat_pos»
  exact «Real».«pi_pos»
  apply «add_pos»
  apply «pow_pos»
  exact «zero_lt_one»
  apply «pow_pos»
  exact «Nat».«ofNat_pos»
  apply «Real».«rpow_pos_of_pos»
  exact «zero_lt_one»
  apply «not_le_of_gt»
  apply «lt_of_eq_of_lt»
  apply «congr»
  apply «congrArg»
  exact «Mitty_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec».«result» «A» «hA»
  apply «Eq».«trans»
  apply «one_div»
  apply «congrArg»
  apply «sub_eq_of_eq_add»
  exact «Nat».«cast_add» 3 3
  apply «lt_of_lt_of_eq»
  exact «Mitty_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7».«result»
  apply «Eq».«symm»
  apply «congr»
  apply «congrArg»
  exact «Mitty_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c».«result» «A» «hA»
  apply «Eq».«trans»
  apply «one_div»
  apply «congrArg»
  apply «sub_eq_of_eq_add»
  exact «Nat».«cast_succ» 5
