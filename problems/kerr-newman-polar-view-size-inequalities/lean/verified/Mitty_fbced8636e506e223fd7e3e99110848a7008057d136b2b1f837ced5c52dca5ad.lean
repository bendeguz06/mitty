import Target_fbced8636e506e223fd7e3e99110848a7008057d136b2b1f837ced5c52dca5ad
import Mitty_02ab009d42107d0c181492c4cff16c644d87804de21ee0885a8f4349998fed33
import Mitty_553dc75f303db7db4743a2a31055335e7c439f18b58248cb9874f3e0f25fa815
import Mitty_759c0e9dc76fb8220ae785dd6552b61dd10a2659e3548d4faea9ab67162a1b02
import Mitty_df77c2435007bdf0ff02cdae1f5d168b25c629045b973d50d0d8d02d6d6b4c20
set_option autoImplicit false
theorem Mitty_fbced8636e506e223fd7e3e99110848a7008057d136b2b1f837ced5c52dca5ad.result : Target_fbced8636e506e223fd7e3e99110848a7008057d136b2b1f837ced5c52dca5ad.goal := by
  intro m a q r hm hdom h2 h3 hp
  apply «Mitty_553dc75f303db7db4743a2a31055335e7c439f18b58248cb9874f3e0f25fa815».«result»
  apply «add_pos_of_pos_of_nonneg»
  apply «pow_pos»
  apply «add_pos_of_pos_of_nonneg» «hm»
  apply «Real».«sqrt_nonneg»
  apply «sq_nonneg»
  apply «Mitty_df77c2435007bdf0ff02cdae1f5d168b25c629045b973d50d0d8d02d6d6b4c20».«result» «m» «a» «q»
  exact «hm»
  exact «hdom»
  exact «Mitty_759c0e9dc76fb8220ae785dd6552b61dd10a2659e3548d4faea9ab67162a1b02».«result» «m» «a» «q» «r» «hm» «hdom» «h2» «h3» «hp»
  exact «Mitty_02ab009d42107d0c181492c4cff16c644d87804de21ee0885a8f4349998fed33».«result» «m» «a» «q» «r» «hm» «hdom» «h2» «h3» «hp»
