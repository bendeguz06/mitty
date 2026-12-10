import Target_f43d8b29db79cdee6f40c65710d6bad814d57b2477fcc6e832b9ae6b162d49fb
import Mitty_2edde96ea7b7d8653a33ca2956c2a33c07c7037d00445b16236a1c630bf89862
set_option autoImplicit false
theorem Mitty_f43d8b29db79cdee6f40c65710d6bad814d57b2477fcc6e832b9ae6b162d49fb.result : Target_f43d8b29db79cdee6f40c65710d6bad814d57b2477fcc6e832b9ae6b162d49fb.goal := by
  intro m a q r hm h2 hp
  apply «le_of_not_gt»
  intro h
  exact «not_le_of_gt» ( «add_neg_of_neg_of_nonpos» ( «mul_neg_of_pos_of_neg» ( «pow_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) 2 ) ( «Iff».«mpr» «sub_neg» «h» ) ) ( «le_of_eq» «hp» ) ) ( «le_of_le_of_eq» ( «add_nonneg» ( «mul_nonneg» ( «add_nonneg» ( «sq_nonneg» «a» ) ( «mul_nonneg» «zero_le_two» ( «sq_nonneg» «q» ) ) ) ( «le_trans» ( «le_of_lt» ( «mul_pos» «two_pos» «hm» ) ) «h2» ) ) ( «mul_nonneg» ( «sq_nonneg» «a» ) ( «le_of_lt» «hm» ) ) ) ( «Eq».«symm» ( «Mitty_2edde96ea7b7d8653a33ca2956c2a33c07c7037d00445b16236a1c630bf89862».«result» «m» «a» «q» «r» ) ) )
