import Target_d5f61076aa5966d1307e0f86821c060cf2e15f6816469d97ac9b7838a93f56ca
import Mitty_5301307e5e5264e644ad15e3328b69d53cdf198ea8e4bc5b0861b6e72db5172f
set_option autoImplicit false
theorem Mitty_d5f61076aa5966d1307e0f86821c060cf2e15f6816469d97ac9b7838a93f56ca.result : Target_d5f61076aa5966d1307e0f86821c060cf2e15f6816469d97ac9b7838a93f56ca.goal := by
  intro a b h ha
  exact «Eq».«trans» ( «Eq».«symm» ( «Mitty_5301307e5e5264e644ad15e3328b69d53cdf198ea8e4bc5b0861b6e72db5172f».«result» «a».«length» «b».«length» 4 7 «h» ) ) «ha»
