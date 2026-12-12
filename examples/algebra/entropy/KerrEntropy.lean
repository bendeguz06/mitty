import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Sqrt

/-!
# The Kerr–de Sitter entropy inequality

Lu and Lü, arXiv:2507.17812v1, Appendix C (93).
The theorem appendixC repeats the proposed target from targets.py verbatim.
No physical assumptions about the interpretation of the variables enter this proof.
-/

noncomputable section
namespace KerrEntropy

def A (s t : ℝ) := 3*s*(1-t) + t + 3
def C (s t : ℝ) := 2*(s*t*(1-t) + t + 3)

def P (s t : ℝ) :=
  3*s^3*t*(t-3)*(t-1)^3 - 3*s^2*(t-1)^2*(2*t^3-7*t^2-30*t+27)
    + s*(t+3)^2*(3*t^3-26*t^2+41*t-18) + (t+1)*(t+3)^3

def bracket (s t : ℝ) :=
  2*(t+3)*A s t ^ 2 * Real.sqrt (C s t) + Real.sqrt (A s t) * P s t

/-- Bernstein expansion in s only, with the four coefficients factored in t. -/
theorem certificate (s t : ℝ) :
    2*(t+3)*A s t ^ 2 + P s t =
      (1-s)^3*(t+3)^4
      + s*(1-s)^2*(t+3)^2*(3*t^3 + 23*t*(1-t) + 24*t + 21)
      + s^2*(1-s)*4*(3-t)*(t+3)*(5*t*(1-t) + 21*t + 3)
      + s^3*8*t*(t-3)^2*(t+7) := by
  unfold A P
  ring

