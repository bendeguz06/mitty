import Mathlib

theorem lambda_rewrite : ∀ m r0 q : ℝ, (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) = (r0 - m) ^ 2 * (4 * (m * r0 - q ^ 2) - m * r0) / ((m * r0 - q ^ 2) * (r0 ^ 2 + m * r0 + 2 * (m * r0 - q ^ 2)) ^ 2) := by
  intro m r0 q
  sorry

theorem horizon_ge_mass : ∀ m a q : ℝ, m ≤ m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) := by
  intro m a q; exact le_add_of_nonneg_right (Real.sqrt_nonneg _)

theorem sharp_identity : ∀ m r Q : ℝ, 840 * m ^ 3 * (4 * ((m * r - Q) * (r ^ 2 + m * r + 2 * (m * r - Q)) ^ 2) - 27 * (4 * m ^ 2 - 2 * Q) * ((r - m) ^ 2 * (4 * (m * r - Q) - m * r))) = 21 * Q ^ 2 * ((r - m) * (640 * m ^ 4 + 160 * (r - m) ^ 4 + m * (r - m) * ((40 * (r - m) - 23 * m) ^ 2 + 4831 * m ^ 2))) + 3360 * (m ^ 2 - Q) ^ 2 * (((r - m) + m) * ((r - m) - 2 * m) ^ 2 * ((r - m) ^ 2 + 14 * m * (r - m) + 4 * m ^ 2)) + 10 * (m ^ 2 - Q) * Q * ((r - m) * (12096 * m ^ 4 + 672 * (r - m) ^ 4 + m * (r - m) * ((84 * (r - m) - 99 * m) ^ 2 + 15567 * m ^ 2))) + 13440 * m ^ 3 * (m ^ 2 - Q) * Q ^ 2 := by
  intro m r Q; ring

theorem sharp_sqrt_id : ∀ m a q : ℝ, (2 * m ^ 2 - q ^ 2) ^ 2 - (2 * m) ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) = (q ^ 2) ^ 2 + (2 * m * a) ^ 2 := by
  intro m a q; ring

theorem sharp_entropy_id : ∀ m a q w : ℝ, (m + w) ^ 2 + a ^ 2 - (4 * m ^ 2 - 2 * q ^ 2) = 2 * m * (w - m) + q ^ 2 + (w ^ 2 - (m ^ 2 - a ^ 2 - q ^ 2)) := by
  intro m a q w; ring

theorem sharp_nonneg : ∀ m x Q : ℝ, 0 < m → 0 ≤ x → 0 ≤ Q → Q ≤ m ^ 2 → 0 ≤ 21 * Q ^ 2 * (x * (640 * m ^ 4 + 160 * x ^ 4 + m * x * ((40 * x - 23 * m) ^ 2 + 4831 * m ^ 2))) + 3360 * (m ^ 2 - Q) ^ 2 * ((x + m) * (x - 2 * m) ^ 2 * (x ^ 2 + 14 * m * x + 4 * m ^ 2)) + 10 * (m ^ 2 - Q) * Q * (x * (12096 * m ^ 4 + 672 * x ^ 4 + m * x * ((84 * x - 99 * m) ^ 2 + 15567 * m ^ 2))) + 13440 * m ^ 3 * (m ^ 2 - Q) * Q ^ 2 := by
  intro m x Q hm hx hQ hQm; have h1 : 0 ≤ m ^ 2 - Q := by linarith
  positivity

theorem sharp_poly : ∀ m r q : ℝ, 0 < m → m ≤ r → q ^ 2 ≤ m ^ 2 → 27 * (4 * m ^ 2 - 2 * q ^ 2) * ((r - m) ^ 2 * (4 * (m * r - q ^ 2) - m * r)) ≤ 4 * ((m * r - q ^ 2) * (r ^ 2 + m * r + 2 * (m * r - q ^ 2)) ^ 2) := by
  intro m r q hm hr hq
  have h := sharp_identity m r (q ^ 2)
  have hn := sharp_nonneg m (r - m) (q ^ 2) hm (by linarith) (sq_nonneg q) hq
  rw [← h] at hn
  have hp : 0 < 840 * m ^ 3 := by positivity
  have := (mul_nonneg_iff_of_pos_left hp).mp hn
  linarith

