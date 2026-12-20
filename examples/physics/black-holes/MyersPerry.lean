import Init
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/- Mitty · Myers–Perry counterexample · Lean 4.24.0
   Verified targets and proofs from the first-physics-result checkpoint.
   https://github.com/bendeguz06/mitty/tree/first-physics-result/problems/myers-perry-single-spin-thermo-volumetric-inequality/lean/verified -/

set_option autoImplicit false

-- volume-factor · statement
def Target_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053.goal : Prop := (((1:ℝ) ^ 2 + 10 ^ 2) * (1 + 10 ^ 2 / ((((6:ℕ):ℝ) - 2) * (1:ℝ) ^ 2)) = 2626)

-- sum-of-squares · statement
def Target_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea.goal : Prop := ((1:ℝ) ^ 2 + 10 ^ 2 = 101)

-- certificate · statement
def Target_16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b.goal : Prop := ((101:Nat) ^ 5 < 2626 ^ 3)

-- volume-base · statement
def Target_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c.goal : Prop := (∀ 𝒜 : ℝ, 0 < 𝒜 → (((6:ℕ):ℝ) - 1) * ((𝒜 * ((1:ℝ) ^ 2 + 10 ^ 2) * (1:ℝ) ^ (((6:ℕ):ℝ) - 4)) * 1 / (((6:ℕ):ℝ) - 1) * (1 + 10 ^ 2 / ((((6:ℕ):ℝ) - 2) * (1:ℝ) ^ 2))) / 𝒜 = 2626)

-- root-comparison · statement
def Target_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7.goal : Prop := ((101:ℝ) ^ ((3:ℕ):ℝ)⁻¹ < (2626:ℝ) ^ ((5:ℕ):ℝ)⁻¹)

-- parent · statement
def Target_b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9.goal : Prop := (∃ D : ℕ, 6 ≤ D ∧ ∃ r a : ℝ, 0 < r ∧ 0 < (((D:ℝ) - 3) * r ^ 2 + ((D:ℝ) - 5) * a ^ 2) / (4 * Real.pi * r * (r ^ 2 + a ^ 2)) ∧ ∀ 𝒜 : ℝ, 0 < 𝒜 → 0 < 𝒜 * ((D:ℝ) - 2) / (16 * Real.pi) * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 5) ∧ ¬ ((16 * Real.pi * (𝒜 * ((D:ℝ) - 2) / (16 * Real.pi) * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 5)) / (((D:ℝ) - 2) * 𝒜)) ^ (1 / ((D:ℝ) - 3)) ≥ (((D:ℝ) - 1) * ((𝒜 * (r ^ 2 + a ^ 2) * r ^ ((D:ℝ) - 4)) * r / ((D:ℝ) - 1) * (1 + a ^ 2 / (((D:ℝ) - 2) * r ^ 2))) / 𝒜) ^ (1 / ((D:ℝ) - 1))))

-- mass-base · statement
def Target_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec.goal : Prop := (∀ 𝒜 : ℝ, 0 < 𝒜 → 16 * Real.pi * (𝒜 * (((6:ℕ):ℝ) - 2) / (16 * Real.pi) * ((1:ℝ) ^ 2 + 10 ^ 2) * (1:ℝ) ^ (((6:ℕ):ℝ) - 5)) / ((((6:ℕ):ℝ) - 2) * 𝒜) = 101)

-- sum-of-squares · proof
theorem Mitty_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea.result : Target_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea.goal := by
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «one_pow»
  apply «Eq».«trans»
  apply «congrArg»
  apply «Eq».«symm»
  apply «Nat».«cast_pow»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «Eq».«symm»
  apply «Nat».«cast_one»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «Nat».«cast_add»
  rfl

-- certificate · proof
theorem Mitty_16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b.result : Target_16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b.goal := by
  exact «Nat».«le_of_ble_eq_true» «rfl»

-- volume-factor · proof
theorem Mitty_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053.result : Target_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053.goal := by
  apply «Eq».«symm»
  apply «Eq».«trans» ( «Nat».«cast_mul» 101 26 )
  apply «Eq».«symm»
  apply «congr»
  apply «congrArg»
  exact «Mitty_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea».«result»
  apply «Eq».«symm»
  apply «Eq».«trans» ( «Nat».«cast_add» 1 25 )
  apply «congr»
  apply «congrArg»
  exact «Nat».«cast_one»
  apply «Eq».«symm»
  apply «div_eq_of_eq_mul»
  apply «mul_ne_zero»
  apply «ne_of_gt»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «pow_ne_zero»
  exact «one_ne_zero»
  apply «Eq».«trans» ( «Eq».«symm» ( «Nat».«cast_pow» 10 2 ) )
  apply «Eq».«trans» ( «Nat».«cast_mul» 25 4 )
  apply «congrArg»
  apply «Eq».«symm»
  apply «Eq».«trans»
  apply «congrArg»
  apply «one_pow»
  apply «Eq».«trans»
  apply «mul_one»
  apply «sub_eq_of_eq_add»
  exact «Nat».«cast_add» 4 2

