-- scratch chain-sufficiency check; leaves sorried; NOT evidence
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact

theorem t_eq4_scale : ∀ M a Q r T p : ℝ, r ≠ 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * p * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * p ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = -(r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2) / r ^ 2 := by
  intro M a Q r T p hr
  field_simp
  ring

theorem t_eq4_iff : ∀ M a Q r T p : ℝ, r ≠ 0 → (-(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * p * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * p ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 ↔ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 = 0) := by
  sorry

theorem t_charge_reduction : ∀ M a Q r T p : ℝ, a ^ 2 + Q ^ 2 ≤ M ^ 2 → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - M ^ 2 + a ^ 2) * (T - 2 * p * a) ^ 2 := by
  sorry

theorem t_retro_shift : ∀ M a Q r T p : ℝ, a ≤ 0 → 0 ≤ T → 0 ≤ p → 0 ≤ 2 * M * r - Q ^ 2 → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + (-a) ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * (-a)) ^ 2 := by
  sorry

theorem t_pe_cert : ∀ M a r T p : ℝ, (2 * p * (r + M)) ^ 2 * -(r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - M ^ 2 + a ^ 2) * (T - 2 * p * a) ^ 2) = 4 * p ^ 2 * (2 * p * (r + M)) ^ 2 * ((M - a) ^ 2 * (2 * (r - M) ^ 2 + 2 * (r - M) * (M - a) + 2 * M * (r - M) + (M - a) ^ 2)) + 4 * p ^ 2 * (2 * p * (r + M) - T) ^ 2 * ((r - M) ^ 4 + 4 * M * (r - M) ^ 3 + (4 * M ^ 2 + a * (4 * M - a)) * (r - M) ^ 2 + 2 * a * ((M - a) ^ 2 + 4 * M ^ 2) * (r - M) + 4 * a * M * ((M - a) ^ 2 + a * M)) + 2 * p * (2 * p * (r + M)) * T * (2 * p * (r + M) - T) * (2 * (r - M) * ((r - M) + a) * (r + M - a) + 2 * a * (M - a) ^ 2) := by
  intro M a r T p
  ring

theorem t_pe_key : ∀ M a r T p : ℝ, 0 < M → 0 < p → 0 ≤ a → a ≤ M → M < r → 0 ≤ T → T < 2 * p * (r + M) → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - M ^ 2 + a ^ 2) * (T - 2 * p * a) ^ 2 < 0 := by
  sorry

theorem t_key : ∀ M a Q r T p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 ≤ T → T < 2 * p * (r + M) → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 < 0 := by
  intro M a Q r T p hM hp hK hr hT hTY
  rcases le_total 0 a with ha | ha
  · have haM : a ≤ M := by nlinarith [sq_nonneg Q]
    have h1 := t_charge_reduction M a Q r T p hK
    have h2 := t_pe_key M a r T p hM hp ha haM hr hT hTY
    linarith
  · have haM : -a ≤ M := by nlinarith [sq_nonneg Q]
    have hg : 0 ≤ 2 * M * r - Q ^ 2 := by nlinarith [sq_nonneg a]
    have h0 := t_retro_shift M a Q r T p ha hT hp.le hg
    have h1 := t_charge_reduction M (-a) Q r T p (by nlinarith)
    have h2 := t_pe_key M (-a) r T p hM hp (by linarith) haM hr hT hTY
    linarith

theorem t_pe_endpoint : ∀ M a r p : ℝ, r ^ 2 * ((2 * p * (r + M)) ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - M ^ 2 + a ^ 2) * ((2 * p * (r + M)) - 2 * p * a) ^ 2 = -(4 * p ^ 2 * ((M - a) ^ 2 * (2 * (r - M) ^ 2 + 2 * (r - M) * (M - a) + 2 * M * (r - M) + (M - a) ^ 2))) := by
  intro M a r p
  ring

