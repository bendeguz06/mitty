import Mathlib.Analysis.SpecialFunctions.Pow.Real

theorem amgm3 (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    0 ≤ (x + y + z) ^ 3 - 27 * x * y * z := by
  have e : (x + y + z) ^ 3 - 27 * x * y * z
      = (x + y + z) * ((x - y) ^ 2 + (y - z) ^ 2 + (z - x) ^ 2) / 2
        + 3 * (x * (y - z) ^ 2 + y * (z - x) ^ 2 + z * (x - y) ^ 2) := by ring
  rw [e]; positivity

set_option maxHeartbeats 0 in
theorem core_poly_general (rp a b q g : ℝ) (ha : a ^ 2 * g ^ 2 ≤ 1) (hb : b ^ 2 * g ^ 2 ≤ 1) :
    0 ≤ (((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (3 * rp ^ 2 + (a ^ 2 + b ^ 2) * (1 - 2 * g ^ 2 * rp ^ 2) + a ^ 2 * b ^ 2 * g ^ 2 * (g ^ 2 * rp ^ 2 - 2)) - 2 * a * b * q * (-2 * rp ^ 2 + (a ^ 2 + b ^ 2) * (g ^ 2 * rp ^ 2 - 1) + 2 * a ^ 2 * b ^ 2 * g ^ 2) + q ^ 2 * (a ^ 2 + b ^ 2 - 2 * a ^ 2 * b ^ 2 * g ^ 2)) ^ 3 - 27 * rp ^ 2 * ((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q) ^ 4 * (1 - a ^ 2 * g ^ 2) ^ 2 * (1 - b ^ 2 * g ^ 2) ^ 2) := by
  have hXa : 0 ≤ 1 - a ^ 2 * g ^ 2 := by linarith
  have hXb : 0 ≤ 1 - b ^ 2 * g ^ 2 := by linarith
  have h1 : 0 ≤ (1 - b ^ 2 * g ^ 2) * (rp ^ 2 * (rp ^ 2 + a ^ 2) ^ 2 + (b * (rp ^ 2 + a ^ 2) + a * q) ^ 2) :=
    mul_nonneg hXb (by positivity)
  have h2 : 0 ≤ (1 - a ^ 2 * g ^ 2) * (rp ^ 2 * (rp ^ 2 + b ^ 2) ^ 2 + (a * (rp ^ 2 + b ^ 2) + b * q) ^ 2) :=
    mul_nonneg hXa (by positivity)
  have h3 : 0 ≤ rp ^ 2 * (rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * ((1 - a ^ 2 * g ^ 2) * (1 - b ^ 2 * g ^ 2)) :=
    mul_nonneg (by positivity) (mul_nonneg hXa hXb)
  have hA := amgm3 _ _ _ h1 h2 h3
  have hD : 0 ≤ 27 * rp ^ 2 * (1 - a ^ 2 * g ^ 2) ^ 2 * (1 - b ^ 2 * g ^ 2) ^ 2 *
      (q ^ 2 * (rp ^ 2 * (a ^ 2 + b ^ 2) * ((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q) ^ 2
        + rp ^ 4 * a ^ 2 * b ^ 2 * q ^ 2)) := by positivity
  have key : (((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (3 * rp ^ 2 + (a ^ 2 + b ^ 2) * (1 - 2 * g ^ 2 * rp ^ 2) + a ^ 2 * b ^ 2 * g ^ 2 * (g ^ 2 * rp ^ 2 - 2)) - 2 * a * b * q * (-2 * rp ^ 2 + (a ^ 2 + b ^ 2) * (g ^ 2 * rp ^ 2 - 1) + 2 * a ^ 2 * b ^ 2 * g ^ 2) + q ^ 2 * (a ^ 2 + b ^ 2 - 2 * a ^ 2 * b ^ 2 * g ^ 2)) ^ 3 - 27 * rp ^ 2 * ((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q) ^ 4 * (1 - a ^ 2 * g ^ 2) ^ 2 * (1 - b ^ 2 * g ^ 2) ^ 2)
      = ((1 - b ^ 2 * g ^ 2) * (rp ^ 2 * (rp ^ 2 + a ^ 2) ^ 2 + (b * (rp ^ 2 + a ^ 2) + a * q) ^ 2)
          + (1 - a ^ 2 * g ^ 2) * (rp ^ 2 * (rp ^ 2 + b ^ 2) ^ 2 + (a * (rp ^ 2 + b ^ 2) + b * q) ^ 2)
          + rp ^ 2 * (rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * ((1 - a ^ 2 * g ^ 2) * (1 - b ^ 2 * g ^ 2))) ^ 3
        - 27 * ((1 - b ^ 2 * g ^ 2) * (rp ^ 2 * (rp ^ 2 + a ^ 2) ^ 2 + (b * (rp ^ 2 + a ^ 2) + a * q) ^ 2))
          * ((1 - a ^ 2 * g ^ 2) * (rp ^ 2 * (rp ^ 2 + b ^ 2) ^ 2 + (a * (rp ^ 2 + b ^ 2) + b * q) ^ 2))
          * (rp ^ 2 * (rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * ((1 - a ^ 2 * g ^ 2) * (1 - b ^ 2 * g ^ 2)))
        + 27 * rp ^ 2 * (1 - a ^ 2 * g ^ 2) ^ 2 * (1 - b ^ 2 * g ^ 2) ^ 2 *
      (q ^ 2 * (rp ^ 2 * (a ^ 2 + b ^ 2) * ((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q) ^ 2
        + rp ^ 4 * a ^ 2 * b ^ 2 * q ^ 2)) := by ring
  rw [key]
  linarith

theorem core_poly : ∀ rp a b q g : ℝ, 0 < rp → 0 < g → a ^ 2 * g ^ 2 < 1 → b ^ 2 * g ^ 2 < 1 → a * b * q < 0 → 0 ≤ (rp ^ 4 * (1 + g ^ 2 * (2 * rp ^ 2 + a ^ 2 + b ^ 2)) - (a * b + q) ^ 2) → 0 ≤ (((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) * (3 * rp ^ 2 + (a ^ 2 + b ^ 2) * (1 - 2 * g ^ 2 * rp ^ 2) + a ^ 2 * b ^ 2 * g ^ 2 * (g ^ 2 * rp ^ 2 - 2)) - 2 * a * b * q * (-2 * rp ^ 2 + (a ^ 2 + b ^ 2) * (g ^ 2 * rp ^ 2 - 1) + 2 * a ^ 2 * b ^ 2 * g ^ 2) + q ^ 2 * (a ^ 2 + b ^ 2 - 2 * a ^ 2 * b ^ 2 * g ^ 2)) ^ 3 - 27 * rp ^ 2 * ((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q) ^ 4 * (1 - a ^ 2 * g ^ 2) ^ 2 * (1 - b ^ 2 * g ^ 2) ^ 2) := by
  intro rp a b q g _hrp _hg ha hb _habq _hT
  exact core_poly_general rp a b q g ha.le hb.le
#print axioms core_poly
