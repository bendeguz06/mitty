import Target_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7
import Mitty_16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b
set_option autoImplicit false
theorem Mitty_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7.result : Target_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7.goal := by
  apply «Iff».«mpr»
  apply «Real».«lt_rpow_inv_iff_of_pos»
  apply «le_of_lt»
  apply «Real».«rpow_pos_of_pos»
  exact «Nat».«ofNat_pos»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Iff».«mpr» «Nat».«cast_pos»
  decide
  apply «lt_of_eq_of_lt»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «Real».«rpow_mul»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Eq».«trans»
  apply «congrArg»
  apply «mul_comm»
  apply «Real».«rpow_mul»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Iff».«mpr»
  apply «Real».«rpow_inv_lt_iff_of_pos»
  apply «le_of_lt»
  apply «Real».«rpow_pos_of_pos»
  exact «Nat».«ofNat_pos»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Iff».«mpr» «Nat».«cast_pos»
  decide
  apply «lt_of_eq_of_lt»
  apply «Real».«rpow_natCast»
  apply «lt_of_lt_of_eq»
  apply «lt_of_eq_of_lt»
  apply «Eq».«symm»
  apply «Nat».«cast_pow»
  apply «Iff».«mpr» «Nat».«cast_lt»
  exact «Mitty_16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b».«result»
  apply «Eq».«trans»
  apply «Nat».«cast_pow»
  apply «Eq».«symm»
  apply «Real».«rpow_natCast»