theorem t_endpoint_eq : ∀ M a Q r p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → r ^ 2 * ((2 * p * (r + M)) ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * ((2 * p * (r + M)) - 2 * p * a) ^ 2 = 0 → a = M ∧ Q = 0 := by
  sorry

theorem t_p0_neg : ∀ M a Q r p : ℝ, 0 < M → 0 < p → Q ^ 2 ≤ M ^ 2 → M ≤ r → r ^ 2 * (0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (0 - 2 * p * a) ^ 2 < 0 := by
  sorry

theorem t_ivt : ∀ M a Q r p T1 : ℝ, 0 ≤ T1 → r ^ 2 * (0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (0 - 2 * p * a) ^ 2 < 0 → 0 < r ^ 2 * (T1 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T1 - 2 * p * a) ^ 2 → ∃ T : ℝ, 0 < T ∧ T < T1 ∧ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 = 0 := by
  sorry

theorem t_witness : ∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < 3 * M ∧ 0 < (3 * M) ^ 2 * ((20 * p * M) ^ 2 - 4 * p ^ 2 * ((3 * M) ^ 2 + a ^ 2)) - (2 * M * (3 * M) - Q ^ 2) * ((20 * p * M) - 2 * p * a) ^ 2 := by
  sorry

theorem t_horizon_delta : ∀ M a Q r : ℝ, a ^ 2 + Q ^ 2 ≤ M ^ 2 → r = M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) → r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 = 0 := by
  sorry

theorem t_horizon_mono : ∀ M a Q a2 Q2 : ℝ, 0 ≤ M ^ 2 - a2 ^ 2 - Q2 ^ 2 → M ^ 2 - a2 ^ 2 - Q2 ^ 2 < M ^ 2 - a ^ 2 - Q ^ 2 → M + Real.sqrt (M ^ 2 - a2 ^ 2 - Q2 ^ 2) < M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) := by
  sorry

theorem t_pp_continuous : ∀ M a Q p : ℝ, Continuous (fun z : ℝ × ℝ => (z.1) ^ 2 * ((z.2) ^ 2 - 4 * p ^ 2 * ((z.1) ^ 2 + a ^ 2)) - (2 * M * (z.1) - Q ^ 2) * ((z.2) - 2 * p * a) ^ 2) := by
  sorry

theorem t_box_min : ∀ M a Q p r1 R T1 : ℝ, (∃ r T : ℝ, r1 ≤ r ∧ r ≤ R ∧ 0 ≤ T ∧ T ≤ T1 ∧ 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2) → ∃ r0 T0 : ℝ, r1 ≤ r0 ∧ r0 ≤ R ∧ 0 ≤ T0 ∧ T0 ≤ T1 ∧ 0 ≤ r0 ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a ^ 2)) - (2 * M * r0 - Q ^ 2) * (T0 - 2 * p * a) ^ 2 ∧ ∀ r T : ℝ, r1 ≤ r → r ≤ R → 0 ≤ T → T ≤ T1 → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → T0 ≤ T := by
  sorry

theorem t_minimiser : ∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∃ r0 T0 : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r0 ∧ 0 < T0 ∧ 0 ≤ r0 ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a ^ 2)) - (2 * M * r0 - Q ^ 2) * (T0 - 2 * p * a) ^ 2 ∧ ∀ r T : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r → 0 < T → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → T0 ≤ T := by
  intro M a Q p hM hp hK
  have hrpM : M ≤ M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) := by linarith [Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)]
  obtain ⟨hw1, hw2⟩ := t_witness M a Q p hM hp hK
  have hQ : Q ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  obtain ⟨r0, T0, h1, h2, h3, h4, h5, h6⟩ := t_box_min M a Q p (M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2)) (9 * M) (20 * p * M) ⟨3 * M, 20 * p * M, hw1.le, by linarith, by positivity, le_refl _, hw2.le⟩
  refine ⟨r0, T0, h1, ?_, h5, ?_⟩
  · rcases lt_or_eq_of_le h3 with h | h
    · exact h
    · exfalso
      have := t_p0_neg M a Q r0 p hM hp hQ (le_trans hrpM h1)
      rw [← h] at h5
      linarith
  · intro r T hr hT hP
    by_contra hlt
    push_neg at hlt
    by_cases hR : r ≤ 9 * M
    · have := h6 r T hr hR hT.le (by linarith) hP
      linarith
    · push_neg at hR
      have := t_key M a Q r T p hM hp hK (by linarith) hT.le (by nlinarith [mul_lt_mul_of_pos_left hR hp])
      linarith

