import Mathlib
-- SCRATCH ONLY (full tactics). Not verification evidence.

theorem core_identity : ∀ m r t : ℝ, t * (r ^ 2 + m * r + 2 * t) ^ 2 - 16 * m ^ 2 * ((r - m) ^ 2 * (4 * t - m * r)) = t * (r - m) ^ 4 + 6 * m * t * (r - m) * ((r - m) - m) ^ 2 + 6 * m ^ 3 * t * (r - m) + (r - m) ^ 2 * (2 * t - 4 * m ^ 2) ^ 2 + m ^ 2 * t * (r - m) ^ 2 + m * (r - m) * (4 * m * (r - m) - 3 * t) ^ 2 + 3 * m * (r - m) * t ^ 2 + 4 * m ^ 4 * t + 8 * m ^ 2 * t ^ 2 + 4 * t ^ 3 := by
  intro m r t; ring

theorem core_nonneg : ∀ m x t : ℝ, 0 < m → 0 ≤ x → 0 < t → 0 ≤ t * x ^ 4 + 6 * m * t * x * (x - m) ^ 2 + 6 * m ^ 3 * t * x + x ^ 2 * (2 * t - 4 * m ^ 2) ^ 2 + m ^ 2 * t * x ^ 2 + m * x * (4 * m * x - 3 * t) ^ 2 + 3 * m * x * t ^ 2 + 4 * m ^ 4 * t + 8 * m ^ 2 * t ^ 2 + 4 * t ^ 3 := by
  intro m x t hm hx ht; positivity

theorem core_ineq : ∀ m r t : ℝ, 0 < m → m ≤ r → 0 < t → 16 * m ^ 2 * ((r - m) ^ 2 * (4 * t - m * r)) ≤ t * (r ^ 2 + m * r + 2 * t) ^ 2 := by
  intro m r t hm hr ht
  have h := core_nonneg m (r - m) t hm (by linarith) ht
  have e := core_identity m r t
  linarith

theorem lambda_rewrite : ∀ m r0 q : ℝ, (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) = (r0 - m) ^ 2 * (4 * (m * r0 - q ^ 2) - m * r0) / ((m * r0 - q ^ 2) * (r0 ^ 2 + m * r0 + 2 * (m * r0 - q ^ 2)) ^ 2) := by
  intro m r0 q
  rw [← neg_div_neg_eq]; congr 1 <;> ring

theorem mass_bound : ∀ m r t : ℝ, 0 < m → m ≤ r → 0 < t → (r - m) ^ 2 * (4 * t - m * r) / (t * (r ^ 2 + m * r + 2 * t) ^ 2) ≤ 1 / (16 * m ^ 2) := by
  intro m r t hm hr ht
  have hD : 0 < t * (r ^ 2 + m * r + 2 * t) ^ 2 := by
    apply mul_pos ht; apply pow_pos; nlinarith
  rw [div_le_div_iff₀ hD (by positivity)]
  have := core_ineq m r t hm hr ht; linarith

theorem horizon_ge_mass : ∀ m a q : ℝ, m ≤ m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) := by
  intro m a q; have := Real.sqrt_nonneg (m ^ 2 - a ^ 2 - q ^ 2); linarith

theorem entropy_mass : ∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 1 / (16 * m ^ 2) ≤ Real.pi / (4 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))) := by
  intro m a q hm h
  have hs := Real.sqrt_nonneg (m ^ 2 - a ^ 2 - q ^ 2)
  have hs2 := Real.sq_sqrt (show 0 ≤ m ^ 2 - a ^ 2 - q ^ 2 by linarith)
  have hsm : Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) ≤ m := by nlinarith
  have hS : 0 < (m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2 := by positivity
  rw [show Real.pi / (4 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))) = 1 / (4 * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)) by field_simp]
  apply one_div_le_one_div_of_le (by positivity)
  nlinarith

theorem parent : ∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → r0 ^ 2 - 3 * m * r0 + 2 * q ^ 2 - 2 * |a| * Real.sqrt (m * r0 - q ^ 2) = 0 → (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) ≤ Real.pi / (4 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))) := by
  intro m a q r0 hm h hr _
  have h1 := horizon_ge_mass m a q
  have hq : q ^ 2 ≤ m ^ 2 := by nlinarith [sq_nonneg a]
  have ht : 0 < m * r0 - q ^ 2 := by nlinarith
  rw [lambda_rewrite]
  exact le_trans (mass_bound m r0 _ hm (by linarith) ht) (entropy_mass m a q hm h)

-- Denominators nonzero on the domain (documentation).
theorem denoms : ∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → q ^ 2 - m * r0 < 0 ∧ 0 < r0 * (3 * m + r0) - 2 * q ^ 2 := by
  intro m a q r0 hm h hr
  have h1 := horizon_ge_mass m a q
  have hq : q ^ 2 ≤ m ^ 2 := by nlinarith [sq_nonneg a]
  constructor <;> nlinarith

-- Sharp version via computer certificate is NOT proved here (draft only); statement elaborates:
example : Prop := ∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → r0 ^ 2 - 3 * m * r0 + 2 * q ^ 2 - 2 * |a| * Real.sqrt (m * r0 - q ^ 2) = 0 → (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) ≤ 4 * Real.pi / (27 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)))

#print axioms parent
