import Target_98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87
import Mitty_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7
import Mitty_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f
import Mitty_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709
import Mitty_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf
import Mitty_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b
set_option autoImplicit false
theorem Mitty_98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87.result : Target_98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87.goal := by
  intro m a q r0 hm h hr hring
  apply «Eq».«trans_le» ( «Mitty_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7».«result» «m» «r0» «q» )
  apply «Mitty_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f».«result»
  exact «add_pos_of_pos_of_nonneg» ( «pow_pos» ( «lt_of_lt_of_le» «hm» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) 2 ) ( «sq_nonneg» «a» )
  apply «Mitty_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709».«result»
  exact «le_of_lt» ( «add_pos_of_pos_of_nonneg» ( «pow_pos» ( «lt_of_lt_of_le» «hm» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) 2 ) ( «sq_nonneg» «a» ) )
  exact «Mitty_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf».«result» «m» «a» «q» «hm» «h»
  apply «Mitty_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b».«result» «m» «r0» «q» «hm»
  exact «le_of_lt» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» )
  exact «lt_of_le_of_lt» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h» ) ( «lt_of_eq_of_lt» ( «pow_two» «m» ) ( «mul_lt_mul_of_pos_left» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» ) «hm» ) )
  exact «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h»
