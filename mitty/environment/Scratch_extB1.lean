import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Order.Compact
set_option autoImplicit false

def Target_1e2861abc211277e7dc255bd3c6a210367b16e5b51a271eb860d5086253bf334.goal : Prop := ∀ M a Q Q2 r T p : ℝ, 0 < p → 0 < r → Q ^ 2 < Q2 ^ 2 → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → 0 < r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q2 ^ 2) * (T - 2 * p * a) ^ 2
theorem Mitty_1e2861abc211277e7dc255bd3c6a210367b16e5b51a271eb860d5086253bf334.result : Target_1e2861abc211277e7dc255bd3c6a210367b16e5b51a271eb860d5086253bf334.goal := sorry

def Target_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f.goal : Prop := ∀ M a Q r p : ℝ, 0 < M → 0 < p → Q ^ 2 ≤ M ^ 2 → M ≤ r → r ^ 2 * (0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (0 - 2 * p * a) ^ 2 < 0
theorem Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f.result : Target_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f.goal := sorry

def Target_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f.goal : Prop := ∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < 3 * M ∧ 0 < (3 * M) ^ 2 * ((20 * p * M) ^ 2 - 4 * p ^ 2 * ((3 * M) ^ 2 + a ^ 2)) - (2 * M * (3 * M) - Q ^ 2) * ((20 * p * M) - 2 * p * a) ^ 2
theorem Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f.result : Target_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f.goal := sorry

def Target_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c.goal : Prop := ∀ M a Q p : ℝ, 0 < M → 0 < p → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∃ r0 T0 : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r0 ∧ 0 < T0 ∧ 0 ≤ r0 ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a ^ 2)) - (2 * M * r0 - Q ^ 2) * (T0 - 2 * p * a) ^ 2 ∧ ∀ r T : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) ≤ r → 0 < T → 0 ≤ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 → T0 ≤ T
theorem Mitty_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c.result : Target_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c.goal := sorry

def Target_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1.goal : Prop := ∀ (S1 S2 : Set ℝ) (t0 t1 : ℝ), (∃ t : ℝ, t ∈ S1) → (∀ t : ℝ, t ∈ S1 → t0 ≤ t) → (∀ t : ℝ, t ∈ S2 → 0 ≤ t) → t1 ∈ S2 → t1 < t0 → sInf S2 < sInf S1
theorem Mitty_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1.result : Target_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1.goal := sorry

