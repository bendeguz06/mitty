import Target_55636b0d8abd4afef1ba457072b00ccf0d0cf09e577bf606229682325b6e9e27
import Mitty_fb3fcb97c5339b2d5e09369aeb21d9aac624fa50c571543179db36a02f3e3672
import Mitty_811c990da631e7658c5ff548be1c1ab3ba3773126efbbfe52f47655c8f17cb30
set_option autoImplicit false
theorem Mitty_55636b0d8abd4afef1ba457072b00ccf0d0cf09e577bf606229682325b6e9e27.result : Target_55636b0d8abd4afef1ba457072b00ccf0d0cf09e577bf606229682325b6e9e27.goal := by
  intro m a q r hm hdom h2 h3 hp
  exact «Mitty_fb3fcb97c5339b2d5e09369aeb21d9aac624fa50c571543179db36a02f3e3672».«result» ( «Sub».«sub» ( «Sub».«sub» ( «Mul».«mul» ( «Mul».«mul» 6 «m» ) ( «Monoid».«npow» 2 «r» ) ) ( «Mul».«mul» ( «Mul».«mul» 4 ( «Monoid».«npow» 2 «q» ) ) «r» ) ) ( «Mul».«mul» ( «Mul».«mul» 2 ( «Monoid».«npow» 2 «a» ) ) «m» ) ) ( «Add».«add» ( «Monoid».«npow» 2 «r» ) ( «Monoid».«npow» 2 «a» ) ) ( «Sub».«sub» «r» «m» ) ( «Iff».«mpr» «sub_pos» ( «lt_of_lt_of_le» ( «lt_two_mul_self» «hm» ) «h2» ) ) ( «add_pos_of_pos_of_nonneg» ( «pow_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) 2 ) ( «sq_nonneg» «a» ) ) ( «Mitty_811c990da631e7658c5ff548be1c1ab3ba3773126efbbfe52f47655c8f17cb30».«result» «m» «a» «q» «r» «hm» «hdom» «h2» «h3» «hp» )