theorem t_max_property : ∀ M a Q p T0 : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → 0 < T0 → (∀ r T : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r → 0 < T → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → T0 ≤ T) → ∀ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r → r ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T0 - 2 * p * a) ^ 2 ≤ 0 := by
  intro M a Q p T0 hM hp hK hT0 hmin r hr
  by_contra hpos
  push_neg at hpos
  have hQ : Q ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  have hrM : M ≤ r := le_trans (by linarith [Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)]) hr
  obtain ⟨T, hT1, hT2, hT3⟩ := t_ivt M a Q r p T0 hT0.le (t_p0_neg M a Q r p hM hp hQ hrM) hpos
  have := hmin r T hr hT1 hT3.ge
  linarith

theorem t_pp_hasderiv : ∀ M a Q p T r0 : ℝ, HasDerivAt (fun r : ℝ => r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2) (2 * r0 * T ^ 2 - 16 * p ^ 2 * r0 ^ 3 - 8 * p ^ 2 * a ^ 2 * r0 - 2 * M * (T - 2 * p * a) ^ 2) r0 := by
  sorry

theorem t_fermat : ∀ M a Q p T r0 rl : ℝ, rl < r0 → (∀ r : ℝ, rl < r → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 ≤ r0 ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a ^ 2)) - (2 * M * r0 - Q ^ 2) * (T - 2 * p * a) ^ 2) → 2 * r0 * T ^ 2 - 16 * p ^ 2 * r0 ^ 3 - 8 * p ^ 2 * a ^ 2 * r0 - 2 * M * (T - 2 * p * a) ^ 2 = 0 := by
  intro M a Q p T r0 rl hl hmax
  refine IsLocalMax.hasDerivAt_eq_zero ?_ (t_pp_hasderiv M a Q p T r0)
  refine IsMaxOn.isLocalMax ?_ (Ioi_mem_nhds hl)
  rw [isMaxOn_iff]
  intro x hx
  exact hmax x hx

theorem t_light_ring : ∀ M a Q r T p : ℝ, r * (2 * r * T ^ 2 - 16 * p ^ 2 * r ^ 3 - 8 * p ^ 2 * a ^ 2 * r - 2 * M * (T - 2 * p * a) ^ 2) - 2 * (r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2) = 2 * ((M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 - 4 * p ^ 2 * r ^ 4) := by
  intro M a Q r T p
  ring

theorem t_amgm : ∀ M Q r p Y : ℝ, 0 < M → 0 < p → M ≤ r → 0 < M * r - Q ^ 2 → 0 ≤ Y → (M * r - Q ^ 2) * Y ^ 2 = 4 * p ^ 2 * r ^ 4 → 4 * p * M * r ^ 2 ≤ (2 * M * r - Q ^ 2) * Y := by
  sorry

theorem t_spin_diff : ∀ M a a2 Q r T p : ℝ, r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a2 ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a2) ^ 2 - (r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2) = 4 * p * (a2 - a) * ((2 * M * r - Q ^ 2) * (T - 2 * p * a) - 2 * p * a * r ^ 2) - 4 * p ^ 2 * (r ^ 2 + (2 * M * r - Q ^ 2)) * (a2 - a) ^ 2 := by
  intro M a a2 Q r T p
  ring

theorem t_spin_gain_interior : ∀ M a a2 Q r T p : ℝ, 0 < M → 0 < p → 0 ≤ a → a < a2 → a2 ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 2 * p * (r + M) ≤ T → r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 = 0 → 2 * r * T ^ 2 - 16 * p ^ 2 * r ^ 3 - 8 * p ^ 2 * a ^ 2 * r - 2 * M * (T - 2 * p * a) ^ 2 = 0 → 0 < r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a2 ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a2) ^ 2 := by
  sorry

theorem t_horizon_square : ∀ M a Q r T p : ℝ, r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 = (T - 2 * p * a) ^ 2 * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) - (a * T - 2 * p * (r ^ 2 + a ^ 2)) ^ 2 := by
  intro M a Q r T p
  ring

theorem t_spin_gain_horizon : ∀ M a a2 Q r T p : ℝ, 0 < M → 0 < p → 0 ≤ a → a < a2 → a2 ^ 2 + Q ^ 2 ≤ M ^ 2 → M ≤ r → r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 = 0 → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → 0 < r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a2 ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a2) ^ 2 := by
  sorry

