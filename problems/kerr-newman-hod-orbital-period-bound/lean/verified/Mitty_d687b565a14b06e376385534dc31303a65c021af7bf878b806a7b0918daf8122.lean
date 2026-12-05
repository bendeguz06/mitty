import Target_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122
import Mitty_1b5e2477e6e54979a3b64b9eeb7a96a30272eda8ad4787789c66eef845d4d4b0
import Mitty_c6c6872d96687d07b9e4a09f30f6e9d01c00900628cbd2fedbcdaea2f8dd8c75
import Mitty_c72b461890cc1e0145e435f8c5a8c52e4ccc57ba646ede22507a49edbc02e044
set_option autoImplicit false
theorem Mitty_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122.result : Target_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122.goal := by
  intro M a Q r T p hM hp hK hr hT hTY
  apply «Or».«elim» ( «le_total» 0 «a» )
  intro ha
  exact «lt_of_le_of_lt» ( «Mitty_c72b461890cc1e0145e435f8c5a8c52e4ccc57ba646ede22507a49edbc02e044».«result» «M» «a» «Q» «r» «T» «p» «hK» ) ( «Mitty_1b5e2477e6e54979a3b64b9eeb7a96a30272eda8ad4787789c66eef845d4d4b0».«result» «M» «a» «r» «T» «p» «hM» «hp» «ha» ( «And».«right» ( «abs_le_of_sq_le_sq'» ( «le_trans» ( «le_add_of_nonneg_right» ( «sq_nonneg» «Q» ) ) «hK» ) ( «le_of_lt» «hM» ) ) ) «hr» «hT» «hTY» )
  intro ha
  apply «lt_of_le_of_lt» ( «Mitty_c6c6872d96687d07b9e4a09f30f6e9d01c00900628cbd2fedbcdaea2f8dd8c75».«result» «M» «a» «Q» «r» «T» «p» «ha» «hT» ( «le_of_lt» «hp» ) ( «Iff».«mpr» «sub_nonneg» ( «le_trans» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «hK» ) ( «Eq».«trans_le» ( «pow_two» «M» ) ( «mul_le_mul» ( «le_mul_of_one_le_left» ( «le_of_lt» «hM» ) «one_le_two» ) ( «le_of_lt» «hr» ) ( «le_of_lt» «hM» ) ( «mul_nonneg» «zero_le_two» ( «le_of_lt» «hM» ) ) ) ) ) ) )
  exact «lt_of_le_of_lt» ( «Mitty_c72b461890cc1e0145e435f8c5a8c52e4ccc57ba646ede22507a49edbc02e044».«result» «M» ( «Neg».«neg» «a» ) «Q» «r» «T» «p» ( «Eq».«trans_le» ( «congrFun» ( «congrArg» «HAdd».«hAdd» ( «neg_sq» «a» ) ) ( «HPow».«hPow» «Q» 2 ) ) «hK» ) ) ( «Mitty_1b5e2477e6e54979a3b64b9eeb7a96a30272eda8ad4787789c66eef845d4d4b0».«result» «M» ( «Neg».«neg» «a» ) «r» «T» «p» «hM» «hp» ( «Iff».«mpr» «neg_nonneg» «ha» ) ( «Iff».«mpr» «neg_le» ( «And».«left» ( «abs_le_of_sq_le_sq'» ( «le_trans» ( «le_add_of_nonneg_right» ( «sq_nonneg» «Q» ) ) «hK» ) ( «le_of_lt» «hM» ) ) ) ) «hr» «hT» «hTY» )
