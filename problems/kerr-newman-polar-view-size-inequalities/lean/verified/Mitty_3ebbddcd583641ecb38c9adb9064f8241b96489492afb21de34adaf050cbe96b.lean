import Target_3ebbddcd583641ecb38c9adb9064f8241b96489492afb21de34adaf050cbe96b
import Mitty_fa26a0cd92391bab220119ac24bce01568cd68ac4a6c6a4d7f3c7a654c07f0c7
set_option autoImplicit false
theorem Mitty_3ebbddcd583641ecb38c9adb9064f8241b96489492afb21de34adaf050cbe96b.result : Target_3ebbddcd583641ecb38c9adb9064f8241b96489492afb21de34adaf050cbe96b.goal := by
  intro m a q hm hdom
  exact «le_of_eq_of_le» ( «Mitty_fa26a0cd92391bab220119ac24bce01568cd68ac4a6c6a4d7f3c7a654c07f0c7».«result» «m» «a» «q» ) ( «Iff».«mpr» «neg_nonpos» ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «add_nonneg» ( «mul_nonneg» «zero_le_four» ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «hdom» ) ) ) ( «sq_nonneg» «a» ) ) ) )