theorem t_charge_gain : ∀ M a Q Q2 r T p : ℝ, 0 < p → 0 < r → Q ^ 2 < Q2 ^ 2 → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → 0 < r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q2 ^ 2) * (T - 2 * p * a) ^ 2 := by
  sorry

theorem t_sinf_compare : ∀ (S1 S2 : Set ℝ) (t0 t1 : ℝ), (∃ t : ℝ, t ∈ S1) → (∀ t : ℝ, t ∈ S1 → t0 ≤ t) → (∀ t : ℝ, t ∈ S2 → 0 ≤ t) → t1 ∈ S2 → t1 < t0 → sInf S2 < sInf S1 := by
  sorry

theorem t_sharp_period : ∀ M a Q : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M < r → ∀ T : ℝ, 0 < T → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 → T ≥ 2 * Real.pi * (r + M) := by
  intro M a Q hM hK r hr T hT h4
  have hr0 : r ≠ 0 := ne_of_gt (lt_trans hM hr)
  have hP := (t_eq4_iff M a Q r T Real.pi hr0).mp h4
  by_contra hlt
  push_neg at hlt
  have := t_key M a Q r T Real.pi hM Real.pi_pos hK hr hT.le hlt
  linarith

theorem t_sharp_period_strict : ∀ M a Q : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M < r → ∀ T : ℝ, 0 < T → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 → 2 * Real.pi * (r + M) < T ∨ (a = M ∧ Q = 0) := by
  intro M a Q hM hK r hr T hT h4
  have hr0 : r ≠ 0 := ne_of_gt (lt_trans hM hr)
  have hP := (t_eq4_iff M a Q r T Real.pi hr0).mp h4
  have hge := t_sharp_period M a Q hM hK r hr T hT h4
  rcases lt_or_eq_of_le hge with h | h
  · left; exact h
  · right
    rw [← h] at hP
    exact t_endpoint_eq M a Q r Real.pi hM Real.pi_pos hK hr hP

theorem t_sharp_period_attained : ∀ M a Q r : ℝ, 0 < M → M < r → a = M → Q = 0 → -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * (2 * Real.pi * (r + M)) ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * (2 * Real.pi * (r + M)) + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 := by
  intro M a Q r hM hr ha hQ
  have hr0 : r ≠ 0 := ne_of_gt (lt_trans hM hr)
  rw [t_eq4_scale M a Q r (2 * Real.pi * (r + M)) Real.pi hr0, ha, hQ]
  ring

theorem t_tmin_mono_charge : ∀ M a Q Q2 : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → a ^ 2 + Q2 ^ 2 ≤ M ^ 2 → Q ^ 2 < Q2 ^ 2 → sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q2 ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q2 ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q2 ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q2 ^ 2) / r ^ 2) = 0} < sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0} := by
  intro M a Q Q2 hM ha hK hK2 hQQ
  obtain ⟨r0, T0, h1, h2, h3, hmin⟩ := t_minimiser M a Q Real.pi hM Real.pi_pos hK
  have hrpM : M ≤ M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) := by linarith [Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)]
  have hr0 : 0 < r0 := by linarith
  have hQ : Q ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  obtain ⟨hw1, hw2⟩ := t_witness M a Q Real.pi hM Real.pi_pos hK
  obtain ⟨Tw, hTw1, hTw2, hTw3⟩ := t_ivt M a Q (3 * M) Real.pi (20 * Real.pi * M) (by positivity) (t_p0_neg M a Q (3 * M) Real.pi hM Real.pi_pos hQ (by linarith)) hw2
  have hgain := t_charge_gain M a Q Q2 r0 T0 Real.pi Real.pi_pos hr0 hQQ h3
  have hQ2 : Q2 ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  obtain ⟨T1, hT1a, hT1b, hT1c⟩ := t_ivt M a Q2 r0 Real.pi T0 h2.le (t_p0_neg M a Q2 r0 Real.pi hM Real.pi_pos hQ2 (by linarith)) hgain
  have hmono := t_horizon_mono M a Q a Q2 (by linarith) (by linarith)
  apply t_sinf_compare _ _ T0 T1
  · exact ⟨Tw, 3 * M, hw1, hTw1, (t_eq4_iff M a Q (3 * M) Tw Real.pi (by positivity)).mpr hTw3⟩
  · rintro t ⟨r, hr, ht, h4⟩
    exact hmin r t hr.le ht ((t_eq4_iff M a Q r t Real.pi (ne_of_gt (by linarith))).mp h4).ge
  · rintro t ⟨r, hr, ht, -⟩
    exact ht.le
  · exact ⟨r0, by linarith, hT1a, (t_eq4_iff M a Q2 r0 T1 Real.pi (ne_of_gt hr0)).mpr hT1c⟩
  · exact hT1b

