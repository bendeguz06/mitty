import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false

/-! GENERATED scratch (NOT evidence): every proposed target statement, copied verbatim from the
`*.target.json` files, with full-tactic proofs. Intermediate `t_*` lemmas are used by later ones;
the parent proof uses only the restricted step language (intro/apply/exact). -/

theorem t_quad_diff : ∀ A B C c T : ℝ, A * T ^ 2 - B * T + C = 0 → A * c ^ 2 - B * c + C = (c - T) * (A * (c + T) - B) := by
  intro A B C c T h; linear_combination h

theorem t_lin_between : ∀ A B c T : ℝ, 0 ≤ T → T ≤ c → A * c - B ≤ 0 → A * (c + c) - B ≤ 0 → A * (c + T) - B ≤ 0 := by
  intro A B c T h0 h1 hW hV
  rcases le_total 0 A with hA | hA
  · have : A * T ≤ A * c := mul_le_mul_of_nonneg_left h1 hA
    linarith
  · have : A * T ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hA h0
    linarith

theorem t_root_exclusion : ∀ A B C c T : ℝ, A * T ^ 2 - B * T + C = 0 → 0 ≤ T → T < c → A * c - B ≤ 0 → A * (c + c) - B ≤ 0 → A * c ^ 2 - B * c + C ≤ 0 := by
  intro A B C c T h h0 h1 hW hV
  rw [t_quad_diff A B C c T h]
  exact mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr h1.le) (t_lin_between A B c T h0 h1.le hW hV)

theorem t_horizon : ∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r → M < r ∧ 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 ∧ a ≤ M := by
  intro M a Q r hM ha hQ hr
  have hsq := Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)
  have hsq2 := Real.sq_sqrt (show (0:ℝ) ≤ M ^ 2 - a ^ 2 - Q ^ 2 by linarith)
  refine ⟨by linarith, ?_, ?_⟩
  · have h1 : Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r - M := by linarith
    have := mul_self_lt_mul_self hsq h1
    nlinarith
  · nlinarith [sq_nonneg Q]

theorem t_value_identity : ∀ M a Q r : ℝ, r ≠ 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * (4 * Real.pi * M) + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 4 * Real.pi ^ 2 * ((M - a) ^ 4 + 4 * M * (M - a) ^ 2 * (r - M) + (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2 + 4 * M * (r - M) ^ 3 + (r - M) ^ 4 + (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2)) / r ^ 2 := by
  intro M a Q r hr; field_simp; ring

theorem t_pcert_pos : ∀ M a Q r : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < (M - a) ^ 4 + 4 * M * (M - a) ^ 2 * (r - M) + (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2 + 4 * M * (r - M) ^ 3 + (r - M) ^ 4 + (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2) := by
  intro M a Q r hM hQ hr
  have hs : 0 < r - M := by linarith
  have : 0 ≤ (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2) := mul_nonneg (sq_nonneg _) (by linarith)
  have : 0 < (r - M) ^ 4 := by positivity
  have : 0 ≤ 4 * M * (M - a) ^ 2 * (r - M) := by positivity
  have : 0 ≤ (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2 := by positivity
  have : 0 ≤ 4 * M * (r - M) ^ 3 := by positivity
  have : 0 ≤ (M - a) ^ 4 := by positivity
  linarith

theorem t_value_pos : ∀ M a Q r : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * (4 * Real.pi * M) + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) := by
  intro M a Q r hM hQ hr
  rw [t_value_identity M a Q r (by linarith)]
  have := t_pcert_pos M a Q r hM hQ hr
  have := Real.pi_pos
  have : 0 < r := by linarith
  positivity

theorem t_w_identity : ∀ M a Q r : ℝ, r ≠ 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 = -(4 * Real.pi * ((M - a) * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (r ^ 2 - M * a + a ^ 2)) / r ^ 2) := by
  intro M a Q r hr; field_simp; ring

theorem t_w_nonneg : ∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ≤ M → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → 0 ≤ (M - a) * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (r ^ 2 - M * a + a ^ 2) := by
  intro M a Q r hM ha haM hr hD
  have : 0 ≤ r ^ 2 - M * a + a ^ 2 := by nlinarith
  have := mul_nonneg ha this
  have := mul_nonneg (sub_nonneg.mpr haM) hD.le
  linarith

theorem t_endpoint_w : ∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ≤ M → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 ≤ 0 := by
  intro M a Q r hM ha haM hr hD
  rw [t_w_identity M a Q r (by linarith), neg_nonpos]
  have := t_w_nonneg M a Q r hM ha haM hr hD
  have := Real.pi_pos
  positivity

theorem t_v_identity : ∀ M a Q r : ℝ, r ≠ 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M + 4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 = -(4 * Real.pi * (2 * M * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (2 * M * r - 2 * M * a - Q ^ 2)) / r ^ 2) := by
  intro M a Q r hr; field_simp; ring

theorem t_v_nonneg : ∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → 0 ≤ 2 * M * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (2 * M * r - 2 * M * a - Q ^ 2) := by
  intro M a Q r hM ha hQ hr hD
  have h1 : 0 ≤ 2 * M * r - 2 * M * a - Q ^ 2 := by nlinarith [sq_nonneg (M - a)]
  have := mul_nonneg ha h1
  have : 0 ≤ 2 * M * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) := by positivity
  linarith

theorem t_endpoint_v : ∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (4 * Real.pi * M + 4 * Real.pi * M) - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 ≤ 0 := by
  intro M a Q r hM ha hQ hr hD
  rw [t_v_identity M a Q r (by linarith), neg_nonpos]
  have := t_v_nonneg M a Q r hM ha hQ hr hD
  have := Real.pi_pos
  positivity

theorem t_parent : ∀ M a Q : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r → ∀ T : ℝ, 0 < T → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 → T ≥ 4 * Real.pi * M := by
  intro M a Q hM ha hQ r hr T hT hroot
  apply le_of_not_gt
  intro hlt
  apply not_le_of_gt (t_value_pos M a Q r hM hQ (And.left (t_horizon M a Q r hM ha hQ hr)))
  apply t_root_exclusion
  exact hroot
  exact le_of_lt hT
  exact hlt
  exact t_endpoint_w M a Q r hM ha (And.right (And.right (t_horizon M a Q r hM ha hQ hr))) (And.left (t_horizon M a Q r hM ha hQ hr)) (And.left (And.right (t_horizon M a Q r hM ha hQ hr)))
  exact t_endpoint_v M a Q r hM ha hQ (And.left (t_horizon M a Q r hM ha hQ hr)) (And.left (And.right (t_horizon M a Q r hM ha hQ hr)))

#print axioms t_parent
#print axioms t_root_exclusion
#print axioms t_horizon
