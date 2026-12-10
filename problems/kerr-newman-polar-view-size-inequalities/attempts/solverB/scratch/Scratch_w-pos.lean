import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false

theorem Mitty_644a820fe28e8ccb73e48e3b8ddaef2f3c881489b39b9b759a5c02834f8ec16a.result : ∀ m a q r : ℝ, (r + m) * (4 * (r ^ 2 + a ^ 2) - 9 * (2 * m ^ 2 - q ^ 2)) = 2 * m * (8 * r ^ 2 - 9 * m * r - 9 * m ^ 2) + q ^ 2 * (r + 9 * m) + 4 * (r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m) := sorry

theorem main : ∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 0 ≤ 4 * (r ^ 2 + a ^ 2) - 9 * (2 * m ^ 2 - q ^ 2) := by
  intro m a q r hm hdom h2 h3 hp
  apply «Iff».«mp» ( «mul_nonneg_iff_of_pos_left» ( «add_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) «hm» ) )
  apply «Eq».«mpr» ( «congrArg» ( «LE».«le» 0 ) ( «Mitty_644a820fe28e8ccb73e48e3b8ddaef2f3c881489b39b9b759a5c02834f8ec16a».«result» «m» «a» «q» «r» ) )
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg» ( «le_of_lt» ( «mul_pos» «two_pos» «hm» ) )
  apply «Eq».«mpr» ( «congrArg» ( «LE».«le» 0 ) ( «Eq».«trans» ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» «a» ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «q» ) ( «Lean».«RArray».«leaf» «r» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 8 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 9 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 9 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 8 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 23 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 5 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ) ( «Eq».«refl» «true» ) ) ( «Eq».«refl» ( «HAdd».«hAdd» ( «HAdd».«hAdd» ( «HMul».«hMul» ( «Nat».«cast» 8 ) ( «HPow».«hPow» ( «HSub».«hSub» «r» ( «HMul».«hMul» ( «Nat».«cast» 2 ) «m» ) ) 2 ) ) ( «HMul».«hMul» ( «HMul».«hMul» ( «Nat».«cast» 23 ) «m» ) ( «HSub».«hSub» «r» ( «HMul».«hMul» ( «Nat».«cast» 2 ) «m» ) ) ) ) ( «HMul».«hMul» ( «Nat».«cast» 5 ) ( «HPow».«hPow» «m» 2 ) ) ) ) ) )
  apply «add_nonneg»
  apply «add_nonneg»
  exact «mul_nonneg» ( «Nat».«cast_nonneg» 8 ) ( «sq_nonneg» ( «HSub».«hSub» «r» ( «HMul».«hMul» ( «Nat».«cast» 2 ) «m» ) ) )
  exact «mul_nonneg» ( «mul_nonneg» ( «Nat».«cast_nonneg» 23 ) ( «le_of_lt» «hm» ) ) ( «Iff».«mpr» «sub_nonneg» «h2» )
  exact «mul_nonneg» ( «Nat».«cast_nonneg» 5 ) ( «sq_nonneg» «m» )
  exact «mul_nonneg» ( «sq_nonneg» «q» ) ( «le_of_lt» ( «add_pos» ( «lt_of_lt_of_le» ( «mul_pos» «two_pos» «hm» ) «h2» ) ( «mul_pos» «Nat».«ofNat_pos» «hm» ) ) )
  apply «le_of_eq»
  apply «Eq».«symm»
  exact «mul_eq_zero_of_right» 4 «hp»
#print axioms main
