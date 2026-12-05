import Target_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc
import Mitty_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4
set_option autoImplicit false
theorem Mitty_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc.result : Target_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc.goal := by
  intro m r t hm hr ht
  apply «le_of_le_of_eq'»
  exact «le_of_le_of_eq» ( «div_le_div_of_nonneg_right» ( «Mitty_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4».«result» «m» «r» «t» «hm» «hr» «ht» ) ( «le_of_lt» ( «mul_pos» ( «mul_pos» «Nat».«ofNat_pos» ( «pow_pos» «hm» 2 ) ) ( «mul_pos» «ht» ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» «ht» ) ) 2 ) ) ) ) ) ( «IsUnit».«div_mul_left» ( «Ne».«isUnit» ( «ne_of_gt» ( «mul_pos» «ht» ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» «ht» ) ) 2 ) ) ) ) )
  apply «Eq».«symm»
  apply «mul_div_mul_left»
  exact «ne_of_gt» ( «mul_pos» «Nat».«ofNat_pos» ( «pow_pos» «hm» 2 ) )
