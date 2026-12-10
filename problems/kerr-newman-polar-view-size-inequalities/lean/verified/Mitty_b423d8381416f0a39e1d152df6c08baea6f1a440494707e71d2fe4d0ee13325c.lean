import Target_b423d8381416f0a39e1d152df6c08baea6f1a440494707e71d2fe4d0ee13325c
import Mitty_85d961fecc2f26bdf65dd011d65b2d07c5b6f092a1c6dd17d63f6e7e4dfb9019
import Mitty_174693f96cbf7b4066d6212328707d9e7c75fc366a9ae894bf040a96ed8f16a4
import Mitty_811c990da631e7658c5ff548be1c1ab3ba3773126efbbfe52f47655c8f17cb30
set_option autoImplicit false
theorem Mitty_b423d8381416f0a39e1d152df6c08baea6f1a440494707e71d2fe4d0ee13325c.result : Target_b423d8381416f0a39e1d152df6c08baea6f1a440494707e71d2fe4d0ee13325c.goal := by
  intro m a q r hm hdom h2 h3 hp
  exact «Mitty_85d961fecc2f26bdf65dd011d65b2d07c5b6f092a1c6dd17d63f6e7e4dfb9019».«result» «m» ( «Sub».«sub» ( «Sub».«sub» ( «Mul».«mul» ( «Mul».«mul» 6 «m» ) ( «Monoid».«npow» 2 «r» ) ) ( «Mul».«mul» ( «Mul».«mul» 4 ( «Monoid».«npow» 2 «q» ) ) «r» ) ) ( «Mul».«mul» ( «Mul».«mul» 2 ( «Monoid».«npow» 2 «a» ) ) «m» ) ) ( «Sub».«sub» «r» «m» ) «hm» ( «Iff».«mpr» «sub_pos» ( «lt_of_lt_of_le» ( «lt_two_mul_self» «hm» ) «h2» ) ) ( «lt_of_lt_of_le» ( «mul_pos» ( «mul_pos» «three_pos» ( «add_pos_of_pos_of_nonneg» ( «pow_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) 2 ) ( «sq_nonneg» «a» ) ) ) ( «Iff».«mpr» «sub_pos» ( «lt_of_lt_of_le» ( «lt_two_mul_self» «hm» ) «h2» ) ) ) ( «Mitty_811c990da631e7658c5ff548be1c1ab3ba3773126efbbfe52f47655c8f17cb30».«result» «m» «a» «q» «r» «hm» «hdom» «h2» «h3» «hp» ) ) ( «Mitty_174693f96cbf7b4066d6212328707d9e7c75fc366a9ae894bf040a96ed8f16a4».«result» «m» «a» «q» «r» «hm» «hdom» «h2» «h3» «hp» )
