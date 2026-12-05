import Target_f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1
import Mitty_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7
import Mitty_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc
import Mitty_6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133
set_option autoImplicit false
theorem Mitty_f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1.result : Target_f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1.goal := by
  intro m a q r0 hm h hr hring
  apply «Eq».«trans_le» ( «Mitty_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7».«result» «m» «r0» «q» )
  apply «le_trans»
  apply «Mitty_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc».«result»
  exact «hm»
  exact «le_of_lt» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» )
  apply «Iff».«mpr» «sub_pos»
  apply «lt_of_le_of_lt» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h» )
  apply «lt_of_eq_of_lt» ( «pow_two» «m» )
  exact «mul_lt_mul_of_pos_left» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» ) «hm»
  exact «Mitty_6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133».«result» «m» «a» «q» «hm» «h»
