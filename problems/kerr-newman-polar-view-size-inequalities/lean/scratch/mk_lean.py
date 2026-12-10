"""Generate scratch/Targets.lean: every target statement (verbatim from stmts.json) proved with FULL tactics,
and the parent proved from the lemmas with intro/apply/exact/constructor only. SCRATCH, NOT EVIDENCE.

Usage (repo root): .venv/bin/python problems/kerr-newman-polar-view-size-inequalities/lean/scratch/mk_lean.py
Check:  cd mitty/environment && lake env lean ../../problems/kerr-newman-polar-view-size-inequalities/lean/scratch/Targets.lean
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ST = json.loads((HERE / "stmts.json").read_text())


def n(key):
    return "t_" + key.replace("-", "_")


PR = {}
for k in ["cubic-diff", "cubic-2m-id", "le3m-id", "y-id", "x-id", "w-id", "z-id", "horizon-id"]:
    PR[k] = "  intros\n  ring"

PR["quad-root"] = """  intro b c x h
  have hd : 0 ≤ b ^ 2 - 4 * c := by nlinarith [sq_nonneg (2 * x + b)]
  have hs := Real.sq_sqrt hd
  have hab : |2 * x + b| ≤ Real.sqrt (b ^ 2 - 4 * c) := Real.abs_le_sqrt (by nlinarith)
  refine ⟨(-b + Real.sqrt (b ^ 2 - 4 * c)) / 2, ?_, ?_⟩
  · linarith [le_abs_self (2 * x + b)]
  · linear_combination hs / 4"""

PR["cubic-at-2m"] = """  intro m a q hm h
  rw [t_cubic_2m_id m a q]
  have : 0 ≤ m * (4 * (m ^ 2 - a ^ 2 - q ^ 2) + a ^ 2) := mul_nonneg hm.le (by nlinarith [sq_nonneg a])
  linarith"""

PR["ph-ge-2m"] = """  intro m a q r hm hdom hp hmax
  by_contra hlt
  push_neg at hlt
  have e := t_cubic_diff m a q r (2 * m)
  rw [hp, sub_zero] at e
  have hg : (2 * m) ^ 2 + (r - 3 * m) * (2 * m) + (r ^ 2 - 3 * m * r + a ^ 2 + 2 * q ^ 2) ≤ 0 := by
    by_contra hg
    push_neg at hg
    have := mul_pos (sub_pos.2 hlt) hg
    linarith [t_cubic_at_2m m a q hm hdom]
  obtain ⟨s, hs1, hs2⟩ := t_quad_root _ _ _ hg
  have e2 := t_cubic_diff m a q r s
  rw [hp, sub_zero, hs2, mul_zero] at e2
  have := hmax s e2
  linarith"""

PR["ph-le-3m"] = """  intro m a q r hm h2 hp
  have e := t_le3m_id m a q r
  rw [hp, add_zero] at e
  by_contra h
  push_neg at h
  have hr : 0 < r := by linarith
  have h1 : r ^ 2 * (3 * m - r) < 0 := mul_neg_of_pos_of_neg (by positivity) (by linarith)
  have h0 : 0 ≤ (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m := by positivity
  linarith"""

POLY_TAIL = """  have hrm : 0 < r + m := by linarith
  have hq : q ^ 2 ≤ m ^ 2 := by nlinarith [sq_nonneg a]
  have hk : 0 ≤ 2 * m * r - q ^ 2 := by nlinarith"""

PR["y-poly"] = f"""  intro m a q r hm hdom h2 h3 hp
  have e := t_y_id m a q r
  rw [hp, mul_zero, add_zero] at e
{POLY_TAIL}
  have hpos : 0 ≤ 2 * r * (2 * m * r - q ^ 2) * (3 * m - r) := by
    apply mul_nonneg (mul_nonneg (by linarith) hk) (by linarith)
  rw [← e] at hpos
  have := (mul_nonneg_iff_of_pos_left hrm).1 hpos
  linarith"""

PR["x-poly"] = f"""  intro m a q r hm hdom h2 h3 hp
  have e := t_x_id m a q r
  rw [hp, mul_zero, add_zero] at e
{POLY_TAIL}
  have hpos : 0 ≤ m * (3 * m - r) * (8 * r ^ 2 - 3 * m * r - 9 * m ^ 2) + 4 * q ^ 2 * r ^ 2 := by
    have : 0 ≤ 8 * r ^ 2 - 3 * m * r - 9 * m ^ 2 := by nlinarith
    have := mul_nonneg (mul_nonneg hm.le (by linarith : (0:ℝ) ≤ 3 * m - r)) this
    positivity
  rw [← e] at hpos
  have := (mul_nonneg_iff_of_pos_left hrm).1 hpos
  linarith"""

PR["w-pos"] = f"""  intro m a q r hm hdom h2 h3 hp
  have e := t_w_id m a q r
  rw [hp, mul_zero, add_zero] at e
{POLY_TAIL}
  have hpos : 0 ≤ 2 * m * (8 * r ^ 2 - 9 * m * r - 9 * m ^ 2) + q ^ 2 * (r + 9 * m) := by
    have : 0 ≤ 8 * r ^ 2 - 9 * m * r - 9 * m ^ 2 := by nlinarith
    have h1 := mul_nonneg (by linarith : (0:ℝ) ≤ 2 * m) this
    have h2' : 0 ≤ q ^ 2 * (r + 9 * m) := mul_nonneg (sq_nonneg q) (by linarith)
    linarith
  rw [← e] at hpos
  exact (mul_nonneg_iff_of_pos_left hrm).1 hpos"""

PR["z-poly"] = f"""  intro m a q r hm hdom h2 h3 hp
  have e := t_z_id m a q r
  rw [hp, mul_zero, add_zero] at e
{POLY_TAIL}
  have hpos : 0 ≤ (2 * m * r - q ^ 2) * (r ^ 2 * (3 * m - r) * (51 * m ^ 2 + 50 * m * r - r ^ 2) + a ^ 2 * (r + m) * (r + 9 * m) ^ 2) := by
    apply mul_nonneg hk
    apply add_nonneg
    · apply mul_nonneg (mul_nonneg (sq_nonneg r) (by linarith)) (by nlinarith)
    · apply mul_nonneg (mul_nonneg (sq_nonneg a) hrm.le) (sq_nonneg _)
  rw [← e] at hpos
  have hr : 0 < r := by linarith
  have hc : 0 < 2 * r * (r + m) ^ 2 := by positivity
  have := (mul_nonneg_iff_of_pos_left hc).1 hpos
  linarith"""

PR["y-final"] = """  intro A B d hd hB h
  have h3B : 3 * B ≤ A / d := by rw [le_div_iff₀ hd]; linarith
  have e : Real.sqrt 3 * Real.sqrt B = Real.sqrt (3 * B) := (Real.sqrt_mul (by norm_num) B).symm
  rw [ge_iff_le, le_div_iff₀ (by positivity), one_mul, e]
  exact Real.sqrt_le_sqrt h3B"""

PR["x-final"] = """  intro m A d hm hd hA h
  have hAd : 0 < A / d := div_pos hA hd
  have hle : A / d ≤ 27 * m ^ 2 := by rw [div_le_iff₀ hd]; linarith
  have e : Real.sqrt (27 * m ^ 2) = 3 * Real.sqrt 3 * m := by
    rw [show (27:ℝ) * m ^ 2 = (3 * m) ^ 2 * 3 by ring, Real.sqrt_mul (by positivity), Real.sqrt_sq (by positivity)]
    ring
  rw [ge_iff_le, le_div_iff₀ (Real.sqrt_pos.2 hAd), one_mul, ← e]
  exact Real.sqrt_le_sqrt hle"""

PR["z-ratio"] = """  intro U V hU h
  have e1 : Real.sqrt (9 * U) = 3 * Real.sqrt U := by
    rw [Real.sqrt_mul (by norm_num), show (9:ℝ) = 3 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have e2 : Real.sqrt (4 * V) = 2 * Real.sqrt V := by
    rw [Real.sqrt_mul (by norm_num), show (4:ℝ) = 2 ^ 2 by norm_num, Real.sqrt_sq (by norm_num)]
  have hsU : 0 < Real.sqrt U := Real.sqrt_pos.2 hU
  rw [ge_iff_le, le_div_iff₀ (by positivity), one_mul, ← e1, ← e2]
  exact Real.sqrt_le_sqrt h"""

PR["horizon-pos"] = """  intro m a q hm
  have := Real.sqrt_nonneg (m ^ 2 - a ^ 2 - q ^ 2)
  positivity"""

PR["z-horizon"] = """  intro m a q B hm hdom hV hsq
  have hd0 := Real.sqrt_nonneg (m ^ 2 - a ^ 2 - q ^ 2)
  have hd2 := Real.sq_sqrt (by linarith : (0:ℝ) ≤ m ^ 2 - a ^ 2 - q ^ 2)
  have e := t_horizon_id m a q (Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2))
  rw [hd2, sub_self, add_zero] at e
  have h18 : 18 * m * Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) ≤ 4 * B - 9 * (2 * m ^ 2 - q ^ 2) := by
    rw [← pow_le_pow_iff_left₀ (by positivity) hV (by norm_num : (2:ℕ) ≠ 0)]
    nlinarith
  rw [e]
  linarith"""

PR["y"] = """  intro m a q r hm hdom h2 h3 hp
  apply t_y_final
  · linarith
  · have : 0 < r := by linarith
    positivity
  · exact t_y_poly m a q r hm hdom h2 h3 hp"""

PR["x"] = """  intro m a q r hm hdom h2 h3 hp
  have hy := t_y_poly m a q r hm hdom h2 h3 hp
  have hr : 0 < r := by linarith
  have : 0 < 3 * (r ^ 2 + a ^ 2) * (r - m) := mul_pos (by positivity) (by linarith)
  apply t_x_final
  · exact hm
  · linarith
  · linarith
  · exact t_x_poly m a q r hm hdom h2 h3 hp"""

PR["z"] = """  intro m a q r hm hdom h2 h3 hp
  apply t_z_ratio
  · exact t_horizon_pos m a q hm
  · exact t_z_horizon m a q (r ^ 2 + a ^ 2) hm hdom (t_w_pos m a q r hm hdom h2 h3 hp) (t_z_poly m a q r hm hdom h2 h3 hp)"""

# parent: restricted-style steps only (intro / apply / exact / constructor)
PR["parent"] = """  intro m a q r hm hdom hp hmax
  constructor
  exact t_x m a q r hm hdom (t_ph_ge_2m m a q r hm hdom hp hmax) (t_ph_le_3m m a q r hm (t_ph_ge_2m m a q r hm hdom hp hmax) hp) hp
  constructor
  exact t_y m a q r hm hdom (t_ph_ge_2m m a q r hm hdom hp hmax) (t_ph_le_3m m a q r hm (t_ph_ge_2m m a q r hm hdom hp hmax) hp) hp
  exact t_z m a q r hm hdom (t_ph_ge_2m m a q r hm hdom hp hmax) (t_ph_le_3m m a q r hm (t_ph_ge_2m m a q r hm hdom hp hmax) hp) hp"""

PR["cubic-at-3m"] = """  intro m a q hm
  have e : (3 * m) ^ 3 - 3 * m * (3 * m) ^ 2 + (a ^ 2 + 2 * q ^ 2) * (3 * m) + a ^ 2 * m = m * (4 * a ^ 2 + 6 * q ^ 2) := by ring
  rw [e]
  positivity"""

PR["cubic-mono"] = """  intro m a q r s hm h2 hrs
  have e := t_cubic_diff m a q r s
  have hg : 0 < s ^ 2 + (r - 3 * m) * s + (r ^ 2 - 3 * m * r + a ^ 2 + 2 * q ^ 2) := by
    nlinarith [sq_nonneg a, sq_nonneg q, mul_pos (by linarith : (0:ℝ) < s - 2 * m) (by linarith : (0:ℝ) < s)]
  have := mul_pos (sub_pos.2 hrs) hg
  linarith"""

PR["root-ivt"] = """  intro m a q hm hdom
  have hc : ContinuousOn (fun x : ℝ => x ^ 3 - 3 * m * x ^ 2 + (a ^ 2 + 2 * q ^ 2) * x + a ^ 2 * m) (Set.Icc (2 * m) (3 * m)) := by
    fun_prop
  have h0 : (0:ℝ) ∈ Set.Icc ((2 * m) ^ 3 - 3 * m * (2 * m) ^ 2 + (a ^ 2 + 2 * q ^ 2) * (2 * m) + a ^ 2 * m) ((3 * m) ^ 3 - 3 * m * (3 * m) ^ 2 + (a ^ 2 + 2 * q ^ 2) * (3 * m) + a ^ 2 * m) :=
    ⟨t_cubic_at_2m m a q hm hdom, t_cubic_at_3m m a q hm.le⟩
  obtain ⟨r, ⟨h2, h3⟩, hr⟩ := intermediate_value_Icc (by linarith) hc h0
  exact ⟨r, h2, h3, hr⟩"""

PR["existence"] = """  intro m a q hm hdom
  obtain ⟨r, h2, _, hp⟩ := t_root_ivt m a q hm hdom
  refine ⟨r, hp, fun s hs => ?_⟩
  by_contra h
  push_neg at h
  have := t_cubic_mono m a q r s hm h2 h
  linarith"""

ORDER = ["cubic-diff", "quad-root", "cubic-2m-id", "cubic-at-2m", "ph-ge-2m", "le3m-id", "ph-le-3m",
         "y-id", "y-poly", "y-final", "y", "x-id", "x-poly", "x-final", "x", "w-id", "w-pos", "z-id", "z-poly",
         "horizon-id", "z-horizon", "horizon-pos", "z-ratio", "z", "parent",
         "cubic-at-3m", "cubic-mono", "root-ivt", "existence"]
assert sorted(ORDER) == sorted(ST), set(ST) ^ set(ORDER)
out = ["import Mathlib", "-- SCRATCH ONLY (full tactics). Generated by mk_lean.py from stmts.json. Not verification evidence.", ""]
for k in ORDER:
    out.append(f"theorem {n(k)} : {ST[k][1]} := by\n{PR[k]}\n")
out.append("#print axioms t_parent")
out.append("#print axioms t_existence")
(HERE / "Targets.lean").write_text("\n".join(out) + "\n")
print("wrote Targets.lean")
