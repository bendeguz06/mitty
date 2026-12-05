import Target_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6
import Mitty_a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182
import Mitty_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4
set_option autoImplicit false
theorem Mitty_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6.result : Target_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6.goal := by
  intro m r q hm hr hq
  apply «Iff».«mp» «sub_nonneg»
  apply «nonneg_of_mul_nonneg_right»
  apply «Eq».«trans_ge»
  exact «Eq».«symm» ( «Mitty_a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182».«result» «m» «r» ( «HPow».«hPow» «q» 2 ) )
  exact «Mitty_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4».«result» «m» ( «HSub».«hSub» «r» «m» ) ( «HPow».«hPow» «q» 2 ) «hm» ( «Iff».«mpr» «sub_nonneg» «hr» ) ( «sq_nonneg» «q» ) «hq»
  exact «mul_pos» «Nat».«ofNat_pos» ( «pow_pos» «hm» 3 )