def Target_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e.goal : Prop := ∀ M a Q r T p : ℝ, r ≠ 0 → (-(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * p * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * p ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0 ↔ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 = 0)
theorem Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e.result : Target_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e.goal := sorry

def Target_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204.goal : Prop := ∀ M a Q r p T1 : ℝ, 0 ≤ T1 → r ^ 2 * (0 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (0 - 2 * p * a) ^ 2 < 0 → 0 < r ^ 2 * (T1 ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T1 - 2 * p * a) ^ 2 → ∃ T : ℝ, 0 < T ∧ T < T1 ∧ r ^ 2 * (T ^ 2 - 4 * p ^ 2 * (r ^ 2 + a ^ 2)) - (2 * M * r - Q ^ 2) * (T - 2 * p * a) ^ 2 = 0
theorem Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204.result : Target_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204.goal := sorry

def Target_b60e1cd040a8694a179a21fdae1d2b4195710f73e26354c55b287ccfe2638739.goal : Prop := ∀ M a Q a2 Q2 : ℝ, 0 ≤ M ^ 2 - a2 ^ 2 - Q2 ^ 2 → M ^ 2 - a2 ^ 2 - Q2 ^ 2 < M ^ 2 - a ^ 2 - Q ^ 2 → M + Real.sqrt (M ^ 2 - a2 ^ 2 - Q2 ^ 2) < M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2)
theorem Mitty_b60e1cd040a8694a179a21fdae1d2b4195710f73e26354c55b287ccfe2638739.result : Target_b60e1cd040a8694a179a21fdae1d2b4195710f73e26354c55b287ccfe2638739.goal := sorry

def G0 : Prop := ∀ M a Q Q2 : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → a ^ 2 + Q2 ^ 2 ≤ M ^ 2 → Q ^ 2 < Q2 ^ 2 → sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q2 ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q2 ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q2 ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q2 ^ 2) / r ^ 2) = 0} < sInf {T : ℝ | ∃ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r ∧ 0 < T ∧ -(1 - (2 * M * r - Q ^ 2) / r ^ 2) * T ^ 2 - 4 * (Real.pi) * a * (2 * M * r - Q ^ 2) / r ^ 2 * T + 4 * (Real.pi) ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * (2 * M * r - Q ^ 2) / r ^ 2) = 0}
theorem main0 : G0 := by
  intro M a Q Q2 hM ha hK hK2 hQQ
  apply «Exists».«elim» ( «Mitty_2b0628dceeaed1173dc20a19e52a490c79850aba07a1fb1cae428ae5f6c2a25c».«result» «M» «a» «Q» «Real».«pi» «hM» «Real».«pi_pos» «hK» )
  intro r0 h
  apply «Exists».«elim» «h»
  intro T0 hT
  apply «Exists».«elim» ( «Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204».«result» «M» «a» «Q2» «r0» «Real».«pi» «T0» ( «le_of_lt» ( «And».«left» ( «And».«right» «hT» ) ) ) ( «Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f».«result» «M» «a» «Q2» «r0» «Real».«pi» «hM» «Real».«pi_pos» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «hK2» ) ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «And».«left» «hT» ) ) ) ( «Mitty_1e2861abc211277e7dc255bd3c6a210367b16e5b51a271eb860d5086253bf334».«result» «M» «a» «Q» «Q2» «r0» «T0» «Real».«pi» «Real».«pi_pos» ( «lt_of_lt_of_le» «hM» ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «And».«left» «hT» ) ) ) «hQQ» ( «And».«left» ( «And».«right» ( «And».«right» «hT» ) ) ) ) )
  intro T1 hT1
  apply «Exists».«elim» ( «Mitty_8a5eb2c7d70b6b8e2a5bfe8dd48b33343d292f120a81523626649f6a6c1ac204».«result» «M» «a» «Q» ( «HMul».«hMul» 3 «M» ) «Real».«pi» ( «HMul».«hMul» ( «HMul».«hMul» 20 «Real».«pi» ) «M» ) ( «le_of_lt» ( «mul_pos» ( «mul_pos» «Nat».«ofNat_pos» «Real».«pi_pos» ) «hM» ) ) ( «Mitty_204c8dcdada0399abae530067bc4ec6b055a50152f89c414f6a314c3d19ff27f».«result» «M» «a» «Q» ( «HMul».«hMul» 3 «M» ) «Real».«pi» «hM» «Real».«pi_pos» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «hK» ) ( «le_of_lt» ( «lt_of_sub_pos» ( «lt_of_lt_of_eq» ( «add_pos» «hM» «hM» ) ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «M» ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) «rfl» ) ) ) ) ) ( «And».«right» ( «Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f».«result» «M» «a» «Q» «Real».«pi» «hM» «Real».«pi_pos» «hK» ) ) )
  intro Tw hTw
  apply «Mitty_38020de725bf3ae4f11f2b0f6e8f05498e916a78faf2d899e988846a70542ab1».«result»
  exact «Exists».«intro» «Tw» ( «Exists».«intro» ( «HMul».«hMul» 3 «M» ) ( «And».«intro» ( «And».«left» ( «Mitty_291b6227fdfcc536b95b63122d6d49d89e829c4ba5647c17ecfb2aa597c7135f».«result» «M» «a» «Q» «Real».«pi» «hM» «Real».«pi_pos» «hK» ) ) ( «And».«intro» ( «And».«left» «hTw» ) ( «Iff».«mpr» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q» ( «HMul».«hMul» 3 «M» ) «Tw» «Real».«pi» ( «ne_of_gt» ( «lt_trans» «hM» ( «lt_of_sub_pos» ( «lt_of_lt_of_eq» ( «add_pos» «hM» «hM» ) ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«leaf» «M» ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) «rfl» ) ) ) ) ) ) ( «And».«right» ( «And».«right» «hTw» ) ) ) ) ) )
  intro t ht
  apply «Exists».«elim» «ht»
  intro r hr
  exact «And».«right» ( «And».«right» ( «And».«right» «hT» ) ) «r» «t» ( «le_of_lt» ( «And».«left» «hr» ) ) ( «And».«left» ( «And».«right» «hr» ) ) ( «le_of_eq» ( «Eq».«symm» ( «Iff».«mp» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q» «r» «t» «Real».«pi» ( «ne_of_gt» ( «lt_of_lt_of_le» «hM» ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «le_of_lt» ( «And».«left» «hr» ) ) ) ) ) ) ( «And».«right» ( «And».«right» «hr» ) ) ) ) )
  intro t ht
  apply «Exists».«elim» «ht»
  intro r hr
  exact «le_of_lt» ( «And».«left» ( «And».«right» «hr» ) )
  exact «Exists».«intro» «r0» ( «And».«intro» ( «lt_of_lt_of_le» ( «Mitty_b60e1cd040a8694a179a21fdae1d2b4195710f73e26354c55b287ccfe2638739».«result» «M» «a» «Q» «a» «Q2» ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «hK2» ) ) ( «sub_lt_sub_left» «hQQ» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ) ) ( «And».«left» «hT» ) ) ( «And».«intro» ( «And».«left» «hT1» ) ( «Iff».«mpr» ( «Mitty_4e0556e378aff69f1f112acba5e4d1a6989c4d5754a067f727a98132a0707a5e».«result» «M» «a» «Q2» «r0» «T1» «Real».«pi» ( «ne_of_gt» ( «lt_of_lt_of_le» «hM» ( «le_trans» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «M» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «Q» 2 ) ) ) ) ( «And».«left» «hT» ) ) ) ) ) ( «And».«right» ( «And».«right» «hT1» ) ) ) ) )
  exact «And».«left» ( «And».«right» «hT1» )
#print axioms main0

