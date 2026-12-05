import Target_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b
import Mitty_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6
set_option autoImplicit false
theorem Mitty_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b.result : Target_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b.goal := by
  intro m r q hm hr hq hq2
  apply «Eq».«trans_le»
  apply «Eq».«symm»
  apply «mul_div_assoc»
  apply «le_of_le_of_eq»
  apply «div_le_div_of_nonneg_right»
  exact «Mitty_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6».«result» «m» «r» «q» «hm» «hr» «hq2»
  exact «le_of_lt» ( «mul_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ) ) 2 ) )
  apply «IsUnit».«mul_div_cancel_right»
  exact «Ne».«isUnit» ( «ne_of_gt» ( «mul_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ) ) 2 ) ) )