/-- The only zero on the closed square is the corner (1,0). -/
theorem bracket_pos {s t : ℝ} (hs : 0 ≤ s) (hs' : s ≤ 1) (ht : 0 ≤ t)
    (ht' : t ≤ 1) (hne : s ≠ 1 ∨ t ≠ 0) : 0 < bracket s t := by
  have h1 : 0 ≤ 1-s := sub_nonneg.mpr hs'
  have h2 : 0 ≤ 1-t := sub_nonneg.mpr ht'
  have h3 : 0 < 3-t := by linarith
  have ha : 0 < A s t := by unfold A; positivity
  have hac : A s t ≤ C s t := by
    unfold A C
    nlinarith [mul_nonneg (mul_nonneg hs ht) h2, mul_nonneg hs ht]
  have hp : 0 < 2*(t+3)*A s t ^ 2 + P s t := by
    rw [certificate]
    rcases lt_or_eq_of_le hs' with h | h
    · have : 0 < 1-s := sub_pos.mpr h
      positivity
    · subst s
      have : 0 < t := lt_of_le_of_ne ht (Ne.symm (hne.resolve_left (not_not.mpr rfl)))
      have hsq : 0 < (t-3)^2 := sq_pos_of_ne_zero (by linarith)
      positivity
  calc
    0 < Real.sqrt (A s t) * (2*(t+3)*A s t ^ 2 + P s t) :=
      mul_pos (Real.sqrt_pos_of_pos ha) hp
    _ = 2*(t+3)*A s t ^ 2 * Real.sqrt (A s t) + Real.sqrt (A s t)*P s t := by ring
    _ ≤ bracket s t := by
      unfold bracket
      exact add_le_add
        (mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt hac) (by positivity)) le_rfl

theorem corner : bracket 1 0 = 0 := by
  norm_num [bracket, A, C, P]
  ring

/-- Strict inequality on the plotted domain, including the zero-temperature edge. -/
theorem plotted {x y : ℝ} (hx : 0 ≤ x) (hx' : x ≤ 1) (hy : 0 < y) (hy' : y < 1) :
    0 < bracket (x^2) (y^2) :=
  bracket_pos (sq_nonneg _) (pow_le_one₀ hx hx') (sq_nonneg _) (pow_le_one₀ hy.le hy'.le)
    (.inr (pow_ne_zero 2 hy.ne'))

/-- Exact Appendix C target including the separate boundary equality. -/
theorem appendixC :
(fun Y : ℝ → ℝ → ℝ =>
  (∀ x y : ℝ, 0 ≤ x → x ≤ 1 → 0 < y → y < 1 → 0 ≤ Y x y) ∧ Y 1 0 = 0)
(fun x y =>
  2 * (y^2 + 3) * (3 * x^2 * (1 - y^2) + y^2 + 3)^2
    * Real.sqrt (-2 * x^2 * y^4 + 2 * (x^2 + 1) * y^2 + 6)
  + Real.sqrt (3 * x^2 * (1 - y^2) + y^2 + 3)
    * (3 * x^6 * y^2 * (y^2 - 3) * (y^2 - 1)^3
       - 3 * x^4 * (y^2 - 1)^2 * (2 * y^6 - 7 * y^4 - 30 * y^2 + 27)
       + x^2 * (y^2 + 3)^2 * (3 * y^6 - 26 * y^4 + 41 * y^2 - 18)
       + (y^2 + 1) * (y^2 + 3)^3)) := by
  constructor
  · intro x y hx hx' hy hy'
    have h := (plotted hx hx' hy hy').le
    unfold bracket A C P at h
    convert h using 1
    ring_nf
  · norm_num
    ring

end KerrEntropy

/-!
# Sharp rotating bound in intrinsic coordinates

Here u = g² S / π, w = (2πJ/S)² / (1-u) and x = √((1+w)/2).
The final section relates B and τ to the reduced temperature function and its
derivative. The physical interpretation and derivation from the metric are separate.
-/

namespace KerrSharp

def w (x : ℝ) := 2*x^2-1
def n (u x : ℝ) := 1-3*u-w x
def tau (u x : ℝ) := n u x / (2*x)
def B (u x : ℝ) :=
  ((3-4*u)*(w x)^2/(1-u) + 6*(1-2*u)*w x - (1+3*u))/(8*x^3)

def domain (u x : ℝ) : Prop := 0 ≤ u ∧ 0 < x ∧ 0 ≤ w x ∧ 0 ≤ n u x
def interior (u x : ℝ) : Prop := 0 < u ∧ 0 < x ∧ 0 < w x ∧ 0 < n u x

def gap (a b d u x : ℝ) := 1 - (B u x + a*tau u x + b*(tau u x)^2 + d*u)
def valid (a b d : ℝ) : Prop := ∀ u x : ℝ, interior u x → 0 ≤ gap a b d u x

private def poly (x : ℝ) := 61*x^2-23+(1-x)*(8*x^2+7)

theorem identity {u x : ℝ} (hu : 0 < 1-u) (hx : 0 < x) :
    8*x^3*(1-u)*gap (3/2) (3/8) (17/4) u x =
      (1-u)*((1-x)^3*(3*x^2+9*x+4) + u*(1-x)*poly x/2 + 9*u*x*n u x/4)
      + u^2*w x ^ 2 := by
  unfold gap B tau n w poly
  field_simp
  ring

/-- The scaled slope bound and its unique equality case. -/
theorem sharp {u x : ℝ} (h : domain u x) :
    B u x + 3/2*tau u x + 3/8*(tau u x)^2 + 17/4*u ≤ 1 ∧
    (B u x + 3/2*tau u x + 3/8*(tau u x)^2 + 17/4*u = 1 ↔ u = 0 ∧ x = 1) := by
  obtain ⟨hu,hx,hw,hn⟩ := h
  have hu' : 0 < 1-u := by unfold n at hn; linarith
  have hx' : 0 ≤ 1-x := by unfold n w at hn; nlinarith
  have hp : 0 < poly x := by
    have : 0 < 61*x^2-23 := by unfold w at hw; linarith
    unfold poly
    positivity
  have hscale : 0 < 8*x^3*(1-u) := by positivity
  have nonneg : 0 ≤ gap (3/2) (3/8) (17/4) u x := by
    rw [← mul_nonneg_iff_of_pos_left hscale, identity hu' hx]
    positivity
  refine ⟨sub_nonneg.mp nonneg, ?_⟩
  constructor
  · intro eq
    have hxe : x = 1 := by
      by_contra hne
      have hlt : 0 < 1-x := sub_pos.mpr (lt_of_le_of_ne (by linarith) hne)
      have hp' : 0 < 8*x^3*(1-u)*gap (3/2) (3/8) (17/4) u x := by
        rw [identity hu' hx]
        positivity
      unfold gap at hp'
      rw [eq, sub_self, mul_zero] at hp'
      exact lt_irrefl _ hp'
    subst x
    unfold n w at hn
    exact ⟨by linarith, rfl⟩
  · rintro ⟨rfl,rfl⟩
    norm_num [B, w, tau, n]

/-- Remove the positive denominators before taking one-sided limits. -/
private def cleared (a b d u x : ℝ) :=
  8*x^3*(1-u)*(1-d*u) - ((3-4*u)*w x ^ 2 + (1-u)*(6*(1-2*u)*w x-(1+3*u)))
    - (1-u)*(4*a*x^2*n u x + 2*b*x*n u x ^ 2)

private theorem cleared_nonneg {a b d u x : ℝ} (h : valid a b d) (hi : interior u x) :
    0 ≤ cleared a b d u x := by
  have hg := h u x hi
  obtain ⟨hu,hx,hw,hn⟩ := hi
  have hu' : 0 < 1-u := by unfold n at hn; linarith
  have he : cleared a b d u x = 8*x^3*(1-u)*gap a b d u x := by
    unfold cleared gap B tau
    field_simp
    ring
  rw [he]
  positivity

open Filter Topology

private theorem at_zero (f : ℝ → ℝ) (hc : Continuous f)
    (h : ∀ e : ℝ, 0 < e → e < 1/8 → 0 ≤ f e) : 0 ≤ f 0 := by
  apply ge_of_tendsto (tendsto_nhdsWithin_of_tendsto_nhds (s := Set.Ioi 0) (hc.tendsto 0))
  exact eventually_of_mem (Ioo_mem_nhdsGT (by norm_num : (0 : ℝ) < 1/8))
    (fun e he => h e he.1 he.2)

private theorem paths {e : ℝ} (he : 0 < e) (he' : e < 1/8) :
    interior (e^3) (1-e) ∧ interior e (1-e) := by
  have h3 : e^3 ≤ e := by
    have h2 : e^2 ≤ 1 := pow_le_one₀ he.le (by linarith)
    nlinarith
  have hw : 0 < w (1-e) := by unfold w; nlinarith
  have hn : 0 < n e (1-e) := by unfold n w; nlinarith
  exact ⟨⟨by positivity, by linarith, hw, by unfold n at *; linarith⟩,
    ⟨he, by linarith, hw, hn⟩⟩

/-- Each coefficient is separately maximal with the other two fixed.
The testing paths are strictly inside the positive-temperature de Sitter domain. -/
theorem optimal :
    (∀ a : ℝ, valid a (3/8) (17/4) → a ≤ 3/2) ∧
    (∀ b : ℝ, valid (3/2) b (17/4) → b ≤ 3/8) ∧
    (∀ d : ℝ, valid (3/2) (3/8) d → d ≤ 17/4) := by
  -- Divide the cleared residual by e, e² and e respectively. Lean checks
  -- each polynomial expansion before extending it to e = 0 by continuity.
  refine ⟨?_, ?_, ?_⟩
  · intro a ha
    let f := fun e : ℝ =>
      24-16*a + e*(40*a-60) + e^2*(46-20*a) + 13*e^3 + e^4*(-28*a-22)
      + e^5*(20*a-99/4) + e^6*(16*a-137/4) + e^7*(102-12*a) - 145*e^8/4 - 27*e^9/4
    have hh : 0 ≤ f 0 := by
      refine at_zero f (by unfold f; fun_prop) ?_
      intro e he he'
      have hid : e*f e = cleared a (3/8) (17/4) (e^3) (1-e) := by
        unfold f cleared n w
        ring
      rw [← mul_nonneg_iff_of_pos_left he, hid]
      exact cleared_nonneg ha (paths he he').1
    norm_num [f] at hh
    linarith
  · intro b hb
    let f := fun e : ℝ =>
      12-32*b + e*(64*b-8) + e^2*(8*b+10) + e^3*(-32*b-52) + e^4*(27-58*b)
      + e^5*(10*b-14) + e^6*(64*b+60) + e^7*(-6*b-34) - 18*b*e^8
    have hh : 0 ≤ f 0 := by
      refine at_zero f (by unfold f; fun_prop) ?_
      intro e he he'
      have hid : e^2*f e = cleared (3/2) b (17/4) (e^3) (1-e) := by
        unfold f cleared n w
        ring
      rw [← mul_nonneg_iff_of_pos_left (pow_pos he 2), hid]
      exact cleared_nonneg hb (paths he he').1
    norm_num [f] at hh
    linarith
  · intro d hd
    let f := fun e : ℝ =>
      34-8*d + e*(32*d-455/4) + e^2*(261/2-48*d) + e^3*(32*d-239/4)
      + e^4*(13-8*d) - 3*e^5
    have hh : 0 ≤ f 0 := by
      refine at_zero f (by unfold f; fun_prop) ?_
      intro e he he'
      have hid : e*f e = cleared (3/2) (3/8) d e (1-e) := by
        unfold f cleared n w
        ring
      rw [← mul_nonneg_iff_of_pos_left he, hid]
      exact cleared_nonneg hd (paths he he').2
    norm_num [f] at hh
    linarith

end KerrSharp

/-!
# The heat-capacity pole at fixed nonzero angular momentum

With g > 0 fixed use u = g² S / π, q = (2g² J)², T = 4π T_physical / g.
The input is the explicit temperature function. See also Anninos and Anous,
arXiv:1002.1717, Section 3 and Appendix A. The open event horizon
condition is 0 < u < 1/3 and q < edge u. Units and the physical identification
of the horizon are outside this theorem.
-/

namespace KerrPole
open Set Filter Topology

def edge (u : ℝ) := u^2*(1-u)*(1-3*u)
def spin (q u : ℝ) := q/(u^2*(1-u))
def T (q u : ℝ) := (1-3*u-spin q u)/Real.sqrt (u*(1+spin q u))
def D (q u : ℝ) := 2*Real.sqrt (u*(1+spin q u)) ^ 3
def N (q u : ℝ) :=
  (3-4*u)/(1-u)*spin q u ^ 2 + 6*(1-2*u)*spin q u - (1+3*u)
def allowed (q u : ℝ) : Prop := u ∈ Ioo (0 : ℝ) (1/3) ∧ q < edge u

private def turn (u : ℝ) := 1-6*u+6*u^2
private def band := Ioo (0 : ℝ) (1/3)

private theorem turn_anti : StrictAntiOn turn (Icc 0 (1/3)) := by
  intro u hu v hv huv
  unfold turn
  nlinarith [mul_pos (sub_pos.mpr huv) (show 0 < 1-u-v by linarith [hu.2,hv.2])]

private theorem edge_deriv (u : ℝ) : HasDerivAt edge (2*u*turn u) u := by
  have h := hasDerivAt_id' u
  apply (((h.fun_pow 2).mul (h.const_sub 1)).mul ((h.const_mul 3).const_sub 1)).congr_deriv
  unfold turn
  norm_num
  ring

private theorem peak :
    ∃ c ∈ band, turn c = 0 ∧ StrictMonoOn edge (Icc 0 c) ∧ StrictAntiOn edge (Icc c (1/3)) := by
  have ht : Continuous turn := by unfold turn; fun_prop
  obtain ⟨c,hc,hzero⟩ := intermediate_value_Icc' (by norm_num : (0:ℝ) ≤ 1/3)
    ht.continuousOn (show (0:ℝ) ∈ Icc (turn (1/3)) (turn 0) by
      constructor <;> norm_num [turn])
  have hc0 : 0 < c := lt_of_le_of_ne hc.1 (by rintro rfl; norm_num [turn] at hzero)
  have hc1 : c < 1/3 := lt_of_le_of_ne hc.2 (by
    intro he; rw [he] at hzero; norm_num [turn] at hzero)
  have he : Continuous edge := by unfold edge; fun_prop
  refine ⟨c, ⟨hc0,hc1⟩, hzero, ?_, ?_⟩
  · apply strictMonoOn_of_deriv_pos (convex_Icc _ _) he.continuousOn
    rw [interior_Icc]
    intro u hu
    rw [(edge_deriv u).deriv]
    have h := turn_anti (show u ∈ Icc 0 (1/3) from ⟨hu.1.le, (hu.2.trans hc1).le⟩) hc hu.2
    rw [hzero] at h
    exact mul_pos (mul_pos (by norm_num) hu.1) h
  · apply strictAntiOn_of_deriv_neg (convex_Icc _ _) he.continuousOn
    rw [interior_Icc]
    intro u hu
    rw [(edge_deriv u).deriv]
    have hu0 := hc0.trans hu.1
    have h := turn_anti hc (show u ∈ Icc 0 (1/3) from ⟨hu0.le, hu.2.le⟩) hu.1
    rw [hzero] at h
    exact mul_neg_of_pos_of_neg (mul_pos (by norm_num) hu0) h

private theorem spin_pos {q u : ℝ} (hq : 0 < q) (hu : u ∈ band) : 0 < spin q u := by
  have h0 := hu.1
  have h1 : 0 < 1-u := by linarith [hu.2]
  unfold spin
  positivity

private def ds (q u : ℝ) := spin q u*(3*u-2)/(u*(1-u))

private theorem spin_deriv (q : ℝ) {u : ℝ} (hu : u ∈ band) :
    HasDerivAt (spin q) (ds q u) u := by
  have h0 := hu.1
  have h1 : 0 < 1-u := by linarith [hu.2]
  have h := hasDerivAt_id' u
  have hg := (h.fun_pow 2).mul (h.const_sub 1)
  apply ((hasDerivAt_const u q).div hg (by change u^2*(1-u) ≠ 0; positivity)).congr_deriv
  unfold ds spin
  simp only [Pi.mul_apply]
  norm_num
  field_simp
  ring

private theorem numerator_deriv {q u : ℝ} (hq : 0 < q) (hu : u ∈ band) :
    ∃ m : ℝ, HasDerivAt (N q) m u ∧ m < 0 := by
  have h0 := hu.1
  have h1 : 0 < 1-u := by linarith [hu.2]
  have h := hasDerivAt_id' u
  have hw := spin_pos hq hu
  have hd : ds q u < 0 :=
    div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hw (by linarith [hu.2])) (by positivity)
  have hs := spin_deriv q hu
  have hcoef : HasDerivAt (fun t : ℝ => (3-4*t)/(1-t)) (-1/(1-u)^2) u := by
    apply (((h.const_mul 4).const_sub 3).div (h.const_sub 1) h1.ne').congr_deriv
    ring
  have ht := ((h.const_mul 2).const_sub 1).const_mul 6
  have hf := ((hcoef.mul (hs.fun_pow 2)).add (ht.mul hs)).sub ((h.const_mul 3).const_add 1)
  refine ⟨_, hf, ?_⟩
  norm_num
  have ha : 0 < 3-4*u := by linarith [hu.2]
  have hb : 0 < 1-2*u := by linarith [hu.2]
  have g1 := mul_neg_of_neg_of_pos (show -1/(1-u)^2 < 0 by
    exact div_neg_of_neg_of_pos (by norm_num) (by positivity)) (pow_pos hw 2)
  have g2 := mul_neg_of_pos_of_neg (div_pos ha h1)
    (mul_neg_of_pos_of_neg (show 0 < 2*spin q u by positivity) hd)
  have g3 := mul_neg_of_pos_of_neg (show 0 < 6*(1-2*u) by positivity) hd
  linarith

private theorem numerator_anti {q : ℝ} (hq : 0 < q) : StrictAntiOn (N q) band := by
  refine strictAntiOn_of_deriv_neg (convex_Ioo _ _) ?_ ?_
  · intro u hu
    obtain ⟨_,h,_⟩ := numerator_deriv hq hu
    exact h.continuousAt.continuousWithinAt
  · rw [interior_Ioo]
    intro u hu
    obtain ⟨_,h,hn⟩ := numerator_deriv hq hu
    rwa [h.deriv]

private theorem edge_N {u : ℝ} (hu : u ∈ band) :
    N (edge u) u = 4*(2-3*u)/(1-u)*turn u := by
  have h0 := hu.1
  have h1 : 0 < 1-u := by linarith [hu.2]
  unfold N spin edge turn
  field_simp
  ring

/-- Every charge admitting a positive-temperature state has an interior zero. -/
private theorem crossing {q : ℝ} (hq : 0 < q) (ha : ∃ u, allowed q u) :
    ∃ p, allowed q p ∧ N q p = 0 := by
  obtain ⟨c,hc,hc0,hl,hr⟩ := peak
  have hc' : c ∈ Icc (0:ℝ) (1/3) := ⟨hc.1.le, hc.2.le⟩
  have hmax : q < edge c := by
    obtain ⟨u,hu,hqu⟩ := ha
    rcases le_total u c with h|h
    · exact lt_of_lt_of_le hqu (hl.monotoneOn ⟨hu.1.le,h⟩ ⟨hc.1.le,le_rfl⟩ h)
    · exact lt_of_lt_of_le hqu (hr.antitoneOn ⟨le_rfl,hc.2.le⟩ ⟨h,hu.2.le⟩ h)
  have he : Continuous edge := by unfold edge; fun_prop
  obtain ⟨l,hlm,hlq⟩ := intermediate_value_Icc hc.1.le he.continuousOn
    (show q ∈ Icc (edge 0) (edge c) from ⟨by simpa [edge] using hq.le, hmax.le⟩)
  obtain ⟨r,hrm,hrq⟩ := intermediate_value_Icc' hc.2.le he.continuousOn
    (show q ∈ Icc (edge (1/3)) (edge c) from ⟨by norm_num [edge]; exact hq.le, hmax.le⟩)
  have l0 : 0 < l := lt_of_le_of_ne hlm.1 (by
    intro h; rw [← h] at hlq; norm_num [edge] at hlq; linarith)
  have lc : l < c := lt_of_le_of_ne hlm.2 (by
    intro h; rw [h] at hlq; linarith)
  have cr : c < r := lt_of_le_of_ne hrm.1 (by
    intro h; rw [← h] at hrq; linarith)
  have r1 : r < 1/3 := lt_of_le_of_ne hrm.2 (by
    intro h; rw [h] at hrq; norm_num [edge] at hrq; linarith)
  have sub : Icc l r ⊆ band :=
    fun _ h => ⟨lt_of_lt_of_le l0 h.1, lt_of_le_of_lt h.2 r1⟩
  have lpos : 0 < N q l := by
    rw [←hlq, edge_N ⟨l0, lc.trans hc.2⟩]
    have ht := turn_anti (show l ∈ Icc 0 (1/3) from ⟨l0.le,(lc.trans hc.2).le⟩) hc' lc
    rw [hc0] at ht
    exact mul_pos (div_pos (by linarith [hc.2]) (by linarith [hc.2])) ht
  have rneg : N q r < 0 := by
    rw [←hrq, edge_N ⟨hc.1.trans cr, r1⟩]
    have ht := turn_anti hc' (show r ∈ Icc 0 (1/3) from ⟨(hc.1.trans cr).le,r1.le⟩) cr
    rw [hc0] at ht
    exact mul_neg_of_pos_of_neg (div_pos (by linarith) (by linarith)) ht
  have hn : ContinuousOn (N q) (Icc l r) := by
    intro u hu
    obtain ⟨_,h,_⟩ := numerator_deriv hq (sub hu)
    exact h.continuousAt.continuousWithinAt
  obtain ⟨p,hp,hz⟩ := intermediate_value_Icc' (lc.trans cr).le hn
    (show (0:ℝ) ∈ Icc (N q r) (N q l) from ⟨rneg.le,lpos.le⟩)
  have lp := lt_of_le_of_ne hp.1 (by intro e; rw [e] at lpos; linarith)
  have pr := lt_of_le_of_ne hp.2 (by intro e; rw [←e] at rneg; linarith)
  refine ⟨p, ⟨sub hp, ?_⟩, hz⟩
  rcases le_total p c with h|h
  · rw [←hlq]
    exact hl hlm ⟨(l0.trans lp).le,h⟩ lp
  · rw [←hrq]
    exact hr ⟨h,(pr.trans r1).le⟩ hrm pr

private theorem D_pos {q u : ℝ} (hq : 0 < q) (hu : u ∈ band) : 0 < D q u := by
  have hw := spin_pos hq hu
  have h0 := hu.1
  unfold D
  positivity

/-- Differentiate the actual reduced temperature at fixed q. -/
theorem temperature_deriv {q u : ℝ} (hq : 0 ≤ q) (hu : u ∈ Ioo (0:ℝ) (1/3)) :
    HasDerivAt (T q) (N q u / D q u) u := by
  have h0 := hu.1
  have h1 : 0 < 1-u := by linarith [hu.2]
  have hw : 0 ≤ spin q u := by unfold spin; positivity
  have h := hasDerivAt_id' u
  have hs := spin_deriv q hu
  have hn := ((h.const_mul 3).const_sub 1).sub hs
  have hrad : 0 < u*(1+spin q u) := by positivity
  have hsqrt := Real.sqrt_pos_of_pos hrad
  have hd := (h.mul (hs.const_add 1)).sqrt hrad.ne'
  apply (hn.div hd hsqrt.ne').congr_deriv
  simp only [Pi.sub_apply, Pi.mul_apply]
  unfold N D ds
  field_simp
  rw [Real.sq_sqrt hrad.le]
  ring

private theorem T_pos {q u : ℝ} (hq : 0 < q) (hu : allowed q u) : 0 < T q u := by
  have hu0 := hu.1.1
  have hu1 : 0 < 1-u := by linarith [hu.1.2]
  have hw := spin_pos hq hu.1
  have he : spin q u < 1-3*u := by
    rw [spin, div_lt_iff₀ (by positivity)]
    simpa only [edge, mul_comm (1-3*u)] using hu.2
  exact div_pos (sub_pos.mpr he) (Real.sqrt_pos_of_pos (by positivity))

/-- Reduced heat capacity. Only its punctured limit is used at a pole. -/
def capacity (q u : ℝ) := T q u / deriv (T q) u

private theorem simple {q p : ℝ} (hq : 0 < q) (hp : allowed q p) (hz : N q p = 0) :
    ∃ r : ℝ, r < 0 ∧
      Tendsto (fun u => (u-p)*capacity q u) (𝓝[≠] p) (𝓝 r) := by
  obtain ⟨m,hm,hneg⟩ := numerator_deriv hq hp.1
  have hd : ContinuousAt (D q) p := by
    have hs := (spin_deriv q hp.1).continuousAt
    unfold D
    fun_prop
  have hc := (temperature_deriv hq.le hp.1).continuousAt.mul hd
  refine ⟨T q p * D q p / m,
    div_neg_of_pos_of_neg (mul_pos (T_pos hq hp) (D_pos hq hp.1)) hneg, ?_⟩
  have lim := hc.continuousWithinAt.tendsto.div
    (hasDerivAt_iff_tendsto_slope.mp hm) hneg.ne
  refine lim.congr' ?_
  filter_upwards [mem_nhdsWithin_of_mem_nhds (Ioo_mem_nhds hp.1.1 hp.1.2)] with u hu
  simp only [Pi.div_apply, slope_def_field, hz, sub_zero, capacity,
    (temperature_deriv hq.le hu).deriv, div_div_eq_mul_div]
  ring

/-- Precisely one zero of the fixed-charge slope, with a strict maximum of T
and a simple pole of the capacity with negative residue. -/
theorem pole {q : ℝ} (hq : 0 < q) (ha : ∃ u, allowed q u) :
    ∃ p, allowed q p ∧ deriv (T q) p = 0 ∧
      (∀ u, allowed q u → u < p → 0 < deriv (T q) u) ∧
      (∀ u, allowed q u → p < u → deriv (T q) u < 0) ∧
      (∀ u, allowed q u → u ≠ p → T q u < T q p) ∧
      ∃ r : ℝ, r < 0 ∧ Tendsto (fun u => (u-p)*capacity q u) (𝓝[≠] p) (𝓝 r) := by
  obtain ⟨p,hp,hz⟩ := crossing hq ha
  have hleft : ∀ u ∈ band, u < p → 0 < deriv (T q) u := by
    intro u hu hup
    rw [(temperature_deriv hq.le hu).deriv]
    exact div_pos (hz ▸ numerator_anti hq hu hp.1 hup) (D_pos hq hu)
  have hright : ∀ u ∈ band, p < u → deriv (T q) u < 0 := by
    intro u hu hpu
    rw [(temperature_deriv hq.le hu).deriv]
    exact div_neg_of_neg_of_pos (hz ▸ numerator_anti hq hp.1 hu hpu) (D_pos hq hu)
  refine ⟨p, hp, by rw [(temperature_deriv hq.le hp.1).deriv, hz, zero_div],
    fun u hu => hleft u hu.1, fun u hu => hright u hu.1, ?_, simple hq hp hz⟩
  intro u hu hne
  rcases lt_or_gt_of_ne hne with h|h
  · have sub : Icc u p ⊆ band := fun _ hv =>
      ⟨lt_of_lt_of_le hu.1.1 hv.1,lt_of_le_of_lt hv.2 hp.1.2⟩
    have hmono : StrictMonoOn (T q) (Icc u p) := by
      apply strictMonoOn_of_deriv_pos (convex_Icc _ _)
      · exact fun v hv => (temperature_deriv hq.le (sub hv)).continuousAt.continuousWithinAt
      · rw [interior_Icc]
        exact fun v hv => hleft v (sub (Ioo_subset_Icc_self hv)) hv.2
    exact hmono (left_mem_Icc.mpr h.le) (right_mem_Icc.mpr h.le) h
  · have sub : Icc p u ⊆ band := fun _ hv =>
      ⟨lt_of_lt_of_le hp.1.1 hv.1,lt_of_le_of_lt hv.2 hu.1.2⟩
    have hmono : StrictAntiOn (T q) (Icc p u) := by
      apply strictAntiOn_of_deriv_neg (convex_Icc _ _)
      · exact fun v hv => (temperature_deriv hq.le (sub hv)).continuousAt.continuousWithinAt
      · rw [interior_Icc]
        exact fun v hv => hright v (sub (Ioo_subset_Icc_self hv)) hv.1
    exact hmono (left_mem_Icc.mpr h.le) (right_mem_Icc.mpr h.le) h

end KerrPole

/-!
# From the temperature derivative to the sharp estimate

The following results apply to the derivative of the reduced T.
Here √(u/2) T and u √(u/2) T' are the dimensionless temperature and slope.
-/
namespace KerrPole
open KerrSharp

def normalized (q u : ℝ) := Real.sqrt (u/2) * T q u
def slopeB (q u : ℝ) := u * Real.sqrt (u/2) * deriv (T q) u

theorem reduction {q u x : ℝ} (hq : 0 ≤ q) (hu : allowed q u) (hx : 0 < x)
    (hw : spin q u = w x) :
    normalized q u = tau u x ∧ slopeB q u = B u x := by
  have h0 := hu.1.1
  have h1 : 0 < 1-u := by linarith [hu.1.2]
  have hr : 0 < Real.sqrt (u/2) := by positivity
  have hr2 : Real.sqrt (u/2)^2 = u/2 := Real.sq_sqrt (by positivity)
  have he : Real.sqrt (u*(1+spin q u)) = 2*Real.sqrt (u/2)*x := by
    rw [hw, show u*(1+w x) = (2*Real.sqrt (u/2)*x)^2 by
      unfold w
      rw [mul_pow, mul_pow, hr2]
      ring]
    exact Real.sqrt_sq (by positivity)
  constructor
  · unfold normalized T tau n
    rw [he, hw]
    field_simp
  · unfold slopeB B
    rw [(temperature_deriv hq hu.1).deriv]
    unfold N D
    rw [he, hw]
    field_simp
    rw [hr2]
    ring

/-- The normalized inequality is strict for g > 0 and T > 0, even at q = 0. -/
theorem bound {q u : ℝ} (hq : 0 ≤ q) (hu : allowed q u) :
    slopeB q u + 3/2*normalized q u + 3/8*(normalized q u)^2 + 17/4*u < 1 := by
  have h0 := hu.1.1
  have h1 : 0 < 1-u := by linarith [hu.1.2]
  have hw : 0 ≤ spin q u := by unfold spin; positivity
  let x := Real.sqrt ((1+spin q u)/2)
  have hx : 0 < x := by unfold x; positivity
  have he : spin q u = w x := by
    unfold w x
    rw [Real.sq_sqrt (by positivity)]
    ring
  have hn : 0 < n u x := by
    rw [n, ← he, sub_pos, spin, div_lt_iff₀ (by positivity)]
    simpa only [edge, mul_comm (1-3*u)] using hu.2
  have hd : domain u x := ⟨h0.le,hx,he ▸ hw,hn.le⟩
  obtain ⟨ht,hb⟩ := reduction hq hu hx he
  rw [hb,ht]
  exact lt_of_le_of_ne (sharp hd).1 (fun hh => h0.ne' ((sharp hd).2.mp hh).1)

/-- Test any proposed improvement using only nonzero spins, g > 0 and T > 0. -/
def holds (a b d : ℝ) : Prop :=
  ∀ q u : ℝ, 0 < q → allowed q u →
    slopeB q u + a*normalized q u + b*(normalized q u)^2 + d*u ≤ 1

private theorem to_valid {a b d : ℝ} (h : holds a b d) : valid a b d := by
  intro u x hi
  obtain ⟨hu,hx,hw,hn⟩ := hi
  unfold n at hn
  have hu1 : u < 1/3 := by linarith
  have h1 : 0 < 1-u := by linarith
  let q := u^2*(1-u)*w x
  have hq : 0 < q := by unfold q; positivity
  have ha : allowed q u := ⟨⟨hu,hu1⟩,mul_lt_mul_of_pos_left
    (show w x < 1-3*u by linarith) (by positivity)⟩
  have he : spin q u = w x := by
    unfold spin q
    field_simp
  obtain ⟨ht,hb⟩ := reduction hq.le ha hx he
  have hbound := h q u hq ha
  rw [ht,hb] at hbound
  exact sub_nonneg.mpr hbound

theorem sharp_constants :
    (∀ a : ℝ, holds a (3/8) (17/4) → a ≤ 3/2) ∧
    (∀ b : ℝ, holds (3/2) b (17/4) → b ≤ 3/8) ∧
    (∀ d : ℝ, holds (3/2) (3/8) d → d ≤ 17/4) :=
  ⟨fun a h => optimal.1 a (to_valid h), fun b h => optimal.2.1 b (to_valid h),
   fun d h => optimal.2.2 d (to_valid h)⟩

end KerrPole