theorem t_tmin_mono_spin : ∀ M a a2 Q : ℝ, 0 < M → 0 ≤ a → a < a2 → a ^ 2 + Q ^ 2 ≤ M ^ 2 → a2 ^ 2 + Q ^ 2 ≤ M ^ 2 → sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a2 ^ 2 - Q ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a2 * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a2 ^ 2 + a2 ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0} < sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0} := by
  intro M a a2 Q hM ha haa hK hK2
  obtain ⟨r0, T0, h1, h2, h3, hmin⟩ := t_minimiser M a Q Real.pi hM Real.pi_pos hK
  have hrpM : M ≤ M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) := by linarith [Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)]
  have hr0 : 0 < r0 := by linarith
  have hQ : Q ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  obtain ⟨hw1, hw2⟩ := t_witness M a Q Real.pi hM Real.pi_pos hK
  obtain ⟨Tw, hTw1, hTw2, hTw3⟩ := t_ivt M a Q (3 * M) Real.pi (20 * Real.pi * M) (by positivity) (t_p0_neg M a Q (3 * M) Real.pi hM Real.pi_pos hQ (by linarith)) hw2
  have hmax := t_max_property M a Q Real.pi T0 hM Real.pi_pos hK h2 hmin
  have hP0 := le_antisymm (hmax r0 h1) h3
  have hgain : 0 < r0 ^ 2 * (T0 ^ 2 - 4 * (Real.pi) ^ 2 * (r0 ^ 2 + a2 ^ 2)) - (2 * M * r0 - Q ^ 2) * (T0 - 2 * (Real.pi) * a2) ^ 2 := by
    rcases lt_or_eq_of_le h1 with hi | hb
    · have hst := t_fermat M a Q Real.pi T0 r0 _ hi (fun r hr => by have := hmax r hr.le; linarith)
      have hrM : M < r0 := by linarith
      have hY : 2 * Real.pi * (r0 + M) ≤ T0 := by
        by_contra hc
        push_neg at hc
        have := t_key M a Q r0 T0 Real.pi hM Real.pi_pos hK hrM h2.le hc
        linarith
      exact t_spin_gain_interior M a a2 Q r0 T0 Real.pi hM Real.pi_pos ha haa hK2 hrM hY hP0 hst
    · have hD := t_horizon_delta M a Q r0 hK hb.symm
      exact t_spin_gain_horizon M a a2 Q r0 T0 Real.pi hM Real.pi_pos ha haa hK2 (by linarith) hD h3
  have hQ2 : Q ^ 2 ≤ M ^ 2 := hQ
  obtain ⟨T1, hT1a, hT1b, hT1c⟩ := t_ivt M a2 Q r0 Real.pi T0 h2.le (t_p0_neg M a2 Q r0 Real.pi hM Real.pi_pos hQ (by linarith)) hgain
  have hmono := t_horizon_mono M a Q a2 Q (by linarith) (by nlinarith)
  apply t_sinf_compare _ _ T0 T1
  · exact ⟨Tw, 3 * M, hw1, hTw1, (t_eq4_iff M a Q (3 * M) Tw Real.pi (by positivity)).mpr hTw3⟩
  · rintro t ⟨r, hr, ht, h4⟩
    exact hmin r t hr.le ht ((t_eq4_iff M a Q r t Real.pi (ne_of_gt (by linarith))).mp h4).ge
  · rintro t ⟨r, hr, ht, -⟩
    exact ht.le
  · exact ⟨r0, by linarith, hT1a, (t_eq4_iff M a2 Q r0 T1 Real.pi (ne_of_gt hr0)).mpr hT1c⟩
  · exact hT1b

#print axioms t_tmin_mono_spin
