import Target_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4
import Mitty_87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64
import Mitty_36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da
set_option autoImplicit false
theorem Mitty_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4.result : Target_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4.goal := by
  intro m r t hm hr ht
  apply «Iff».«mp» «sub_nonneg»
  apply «Eq».«trans_ge»
  exact «Eq».«symm» ( «Mitty_87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64».«result» «m» «r» «t» )
  apply «Mitty_36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da».«result»
  exact «hm»
  exact «Iff».«mpr» «sub_nonneg» «hr»
  exact «ht»
