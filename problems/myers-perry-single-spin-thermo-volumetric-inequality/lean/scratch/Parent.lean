import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false

/-- Sanity check only (full tactics, NOT official evidence): the proposed parent target
statement (negation of the paper's single-spin claim) is well-typed and true. -/
theorem parent_scratch : ∃ D : ℕ, 6 ≤ D ∧ ∃ r a : ℝ, 0 < r ∧ 0 < (((D:ℝ) - 3) * r ^ 2 + ((D:ℝ) - 5) * a ^ 2) / (4 * Real.pi * r * (r ^ 2 + a ^ 2)) ∧ ∀ 𝒜 : ℝ, 0 < 𝒜 → 0 < 𝒜 * ((D:ℝ) - 2) / (16 * Real.pi) * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 5) ∧ ¬ ((16 * Real.pi * (𝒜 * ((D:ℝ) - 2) / (16 * Real.pi) * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 5)) / (((D:ℝ) - 2) * 𝒜)) ^ (1 / ((D:ℝ) - 3)) ≥ (((D:ℝ) - 1) * ((𝒜 * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 4)) * r / ((D:ℝ) - 1) * (1 + a ^ 2 / (((D:ℝ) - 2) * r ^ 2))) / 𝒜) ^ (1 / ((D:ℝ) - 1))) := by
  refine ⟨6, le_refl 6, 1, 10, one_pos, ?_, ?_⟩
  · have := Real.pi_pos
    positivity
  intro A hA
  have hpi := Real.pi_pos
  push_cast
  constructor
  · norm_num; positivity
  · have hL : 16 * Real.pi * (A * ((6:ℝ) - 2) / (16 * Real.pi) * ((1:ℝ) ^ 2 + 10 ^ 2) * (1:ℝ) ^ ((6:ℝ) - 5)) / (((6:ℝ) - 2) * A) = 101 := by
      rw [Real.one_rpow]; field_simp; ring
    have hR : ((6:ℝ) - 1) * ((A * ((1:ℝ) ^ 2 + 10 ^ 2) * (1:ℝ) ^ ((6:ℝ) - 4)) * 1 / ((6:ℝ) - 1) * (1 + (10:ℝ) ^ 2 / (((6:ℝ) - 2) * 1 ^ 2))) / A = 2626 := by
      rw [Real.one_rpow]; field_simp; ring
    rw [hL, hR, not_le]
    have e3 : (1:ℝ) / ((6:ℝ) - 3) = ((3:ℕ):ℝ)⁻¹ := by norm_num
    have e5 : (1:ℝ) / ((6:ℝ) - 1) = ((5:ℕ):ℝ)⁻¹ := by norm_num
    rw [e3, e5]
    apply lt_of_pow_lt_pow_left₀ 15 (by positivity)
    rw [show (15:ℕ) = 3 * 5 from rfl, pow_mul, pow_mul', Real.rpow_inv_natCast_pow (by norm_num) (by norm_num),
      Real.rpow_inv_natCast_pow (by norm_num) (by norm_num)]
    norm_num

#print axioms parent_scratch