theorem sharp_lambda_bound : ∀ m r q : ℝ, 0 < m → m ≤ r → q ^ 2 < m * r → q ^ 2 ≤ m ^ 2 → 27 * (4 * m ^ 2 - 2 * q ^ 2) * ((r - m) ^ 2 * (4 * (m * r - q ^ 2) - m * r) / ((m * r - q ^ 2) * (r ^ 2 + m * r + 2 * (m * r - q ^ 2)) ^ 2)) ≤ 4 := by
  intro m r q hm hr hq hq2
  have hP : 0 < m * r - q ^ 2 := by linarith
  have hD : 0 < (m * r - q ^ 2) * (r ^ 2 + m * r + 2 * (m * r - q ^ 2)) ^ 2 := by
    apply mul_pos hP; apply pow_pos; nlinarith
  rw [← mul_div_assoc, div_le_iff₀ hD]
  exact sharp_poly m r q hm hr hq2

theorem sharp_sqrt_bound : ∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m * Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) ≤ 2 * m ^ 2 - q ^ 2 := by
  intro m a q hm h
  have hD : 0 ≤ m ^ 2 - a ^ 2 - q ^ 2 := by linarith
  have hs := Real.sq_sqrt hD
  have hw := Real.sqrt_nonneg (m ^ 2 - a ^ 2 - q ^ 2)
  have hR : 0 ≤ 2 * m ^ 2 - q ^ 2 := by nlinarith [sq_nonneg a]
  have hi := sharp_sqrt_id m a q
  by_contra hc
  push_neg at hc
  have := mul_self_lt_mul_self hR hc
  nlinarith [sq_nonneg (q^2), sq_nonneg (2*m*a)]

theorem sharp_entropy : ∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → (m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2 ≤ 4 * m ^ 2 - 2 * q ^ 2 := by
  intro m a q hm h
  have hD : 0 ≤ m ^ 2 - a ^ 2 - q ^ 2 := by linarith
  have hs := Real.sq_sqrt hD
  have hi := sharp_entropy_id m a q (Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2))
  have hb := sharp_sqrt_bound m a q hm h
  nlinarith

theorem sharp_combine : ∀ L S B : ℝ, 0 ≤ S → S ≤ B → 27 * B * L ≤ 4 → 27 * S * L ≤ 4 := by
  intro L S B hS hSB h
  rcases le_total 0 L with hL | hL
  · nlinarith
  · nlinarith

theorem sharp_pi : ∀ L S : ℝ, 0 < S → 27 * S * L ≤ 4 → L ≤ 4 * Real.pi / (27 * (Real.pi * S)) := by
  intro L S hS h
  have hpi := Real.pi_pos
  rw [show 4 * Real.pi / (27 * (Real.pi * S)) = 4 / (27 * S) by field_simp]
  rw [le_div_iff₀ (by positivity)]
  linarith

theorem sharp_parent : ∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → r0 ^ 2 - 3 * m * r0 + 2 * q ^ 2 - 2 * |a| * Real.sqrt (m * r0 - q ^ 2) = 0 → (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) ≤ 4 * Real.pi / (27 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))) := by
  intro m a q r0 hm h hr hring
  apply Eq.trans_le (lambda_rewrite m r0 q)
  apply sharp_pi
  exact add_pos_of_pos_of_nonneg (pow_pos (lt_of_lt_of_le hm (horizon_ge_mass m a q)) 2) (sq_nonneg a)
  apply sharp_combine _ _ (4 * m ^ 2 - 2 * q ^ 2)
  exact le_of_lt (add_pos_of_pos_of_nonneg (pow_pos (lt_of_lt_of_le hm (horizon_ge_mass m a q)) 2) (sq_nonneg a))
  exact sharp_entropy m a q hm h
  apply sharp_lambda_bound m r0 q hm
  exact le_of_lt (lt_of_le_of_lt (horizon_ge_mass m a q) hr)
  exact lt_of_le_of_lt (le_trans (le_add_of_nonneg_left (sq_nonneg a)) h) (lt_of_eq_of_lt (pow_two m) (mul_lt_mul_of_pos_left (lt_of_le_of_lt (horizon_ge_mass m a q) hr) hm))
  exact le_trans (le_add_of_nonneg_left (sq_nonneg a)) h