-- mass-base · proof
theorem Mitty_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec.result : Target_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec.goal := by
  intro A hA
  apply «div_eq_of_eq_mul»
  apply «mul_ne_zero»
  apply «ne_of_gt»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «ne_of_gt»
  exact «hA»
  apply «Eq».«trans»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congrArg»
  apply «Real».«one_rpow»
  apply «mul_one»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «mul_assoc»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «mul_div_assoc»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «mul_comm»
  apply «Eq».«trans»
  apply «mul_div_assoc»
  apply «Eq».«trans»
  apply «congrArg»
  apply «div_self»
  apply «ne_of_gt»
  apply «mul_pos»
  exact «Nat».«ofNat_pos»
  exact «Real».«pi_pos»
  apply «mul_one»
  apply «Eq».«trans»
  apply «congrArg»
  exact «Mitty_1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea».«result»
  apply «Eq».«trans»
  apply «mul_comm»
  apply «congrArg»
  apply «mul_comm»

-- root-comparison · proof
theorem Mitty_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7.result : Target_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7.goal := by
  apply «Iff».«mpr»
  apply «Real».«lt_rpow_inv_iff_of_pos»
  apply «le_of_lt»
  apply «Real».«rpow_pos_of_pos»
  exact «Nat».«ofNat_pos»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Iff».«mpr» «Nat».«cast_pos»
  decide
  apply «lt_of_eq_of_lt»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «Real».«rpow_mul»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Eq».«trans»
  apply «congrArg»
  apply «mul_comm»
  apply «Real».«rpow_mul»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Iff».«mpr»
  apply «Real».«rpow_inv_lt_iff_of_pos»
  apply «le_of_lt»
  apply «Real».«rpow_pos_of_pos»
  exact «Nat».«ofNat_pos»
  apply «le_of_lt»
  exact «Nat».«ofNat_pos»
  apply «Iff».«mpr» «Nat».«cast_pos»
  decide
  apply «lt_of_eq_of_lt»
  apply «Real».«rpow_natCast»
  apply «lt_of_lt_of_eq»
  apply «lt_of_eq_of_lt»
  apply «Eq».«symm»
  apply «Nat».«cast_pow»
  apply «Iff».«mpr» «Nat».«cast_lt»
  exact «Mitty_16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b».«result»
  apply «Eq».«trans»
  apply «Nat».«cast_pow»
  apply «Eq».«symm»
  apply «Real».«rpow_natCast»

-- volume-base · proof
theorem Mitty_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c.result : Target_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c.goal := by
  intro A hA
  apply «div_eq_of_eq_mul»
  apply «ne_of_gt»
  exact «hA»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «mul_assoc»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «mul_div_assoc»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «mul_comm»
  apply «Eq».«trans»
  apply «mul_div_assoc»
  apply «Eq».«trans»
  apply «congrArg»
  apply «div_self»
  apply «ne_of_gt»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«one_lt_cast»
  decide
  apply «mul_one»
  apply «Eq».«trans»
  apply «congrFun»
  apply «congrArg»
  apply «Eq».«trans»
  apply «mul_one»
  apply «Eq».«trans»
  apply «congrArg»
  apply «Real».«one_rpow»
  apply «mul_one»
  apply «Eq».«trans»
  apply «mul_assoc»
  apply «Eq».«trans»
  apply «congrArg»
  exact «Mitty_ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053».«result»
  apply «mul_comm»

-- parent · proof
theorem Mitty_b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9.result : Target_b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9.goal := by
  apply «Exists».«intro» 6
  constructor
  exact «Nat».«le_refl» 6
  apply «Exists».«intro» 1
  apply «Exists».«intro» 10
  constructor
  exact «zero_lt_one»
  constructor
  apply «div_pos»
  apply «add_pos»
  apply «mul_pos»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «pow_pos»
  exact «zero_lt_one»
  apply «mul_pos»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «pow_pos»
  exact «Nat».«ofNat_pos»
  apply «mul_pos»
  apply «mul_pos»
  apply «mul_pos»
  exact «Nat».«ofNat_pos»
  exact «Real».«pi_pos»
  exact «zero_lt_one»
  apply «add_pos»
  apply «pow_pos»
  exact «zero_lt_one»
  apply «pow_pos»
  exact «Nat».«ofNat_pos»
  intro A hA
  constructor
  apply «mul_pos»
  apply «mul_pos»
  apply «div_pos»
  apply «mul_pos»
  exact «hA»
  apply «sub_pos_of_lt»
  apply «Iff».«mpr» «Nat».«cast_lt»
  decide
  apply «mul_pos»
  exact «Nat».«ofNat_pos»
  exact «Real».«pi_pos»
  apply «add_pos»
  apply «pow_pos»
  exact «zero_lt_one»
  apply «pow_pos»
  exact «Nat».«ofNat_pos»
  apply «Real».«rpow_pos_of_pos»
  exact «zero_lt_one»
  apply «not_le_of_gt»
  apply «lt_of_eq_of_lt»
  apply «congr»
  apply «congrArg»
  exact «Mitty_c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec».«result» «A» «hA»
  apply «Eq».«trans»
  apply «one_div»
  apply «congrArg»
  apply «sub_eq_of_eq_add»
  exact «Nat».«cast_add» 3 3
  apply «lt_of_lt_of_eq»
  exact «Mitty_5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7».«result»
  apply «Eq».«symm»
  apply «congr»
  apply «congrArg»
  exact «Mitty_3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c».«result» «A» «hA»
  apply «Eq».«trans»
  apply «one_div»
  apply «congrArg»
  apply «sub_eq_of_eq_add»
  exact «Nat».«cast_succ» 5
