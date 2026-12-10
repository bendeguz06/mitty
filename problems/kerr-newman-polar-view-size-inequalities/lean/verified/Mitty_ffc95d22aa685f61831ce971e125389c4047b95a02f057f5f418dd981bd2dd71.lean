import Target_ffc95d22aa685f61831ce971e125389c4047b95a02f057f5f418dd981bd2dd71
import Mitty_7585d533390daaa65955d3b0313e2b50f3562a9fd0e793b9568d8260f8bbaefa
import Mitty_e671e78f6110a933bc0dbb987be947288520064732882d8e749dabed184fd17e
import Mitty_3ebbddcd583641ecb38c9adb9064f8241b96489492afb21de34adaf050cbe96b
set_option autoImplicit false
theorem Mitty_ffc95d22aa685f61831ce971e125389c4047b95a02f057f5f418dd981bd2dd71.result : Target_ffc95d22aa685f61831ce971e125389c4047b95a02f057f5f418dd981bd2dd71.goal := by
  intro m a q r hm hdom hp hmax
  apply «le_of_not_gt»
  intro hlt
  apply «Exists».«elim» ( «Mitty_e671e78f6110a933bc0dbb987be947288520064732882d8e749dabed184fd17e».«result» ( «Sub».«sub» «r» ( «Mul».«mul» 3 «m» ) ) ( «Add».«add» ( «Add».«add» ( «Sub».«sub» ( «Monoid».«npow» 2 «r» ) ( «Mul».«mul» ( «Mul».«mul» 3 «m» ) «r» ) ) ( «Monoid».«npow» 2 «a» ) ) ( «Mul».«mul» 2 ( «Monoid».«npow» 2 «q» ) ) ) ( «Mul».«mul» 2 «m» ) ( «nonpos_of_mul_nonpos_right» ( «Eq».«trans_le» ( «Eq».«symm» ( «Mitty_7585d533390daaa65955d3b0313e2b50f3562a9fd0e793b9568d8260f8bbaefa».«result» «m» «a» «q» «r» ( «Mul».«mul» 2 «m» ) ) ) ( «Iff».«mpr» «sub_nonpos» ( «le_of_le_of_eq» ( «Mitty_3ebbddcd583641ecb38c9adb9064f8241b96489492afb21de34adaf050cbe96b».«result» «m» «a» «q» «hm» «hdom» ) ( «Eq».«symm» «hp» ) ) ) ) ( «Iff».«mpr» «sub_pos» «hlt» ) ) )
  intro s hs
  exact «absurd» ( «hmax» «s» ( «Eq».«trans» ( «eq_of_sub_eq_zero» ( «Eq».«trans» ( «Mitty_7585d533390daaa65955d3b0313e2b50f3562a9fd0e793b9568d8260f8bbaefa».«result» «m» «a» «q» «r» «s» ) ( «mul_eq_zero_of_right» ( «Sub».«sub» «s» «r» ) ( «And».«right» «hs» ) ) ) ) «hp» ) ) ( «not_le_of_gt» ( «lt_of_lt_of_le» «hlt» ( «And».«left» «hs» ) ) )
