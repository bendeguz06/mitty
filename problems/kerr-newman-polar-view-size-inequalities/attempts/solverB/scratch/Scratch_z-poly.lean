import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false

theorem Mitty_3e6d62a365817a0f4d47efaca2dbb172b269544f81190afcce1bdd9f421e88f3.result : ∀ m a q r : ℝ, 2 * r * (r + m) ^ 2 * ((4 * (r ^ 2 + a ^ 2) - 9 * (2 * m ^ 2 - q ^ 2)) ^ 2 - 324 * m ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2)) = (2 * m * r - q ^ 2) * (r ^ 2 * (3 * m - r) * (51 * m ^ 2 + 50 * m * r - r ^ 2) + a ^ 2 * (r + m) * (r + 9 * m) ^ 2) + (r + m) * (32 * a ^ 2 * r + 198 * m ^ 2 * r + 81 * m * q ^ 2 + 126 * m * r ^ 2 + 81 * q ^ 2 * r + 32 * r ^ 3) * (r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m) := sorry

theorem main : ∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 324 * m ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) ≤ (4 * (r ^ 2 + a ^ 2) - 9 * (2 * m ^ 2 - q ^ 2)) ^ 2 := by
  intro m a q r hm hdom h2 h3 hp
  apply «Iff».«mp» «sub_nonneg»
  apply «Iff».«mp» ( «mul_nonneg_iff_of_pos_left» ( «mul_pos» ( «mul_pos» «two_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) ) ( «pow_pos» ( «add_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) «hm» ) 2 ) ) )
  apply «Eq».«mpr» ( «congrArg» ( «LE».«le» 0 ) ( «Mitty_3e6d62a365817a0f4d47efaca2dbb172b269544f81190afcce1bdd9f421e88f3».«result» «m» «a» «q» «r» ) )
  apply «add_nonneg»
  apply «mul_nonneg»
  apply «Eq».«mpr» ( «congrArg» ( «LE».«le» 0 ) ( «Eq».«trans» ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» «a» ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «q» ) ( «Lean».«RArray».«leaf» «r» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ) ( «Eq».«refl» «true» ) ) ( «Eq».«refl» ( «HAdd».«hAdd» ( «HAdd».«hAdd» ( «HAdd».«hAdd» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ( «HPow».«hPow» «a» 2 ) ) ( «HMul».«hMul» ( «HMul».«hMul» ( «Nat».«cast» 2 ) «m» ) ( «HSub».«hSub» «r» ( «HMul».«hMul» ( «Nat».«cast» 2 ) «m» ) ) ) ) ( «HMul».«hMul» ( «Nat».«cast» 3 ) ( «HPow».«hPow» «m» 2 ) ) ) ) ) )
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  exact ( «le_of_le_of_eq» ( «Iff».«mpr» «sub_nonneg» «hdom» ) ( «Eq».«symm» ( «sub_sub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ( «HPow».«hPow» «q» 2 ) ) ) )
  exact «sq_nonneg» «a»
  exact «mul_nonneg» ( «mul_nonneg» ( «Nat».«cast_nonneg» 2 ) ( «le_of_lt» «hm» ) ) ( «Iff».«mpr» «sub_nonneg» «h2» )
  exact «mul_nonneg» ( «Nat».«cast_nonneg» 3 ) ( «sq_nonneg» «m» )
  apply «add_nonneg»
  apply «mul_nonneg» ( «mul_nonneg» ( «sq_nonneg» «r» ) ( «Iff».«mpr» «sub_nonneg» «h3» ) )
  apply «Eq».«mpr» ( «congrArg» ( «LE».«le» 0 ) ( «Eq».«trans» ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» «a» ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «q» ) ( «Lean».«RArray».«leaf» «r» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 51 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 50 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 51 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 47 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ) ) ) ( «Eq».«refl» «true» ) ) ( «Eq».«refl» ( «HAdd».«hAdd» ( «HAdd».«hAdd» ( «HMul».«hMul» ( «Nat».«cast» 51 ) ( «HPow».«hPow» «m» 2 ) ) ( «HMul».«hMul» ( «HMul».«hMul» ( «Nat».«cast» 47 ) «m» ) «r» ) ) ( «HMul».«hMul» «r» ( «HSub».«hSub» ( «HMul».«hMul» ( «Nat».«cast» 3 ) «m» ) «r» ) ) ) ) ) )
  apply «add_nonneg»
  apply «add_nonneg»
  exact «mul_nonneg» ( «Nat».«cast_nonneg» 51 ) ( «sq_nonneg» «m» )
  exact «mul_nonneg» ( «mul_nonneg» ( «Nat».«cast_nonneg» 47 ) ( «le_of_lt» «hm» ) ) ( «le_of_lt» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) )
  exact «mul_nonneg» ( «le_of_lt» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) ) ( «Iff».«mpr» «sub_nonneg» «h3» )
  apply «mul_nonneg» ( «mul_nonneg» ( «sq_nonneg» «a» ) ( «le_of_lt» ( «add_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) «hm» ) ) )
  apply «sq_nonneg»
  apply «le_of_eq»
  apply «Eq».«symm»
  apply «mul_eq_zero_of_right»
  exact «hp»
#print axioms main
