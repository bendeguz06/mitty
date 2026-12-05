import Target_0fba50c08dbbabf2b8979a25dade43b0f18f35c1c7d2fa29a738f6a42c44a4a7
import Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e
import Mitty_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122
set_option autoImplicit false
theorem Mitty_0fba50c08dbbabf2b8979a25dade43b0f18f35c1c7d2fa29a738f6a42c44a4a7.result : Target_0fba50c08dbbabf2b8979a25dade43b0f18f35c1c7d2fa29a738f6a42c44a4a7.goal := by
  intro M a Q hM hK r hr T hT h4
  apply «Iff».«mp» «not_lt»
  intro hlt
  exact «ne_of_lt» ( «Mitty_d687b565a14b06e376385534dc31303a65c021af7bf878b806a7b0918daf8122».«result» «M» «a» «Q» «r» «T» «Real».«pi» «hM» «Real».«pi_pos» «hK» «hr» ( «le_of_lt» «hT» ) «hlt» ) ( «Iff».«mp» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q» «r» «T» «Real».«pi» ( «ne_of_gt» ( «lt_trans» «hM» «hr» ) ) ) «h4» )
