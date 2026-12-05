import Target_e2d6e77f4bf4cdb52860664e00371e26c7b78cfb53f0c081eff33bd132fc1e94
import Mitty_0fba50c08dbbabf2b8979a25dade43b0f18f35c1c7d2fa29a738f6a42c44a4a7
import Mitty_35c432fd44cd1cdfb9b9f44e982aa28060c5892775d003e36945fd7841a94bcb
import Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e
set_option autoImplicit false
theorem Mitty_e2d6e77f4bf4cdb52860664e00371e26c7b78cfb53f0c081eff33bd132fc1e94.result : Target_e2d6e77f4bf4cdb52860664e00371e26c7b78cfb53f0c081eff33bd132fc1e94.goal := by
  intro M a Q hM hK r hr T hT h4
  apply «Or».«elim» ( «lt_or_eq_of_le» ( «Mitty_0fba50c08dbbabf2b8979a25dade43b0f18f35c1c7d2fa29a738f6a42c44a4a7».«result» «M» «a» «Q» «hM» «hK» «r» «hr» «T» «hT» «h4» ) )
  intro h
  exact «Or».«inl» «h»
  intro h
  apply «Or».«inr»
  exact «Mitty_35c432fd44cd1cdfb9b9f44e982aa28060c5892775d003e36945fd7841a94bcb».«result» «M» «a» «Q» «r» «Real».«pi» «hM» «Real».«pi_pos» «hK» «hr» ( «Eq».«rec» ( «Iff».«mp» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q» «r» «T» «Real».«pi» ( «ne_of_gt» ( «lt_trans» «hM» «hr» ) ) ) «h4» ) ( «Eq».«symm» «h» ) )
