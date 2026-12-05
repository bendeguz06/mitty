"""Scratch: check that the ext intermediates logically suffice for the ext tops (tactic proofs, leaves sorried).
NOT evidence. Run from lean/: ../../../.venv/bin/python scratch/ext_chain.py"""
import sys; sys.path.insert(0, "scratch")
from ext_gen import T, ANA, PP
P = {}
P["key"] = """intro M a Q r T p hM hp hK hr hT hTY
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
    linarith"""
P["minimiser"] = """intro M a Q p hM hp hK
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
      linarith"""
P["max-property"] = """intro M a Q p T0 hM hp hK hT0 hmin r hr
  by_contra hpos
  push_neg at hpos
  have hQ : Q ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  have hrM : M ≤ r := le_trans (by linarith [Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)]) hr
  obtain ⟨T, hT1, hT2, hT3⟩ := t_ivt M a Q r p T0 hT0.le (t_p0_neg M a Q r p hM hp hQ hrM) hpos
  have := hmin r T hr hT1 hT3.ge
  linarith"""
P["fermat"] = """intro M a Q p T r0 rl hl hmax
  refine IsLocalMax.hasDerivAt_eq_zero ?_ (t_pp_hasderiv M a Q p T r0)
  refine IsMaxOn.isLocalMax ?_ (Ioi_mem_nhds hl)
  rw [isMaxOn_iff]
  intro x hx
  exact hmax x hx"""
P["sharp-period"] = """intro M a Q hM hK r hr T hT h4
  have hr0 : r ≠ 0 := ne_of_gt (lt_trans hM hr)
  have hP := (t_eq4_iff M a Q r T Real.pi hr0).mp h4
  by_contra hlt
  push_neg at hlt
  have := t_key M a Q r T Real.pi hM Real.pi_pos hK hr hT.le hlt
  linarith"""
P["sharp-period-strict"] = """intro M a Q hM hK r hr T hT h4
  have hr0 : r ≠ 0 := ne_of_gt (lt_trans hM hr)
  have hP := (t_eq4_iff M a Q r T Real.pi hr0).mp h4
  have hge := t_sharp_period M a Q hM hK r hr T hT h4
  rcases lt_or_eq_of_le hge with h | h
  · left; exact h
  · right
    rw [← h] at hP
    exact t_endpoint_eq M a Q r Real.pi hM Real.pi_pos hK hr hP"""
P["sharp-period-attained"] = """intro M a Q r hM hr ha hQ
  have hr0 : r ≠ 0 := ne_of_gt (lt_trans hM hr)
  rw [t_eq4_scale M a Q r (2 * Real.pi * (r + M)) Real.pi hr0, ha, hQ]
  ring"""
COMMON = """  have hrpM : M ≤ M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) := by linarith [Real.sqrt_nonneg (M ^ 2 - a ^ 2 - Q ^ 2)]
  have hr0 : 0 < r0 := by linarith
  have hQ : Q ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  obtain ⟨hw1, hw2⟩ := t_witness M a Q Real.pi hM Real.pi_pos hK
  obtain ⟨Tw, hTw1, hTw2, hTw3⟩ := t_ivt M a Q (3 * M) Real.pi (20 * Real.pi * M) (by positivity) (t_p0_neg M a Q (3 * M) Real.pi hM Real.pi_pos hQ (by linarith)) hw2
"""
TAIL = """  apply t_sinf_compare _ _ T0 T1
  · exact ⟨Tw, 3 * M, hw1, hTw1, (t_eq4_iff M a Q (3 * M) Tw Real.pi (by positivity)).mpr hTw3⟩
  · rintro t ⟨r, hr, ht, h4⟩
    exact hmin r t hr.le ht ((t_eq4_iff M a Q r t Real.pi (ne_of_gt (by linarith))).mp h4).ge
  · rintro t ⟨r, hr, ht, -⟩
    exact ht.le
  · exact ⟨r0, by linarith, hT1a, (t_eq4_iff M {A2} {Q2} r0 T1 Real.pi (ne_of_gt hr0)).mpr hT1c⟩
  · exact hT1b"""
P["tmin-mono-charge"] = """intro M a Q Q2 hM ha hK hK2 hQQ
  obtain ⟨r0, T0, h1, h2, h3, hmin⟩ := t_minimiser M a Q Real.pi hM Real.pi_pos hK
""" + COMMON + """  have hgain := t_charge_gain M a Q Q2 r0 T0 Real.pi Real.pi_pos hr0 hQQ h3
  have hQ2 : Q2 ^ 2 ≤ M ^ 2 := by nlinarith [sq_nonneg a]
  obtain ⟨T1, hT1a, hT1b, hT1c⟩ := t_ivt M a Q2 r0 Real.pi T0 h2.le (t_p0_neg M a Q2 r0 Real.pi hM Real.pi_pos hQ2 (by linarith)) hgain
  have hmono := t_horizon_mono M a Q a Q2 (by linarith) (by linarith)
""" + TAIL.replace("{A2}", "a").replace("{Q2}", "Q2")
P["tmin-mono-spin"] = """intro M a a2 Q hM ha haa hK hK2
  obtain ⟨r0, T0, h1, h2, h3, hmin⟩ := t_minimiser M a Q Real.pi hM Real.pi_pos hK
""" + COMMON + """  have hmax := t_max_property M a Q Real.pi T0 hM Real.pi_pos hK h2 hmin
  have hP0 := le_antisymm (hmax r0 h1) h3
  have hgain : 0 < """ + PP(a="a2", r="r0", T="T0", p="Real.pi") + """ := by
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
""" + TAIL.replace("{A2}", "a2").replace("{Q2}", "Q")
tops = ["sharp-period", "sharp-period-strict", "sharp-period-attained", "tmin-mono-charge", "tmin-mono-spin"]
order = [k for k in T if k not in tops] + tops
out = ["-- scratch chain-sufficiency check; leaves sorried; NOT evidence", *[f"import {i}" for i in ANA], ""]
for k in order:
    d = T[k]; nm = "t_" + k.replace("-", "_")
    pf = P.get(k) or d["proof"] or "sorry"
    out.append(f"theorem {nm} : {d['statement']} := by\n  {pf}\n")
out.append("#print axioms t_tmin_mono_spin")
open("scratch/ExtChain.lean", "w").write("\n".join(out) + "\n")
