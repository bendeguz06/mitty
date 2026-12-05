import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
set_option autoImplicit false

/-! Scratch only (full tactics, NOT evidence). -/

/-- P certificate, general M (s = r - M). -/
theorem P_identity (M a Q r : ℝ) :
    r ^ 4 + (a ^ 2 - 4 * M ^ 2) * r ^ 2 + (2 * M - a) ^ 2 * (2 * M * r - Q ^ 2)
      = (M - a) ^ 4 + 4 * M * (M - a) ^ 2 * (r - M) + (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2
        + 4 * M * (r - M) ^ 3 + (r - M) ^ 4 + (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2) := by ring

/-- V (vertex / T = c endpoint): 2 M r^2 - (2M - a)(2 M r - Q^2) = 2 M Delta + a (2 M r - 2 M a - Q^2). -/
theorem V_identity (M a Q r : ℝ) :
    2 * M * r ^ 2 - (2 * M - a) * (2 * M * r - Q ^ 2)
      = 2 * M * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (2 * M * r - 2 * M * a - Q ^ 2) := by ring

/-- W (T = 0 endpoint): M r^2 - (M - a)(2 M r - Q^2) = (M - a) Delta + a (r^2 - M a + a^2). -/
theorem W_identity (M a Q r : ℝ) :
    M * r ^ 2 - (M - a) * (2 * M * r - Q ^ 2)
      = (M - a) * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (r ^ 2 - M * a + a ^ 2) := by ring

/-- Generic quadratic step: if T is a root and c > T then the value at c factors. -/
theorem quad_diff (A B C c T : ℝ) (h : A * T ^ 2 + B * T + C = 0) :
    A * c ^ 2 + B * c + C = (c - T) * (A * (c + T) + B) := by linear_combination h

/-- Generic linear-in-T step. -/
theorem lin_between (A B c T : ℝ) (h0 : 0 ≤ T) (h1 : T ≤ c)
    (hW : A * c + B ≤ 0) (hV : A * (c + c) + B ≤ 0) : A * (c + T) + B ≤ 0 := by
  rcases le_total 0 A with hA | hA
  · have : A * T ≤ A * c := mul_le_mul_of_nonneg_left h1 hA
    linarith
  · have : A * T ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hA h0
    linarith

set_option maxHeartbeats 2000000 in
theorem parent_scratch : ∀ M a Q : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 →
    ∀ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r →
    ∀ T : ℝ, 0 < T →
    -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * Real.pi * a * (2 * M * r - Q ^ 2) / r ^ 2 * T
      + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 →
    T ≥ 4 * Real.pi * M := by
  intro M a Q hM ha hQ r hr T hT hroot
  have hsq := Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)
  have hsq2 := Real.sq_sqrt (show (0:ℝ) ≤ M ^ 2 - a ^ 2 - Q ^ 2 by linarith)
  have hs : 0 < r - M := by linarith
  have hr0 : 0 < r := by linarith
  have hDelta : 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 := by nlinarith
  have haM : a ≤ M := by nlinarith
  have hpi := Real.pi_pos
  set g := 2 * M * r - Q ^ 2 with hg
  set c := 4 * Real.pi * M with hc
  have hr2 : 0 < r ^ 2 := by positivity
  -- polynomial form F = r^2 * f
  have hF : -(r ^ 2 - g) * T ^ 2 + (-(4 * Real.pi * a * g)) * T
      + 4 * Real.pi ^ 2 * (r ^ 4 + a ^ 2 * r ^ 2 + a ^ 2 * g) = 0 := by
    have := congrArg (· * r ^ 2) hroot
    simp only [zero_mul] at this
    rw [← this]; field_simp; ring
  have hP : 0 < r ^ 4 + (a ^ 2 - 4 * M ^ 2) * r ^ 2 + (2 * M - a) ^ 2 * g := by
    rw [hg, P_identity]
    have : 0 ≤ (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2) := by
      apply mul_nonneg (sq_nonneg _); linarith
    have : 0 < (r - M) ^ 4 := by positivity
    have : 0 ≤ 4 * M * (M - a) ^ 2 * (r - M) := by positivity
    have : 0 ≤ (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2 := by positivity
    have : 0 ≤ 4 * M * (r - M) ^ 3 := by positivity
    have : 0 ≤ (M - a) ^ 4 := by positivity
    linarith
  have hV : 0 ≤ 2 * M * r ^ 2 - (2 * M - a) * g := by
    rw [hg, V_identity]
    have : 0 ≤ 2 * M * r - 2 * M * a - Q ^ 2 := by nlinarith
    have := mul_nonneg ha this
    nlinarith
  have hW : 0 ≤ M * r ^ 2 - (M - a) * g := by
    rw [hg, W_identity]
    have : 0 ≤ r ^ 2 - M * a + a ^ 2 := by nlinarith
    have := mul_nonneg ha this
    have := mul_nonneg (sub_nonneg.mpr haM) hDelta.le
    linarith
  by_contra hlt
  push_neg at hlt
  have hd := quad_diff (-(r ^ 2 - g)) (-(4 * Real.pi * a * g))
    (4 * Real.pi ^ 2 * (r ^ 4 + a ^ 2 * r ^ 2 + a ^ 2 * g)) c T hF
  have hlin := lin_between (-(r ^ 2 - g)) (-(4 * Real.pi * a * g)) c T hT.le hlt.le
    (by rw [hc]; nlinarith) (by rw [hc]; nlinarith)
  have hFc : 0 < -(r ^ 2 - g) * c ^ 2 + (-(4 * Real.pi * a * g)) * c
      + 4 * Real.pi ^ 2 * (r ^ 4 + a ^ 2 * r ^ 2 + a ^ 2 * g) := by
    have : -(r ^ 2 - g) * c ^ 2 + (-(4 * Real.pi * a * g)) * c
      + 4 * Real.pi ^ 2 * (r ^ 4 + a ^ 2 * r ^ 2 + a ^ 2 * g)
        = 4 * Real.pi ^ 2 * (r ^ 4 + (a ^ 2 - 4 * M ^ 2) * r ^ 2 + (2 * M - a) ^ 2 * g) := by
      rw [hc]; ring
    rw [this]; positivity
  rw [hd] at hFc
  have : (c - T) * (-(r ^ 2 - g) * (c + T) + -(4 * Real.pi * a * g)) ≤ 0 :=
    mul_nonpos_of_nonneg_of_nonpos (by linarith) hlin
  linarith

#print axioms parent_scratch
