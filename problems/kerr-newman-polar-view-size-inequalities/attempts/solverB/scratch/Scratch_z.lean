import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false

theorem Mitty_02ab009d42107d0c181492c4cff16c644d87804de21ee0885a8f4349998fed33.result : ∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 324 * m ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) ≤ (4 * (r ^ 2 + a ^ 2) - 9 * (2 * m ^ 2 - q ^ 2)) ^ 2 := sorry

theorem Mitty_553dc75f303db7db4743a2a31055335e7c439f18b58248cb9874f3e0f25fa815.result : ∀ U V : ℝ, 0 < U → 9 * U ≤ 4 * V → 2 * Real.sqrt V / (3 * Real.sqrt U) ≥ 1 := sorry

theorem Mitty_759c0e9dc76fb8220ae785dd6552b61dd10a2659e3548d4faea9ab67162a1b02.result : ∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 0 ≤ 4 * (r ^ 2 + a ^ 2) - 9 * (2 * m ^ 2 - q ^ 2) := sorry

theorem Mitty_df77c2435007bdf0ff02cdae1f5d168b25c629045b973d50d0d8d02d6d6b4c20.result : ∀ m a q B : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 0 ≤ 4 * B - 9 * (2 * m ^ 2 - q ^ 2) → 324 * m ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) ≤ (4 * B - 9 * (2 * m ^ 2 - q ^ 2)) ^ 2 → 9 * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2) ≤ 4 * B := sorry

theorem main : ∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m ≤ r → r ≤ 3 * m → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → 2 * Real.sqrt (r ^ 2 + a ^ 2) / (3 * Real.sqrt ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)) ≥ 1 := by
  intro m a q r hm hdom h2 h3 hp
  apply «Mitty_553dc75f303db7db4743a2a31055335e7c439f18b58248cb9874f3e0f25fa815».«result»
  apply «add_pos_of_pos_of_nonneg»
  apply «pow_pos»
  apply «add_pos_of_pos_of_nonneg» «hm»
  apply «Real».«sqrt_nonneg»
  apply «sq_nonneg»
  apply «Mitty_df77c2435007bdf0ff02cdae1f5d168b25c629045b973d50d0d8d02d6d6b4c20».«result» «m» «a» «q»
  exact «hm»
  exact «hdom»
  exact «Mitty_759c0e9dc76fb8220ae785dd6552b61dd10a2659e3548d4faea9ab67162a1b02».«result» «m» «a» «q» «r» «hm» «hdom» «h2» «h3» «hp»
  exact «Mitty_02ab009d42107d0c181492c4cff16c644d87804de21ee0885a8f4349998fed33».«result» «m» «a» «q» «r» «hm» «hdom» «h2» «h3» «hp»
#print axioms main
