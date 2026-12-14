import Init
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/- Mitty · Kerr–Newman Lyapunov–entropy bound · Lean 4.24.0
   Verified targets and proofs for the Giataganas–Kehagias–Riotto bound λ² ≤ π/(4S)
   (arXiv:2403.10605, eq. (5.6)) on the outer photon ring of every Kerr–Newman black hole, and the
   sharp bound λ² ≤ 4π/(27S) on the same ring.
   https://github.com/bendeguz06/mitty/tree/main/problems/kerr-newman-lyapunov-entropy-bound/lean/verified -/

set_option autoImplicit false

-- core-identity · statement
def Target_87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64.goal : Prop := (∀ m r t : ℝ, t * (r ^ 2 + m * r + 2 * t) ^ 2 - 16 * m ^ 2 * ((r - m) ^ 2 * (4 * t - m * r)) = t * (r - m) ^ 4 + 6 * m * t * (r - m) * ((r - m) - m) ^ 2 + 6 * m ^ 3 * t * (r - m) + (r - m) ^ 2 * (2 * t - 4 * m ^ 2) ^ 2 + m ^ 2 * t * (r - m) ^ 2 + m * (r - m) * (4 * m * (r - m) - 3 * t) ^ 2 + 3 * m * (r - m) * t ^ 2 + 4 * m ^ 4 * t + 8 * m ^ 2 * t ^ 2 + 4 * t ^ 3)

-- core-nonneg · statement
def Target_36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da.goal : Prop := (∀ m x t : ℝ, 0 < m → 0 ≤ x → 0 < t → 0 ≤ t * x ^ 4 + 6 * m * t * x * (x - m) ^ 2 + 6 * m ^ 3 * t * x + x ^ 2 * (2 * t - 4 * m ^ 2) ^ 2 + m ^ 2 * t * x ^ 2 + m * x * (4 * m * x - 3 * t) ^ 2 + 3 * m * x * t ^ 2 + 4 * m ^ 4 * t + 8 * m ^ 2 * t ^ 2 + 4 * t ^ 3)

-- core-ineq · statement
def Target_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4.goal : Prop := (∀ m r t : ℝ, 0 < m → m ≤ r → 0 < t → 16 * m ^ 2 * ((r - m) ^ 2 * (4 * t - m * r)) ≤ t * (r ^ 2 + m * r + 2 * t) ^ 2)

-- mass-bound · statement
def Target_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc.goal : Prop := (∀ m r t : ℝ, 0 < m → m ≤ r → 0 < t → (r - m) ^ 2 * (4 * t - m * r) / (t * (r ^ 2 + m * r + 2 * t) ^ 2) ≤ 1 / (16 * m ^ 2))

-- lambda-rewrite · statement
def Target_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7.goal : Prop := (∀ m r0 q : ℝ, (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) = (r0 - m) ^ 2 * (4 * (m * r0 - q ^ 2) - m * r0) / ((m * r0 - q ^ 2) * (r0 ^ 2 + m * r0 + 2 * (m * r0 - q ^ 2)) ^ 2))

-- horizon-ge-mass · statement
def Target_797f95659597ada2338860f8e34b5b84c16c3001d533c73658da3617bfb84212.goal : Prop := (∀ m a q : ℝ, m ≤ m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2))

-- entropy-mass · statement
def Target_6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133.goal : Prop := (∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 1 / (16 * m ^ 2) ≤ Real.pi / (4 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))))

-- parent · statement
def Target_f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1.goal : Prop := (∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → r0 ^ 2 - 3 * m * r0 + 2 * q ^ 2 - 2 * |a| * Real.sqrt (m * r0 - q ^ 2) = 0 → (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) ≤ Real.pi / (4 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))))

-- sharp-identity · statement
def Target_a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182.goal : Prop := (∀ m r Q : ℝ, 840 * m ^ 3 * (4 * ((m * r - Q) * (r ^ 2 + m * r + 2 * (m * r - Q)) ^ 2) - 27 * (4 * m ^ 2 - 2 * Q) * ((r - m) ^ 2 * (4 * (m * r - Q) - m * r))) = 21 * Q ^ 2 * ((r - m) * (640 * m ^ 4 + 160 * (r - m) ^ 4 + m * (r - m) * ((40 * (r - m) - 23 * m) ^ 2 + 4831 * m ^ 2))) + 3360 * (m ^ 2 - Q) ^ 2 * (((r - m) + m) * ((r - m) - 2 * m) ^ 2 * ((r - m) ^ 2 + 14 * m * (r - m) + 4 * m ^ 2)) + 10 * (m ^ 2 - Q) * Q * ((r - m) * (12096 * m ^ 4 + 672 * (r - m) ^ 4 + m * (r - m) * ((84 * (r - m) - 99 * m) ^ 2 + 15567 * m ^ 2))) + 13440 * m ^ 3 * (m ^ 2 - Q) * Q ^ 2)

-- sharp-nonneg · statement
def Target_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4.goal : Prop := (∀ m x Q : ℝ, 0 < m → 0 ≤ x → 0 ≤ Q → Q ≤ m ^ 2 → 0 ≤ 21 * Q ^ 2 * (x * (640 * m ^ 4 + 160 * x ^ 4 + m * x * ((40 * x - 23 * m) ^ 2 + 4831 * m ^ 2))) + 3360 * (m ^ 2 - Q) ^ 2 * ((x + m) * (x - 2 * m) ^ 2 * (x ^ 2 + 14 * m * x + 4 * m ^ 2)) + 10 * (m ^ 2 - Q) * Q * (x * (12096 * m ^ 4 + 672 * x ^ 4 + m * x * ((84 * x - 99 * m) ^ 2 + 15567 * m ^ 2))) + 13440 * m ^ 3 * (m ^ 2 - Q) * Q ^ 2)

-- sharp-poly · statement
def Target_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6.goal : Prop := (∀ m r q : ℝ, 0 < m → m ≤ r → q ^ 2 ≤ m ^ 2 → 27 * (4 * m ^ 2 - 2 * q ^ 2) * ((r - m) ^ 2 * (4 * (m * r - q ^ 2) - m * r)) ≤ 4 * ((m * r - q ^ 2) * (r ^ 2 + m * r + 2 * (m * r - q ^ 2)) ^ 2))

-- sharp-lambda-bound · statement
def Target_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b.goal : Prop := (∀ m r q : ℝ, 0 < m → m ≤ r → q ^ 2 < m * r → q ^ 2 ≤ m ^ 2 → 27 * (4 * m ^ 2 - 2 * q ^ 2) * ((r - m) ^ 2 * (4 * (m * r - q ^ 2) - m * r) / ((m * r - q ^ 2) * (r ^ 2 + m * r + 2 * (m * r - q ^ 2)) ^ 2)) ≤ 4)

-- sharp-sqrt-id · statement
def Target_572ce1ccc31a39a58640f8350db7ce7d91a6dbb119cd64113b01edbf5c91414f.goal : Prop := (∀ m a q : ℝ, (2 * m ^ 2 - q ^ 2) ^ 2 - (2 * m) ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) = (q ^ 2) ^ 2 + (2 * m * a) ^ 2)

-- sharp-sqrt-bound · statement
def Target_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b.goal : Prop := (∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m * Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) ≤ 2 * m ^ 2 - q ^ 2)

-- sharp-entropy-id · statement
def Target_f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1.goal : Prop := (∀ m a q w : ℝ, (m + w) ^ 2 + a ^ 2 - (4 * m ^ 2 - 2 * q ^ 2) = 2 * m * (w - m) + q ^ 2 + (w ^ 2 - (m ^ 2 - a ^ 2 - q ^ 2)))

-- sharp-entropy · statement
def Target_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf.goal : Prop := (∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → (m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2 ≤ 4 * m ^ 2 - 2 * q ^ 2)

-- sharp-combine · statement
def Target_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709.goal : Prop := (∀ L S B : ℝ, 0 ≤ S → S ≤ B → 27 * B * L ≤ 4 → 27 * S * L ≤ 4)

-- sharp-pi · statement
def Target_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f.goal : Prop := (∀ L S : ℝ, 0 < S → 27 * S * L ≤ 4 → L ≤ 4 * Real.pi / (27 * (Real.pi * S)))

-- sharp · statement
def Target_98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87.goal : Prop := (∀ m a q r0 : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) < r0 → r0 ^ 2 - 3 * m * r0 + 2 * q ^ 2 - 2 * |a| * Real.sqrt (m * r0 - q ^ 2) = 0 → (m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0) / ((q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2) ≤ 4 * Real.pi / (27 * (Real.pi * ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2))))

-- core-identity · proof
theorem Mitty_87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64.result : Target_87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64.goal := by
  intro m r t
  apply «Eq».«trans» ( «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 16 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ) ) ) )
  apply «Eq».«symm»
  apply «Eq».«trans»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 4 ) ) )
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 6 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 6 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 3 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ) 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ) 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 4 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 8 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «t» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 3 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  apply «congrArg»
  rfl

-- core-nonneg · proof
theorem Mitty_36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da.result : Target_36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da.goal := by
  intro m x t hm hx ht
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «ht»
  exact «pow_nonneg» «hx» 4
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «le_of_lt» «hm»
  exact «le_of_lt» «ht»
  exact «hx»
  apply «sq_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 3
  exact «le_of_lt» «ht»
  exact «hx»
  apply «mul_nonneg»
  exact «pow_nonneg» «hx» 2
  apply «sq_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  exact «le_of_lt» «ht»
  exact «pow_nonneg» «hx» 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «hm»
  exact «hx»
  apply «sq_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «le_of_lt» «hm»
  exact «hx»
  exact «pow_nonneg» ( «le_of_lt» «ht» ) 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 4
  exact «le_of_lt» «ht»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  exact «pow_nonneg» ( «le_of_lt» «ht» ) 2
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «ht» ) 3

-- core-ineq · proof
theorem Mitty_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4.result : Target_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4.goal := by
  intro m r t hm hr ht
  apply «Iff».«mp» «sub_nonneg»
  apply «Eq».«trans_ge»
  exact «Eq».«symm» ( «Mitty_87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64».«result» «m» «r» «t» )
  apply «Mitty_36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da».«result»
  exact «hm»
  exact «Iff».«mpr» «sub_nonneg» «hr»
  exact «ht»

-- mass-bound · proof
theorem Mitty_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc.result : Target_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc.goal := by
  intro m r t hm hr ht
  apply «le_of_le_of_eq'»
  exact «le_of_le_of_eq» ( «div_le_div_of_nonneg_right» ( «Mitty_44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4».«result» «m» «r» «t» «hm» «hr» «ht» ) ( «le_of_lt» ( «mul_pos» ( «mul_pos» «Nat».«ofNat_pos» ( «pow_pos» «hm» 2 ) ) ( «mul_pos» «ht» ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» «ht» ) ) 2 ) ) ) ) ) ( «IsUnit».«div_mul_left» ( «Ne».«isUnit» ( «ne_of_gt» ( «mul_pos» «ht» ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» «ht» ) ) 2 ) ) ) ) )
  apply «Eq».«symm»
  apply «mul_div_mul_left»
  exact «ne_of_gt» ( «mul_pos» «Nat».«ofNat_pos» ( «pow_pos» «hm» 2 ) )

-- lambda-rewrite · proof
theorem Mitty_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7.result : Target_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7.goal := by
  intro m r0 q
  apply «Eq».«trans»
  apply «Eq».«symm»
  apply «neg_div_neg_eq»
  apply «congr»
  apply «congrArg»
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r0» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«neg» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) «rfl»
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r0» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«neg» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) 2 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ) 2 ) ) «rfl»

-- horizon-ge-mass · proof
theorem Mitty_797f95659597ada2338860f8e34b5b84c16c3001d533c73658da3617bfb84212.result : Target_797f95659597ada2338860f8e34b5b84c16c3001d533c73658da3617bfb84212.goal := by
  intro m a q
  apply «le_add_of_nonneg_right»
  apply «Real».«sqrt_nonneg»

-- entropy-mass · proof
theorem Mitty_6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133.result : Target_6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133.goal := by
  intro m a q hm h
  apply «le_of_eq_of_le'»
  apply «Eq».«symm»
  apply «Eq».«trans»
  apply «congrArg»
  apply «mul_left_comm»
  apply «IsUnit».«div_mul_right»
  exact «Ne».«isUnit» ( «ne_of_gt» «Real».«pi_pos» )
  apply «one_div_le_one_div_of_le»
  apply «mul_pos»
  exact «Nat».«ofNat_pos»
  apply «add_pos_of_pos_of_nonneg»
  apply «pow_pos»
  apply «add_pos_of_pos_of_nonneg»
  exact «hm»
  apply «Real».«sqrt_nonneg»
  apply «sq_nonneg»
  apply «Iff».«mp» «sub_nonneg»
  apply «le_of_le_of_eq»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  exact «add_nonneg» ( «add_nonneg» ( «add_nonneg» ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ) ( «sq_nonneg» «q» ) ) ( «le_of_eq» ( «Eq».«symm» ( «sub_eq_zero_of_eq» ( «Eq».«symm» ( «Real».«sq_sqrt» ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) ) ) ) ) ) )
  exact «add_nonneg» ( «add_nonneg» ( «add_nonneg» ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ) ( «sq_nonneg» «q» ) ) ( «le_of_eq» ( «Eq».«symm» ( «sub_eq_zero_of_eq» ( «Eq».«symm» ( «Real».«sq_sqrt» ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) ) ) ) ) ) )
  exact «add_nonneg» ( «add_nonneg» ( «add_nonneg» ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ) ( «sq_nonneg» «q» ) ) ( «le_of_eq» ( «Eq».«symm» ( «sub_eq_zero_of_eq» ( «Eq».«symm» ( «Real».«sq_sqrt» ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) ) ) ) ) ) )
  exact «add_nonneg» ( «add_nonneg» ( «add_nonneg» ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ( «mul_nonneg» ( «le_of_lt» «hm» ) ( «Iff».«mpr» «sub_nonneg» ( «le_of_le_of_eq» ( «Real».«sqrt_le_sqrt» ( «le_trans» ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «q» ) ) ) ( «Iff».«mpr» «sub_le_iff_le_add» ( «le_add_of_nonneg_right» ( «sq_nonneg» «a» ) ) ) ) ) ( «Real».«sqrt_sq» ( «le_of_lt» «hm» ) ) ) ) ) ) ( «sq_nonneg» «q» ) ) ( «le_of_eq» ( «Eq».«symm» ( «sub_eq_zero_of_eq» ( «Eq».«symm» ( «Real».«sq_sqrt» ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) ) ) ) ) ) )
  apply «Eq».«symm»
  apply «Eq».«trans» ( «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 16 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ) ) )
  apply «Eq».«symm»
  apply «Eq».«trans»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ) )
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  apply «congrArg»
  rfl

-- parent · proof
theorem Mitty_f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1.result : Target_f220bd69f7ef0acf51daa21c139da9a0cbffe6f151abd2c8c8e6d07a8cbd62f1.goal := by
  intro m a q r0 hm h hr hring
  apply «Eq».«trans_le» ( «Mitty_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7».«result» «m» «r0» «q» )
  apply «le_trans»
  apply «Mitty_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc».«result»
  exact «hm»
  exact «le_of_lt» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» )
  apply «Iff».«mpr» «sub_pos»
  apply «lt_of_le_of_lt» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h» )
  apply «lt_of_eq_of_lt» ( «pow_two» «m» )
  exact «mul_lt_mul_of_pos_left» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» ) «hm»
  exact «Mitty_6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133».«result» «m» «a» «q» «hm» «h»

-- sharp-identity · proof
theorem Mitty_a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182.result : Target_a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182.goal := by
  intro m r Q
  apply «Eq».«trans»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «Q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 840 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 3 ) ) )
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «Q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ) ) 2 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 27 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_mul»
  apply «Eq».«symm»
  apply «Eq».«trans»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  apply «Eq».«trans»
  apply «congr»
  apply «congrArg»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «Q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 21 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 640 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 4 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 160 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 4 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 40 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 23 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4831 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ) ) ) ) ) )
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «Q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 3360 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 14 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ) ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «Q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 10 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 12096 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 4 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 672 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 4 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 84 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 99 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 15567 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ) ) ) ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«denote_toPoly» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «r» ) ( «Lean».«RArray».«leaf» «Q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 13440 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 3 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) )
  apply «Eq».«symm»
  apply «Lean».«Grind».«CommRing».«Poly».«denote_combine»
  apply «congrArg»
  rfl

-- sharp-nonneg · proof
theorem Mitty_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4.result : Target_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4.goal := by
  intro m x Q hm hx hQ hQm
  apply «add_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» «hQ» 2
  apply «mul_nonneg»
  exact «hx»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 4
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» «hx» 4
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «hm»
  exact «hx»
  apply «add_nonneg»
  apply «sq_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  apply «sq_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «add_nonneg»
  exact «hx»
  exact «le_of_lt» «hm»
  apply «sq_nonneg»
  apply «add_nonneg»
  apply «add_nonneg»
  exact «pow_nonneg» «hx» 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «le_of_lt» «hm»
  exact «hx»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «Iff».«mpr» «sub_nonneg» «hQm»
  exact «hQ»
  apply «mul_nonneg»
  exact «hx»
  apply «add_nonneg»
  apply «add_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 4
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» «hx» 4
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «hm»
  exact «hx»
  apply «add_nonneg»
  apply «sq_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 2
  apply «mul_nonneg»
  apply «mul_nonneg»
  apply «mul_nonneg»
  exact «le_of_lt» «Nat».«ofNat_pos»
  exact «pow_nonneg» ( «le_of_lt» «hm» ) 3
  exact «Iff».«mpr» «sub_nonneg» «hQm»
  exact «pow_nonneg» «hQ» 2

-- sharp-poly · proof
theorem Mitty_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6.result : Target_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6.goal := by
  intro m r q hm hr hq
  apply «Iff».«mp» «sub_nonneg»
  apply «nonneg_of_mul_nonneg_right»
  apply «Eq».«trans_ge»
  exact «Eq».«symm» ( «Mitty_a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182».«result» «m» «r» ( «HPow».«hPow» «q» 2 ) )
  exact «Mitty_503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4».«result» «m» ( «HSub».«hSub» «r» «m» ) ( «HPow».«hPow» «q» 2 ) «hm» ( «Iff».«mpr» «sub_nonneg» «hr» ) ( «sq_nonneg» «q» ) «hq»
  exact «mul_pos» «Nat».«ofNat_pos» ( «pow_pos» «hm» 3 )

-- sharp-lambda-bound · proof
theorem Mitty_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b.result : Target_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b.goal := by
  intro m r q hm hr hq hq2
  apply «Eq».«trans_le»
  apply «Eq».«symm»
  apply «mul_div_assoc»
  apply «le_of_le_of_eq»
  apply «div_le_div_of_nonneg_right»
  exact «Mitty_c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6».«result» «m» «r» «q» «hm» «hr» «hq2»
  exact «le_of_lt» ( «mul_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ) ) 2 ) )
  apply «IsUnit».«mul_div_cancel_right»
  exact «Ne».«isUnit» ( «ne_of_gt» ( «mul_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ( «pow_pos» ( «add_pos» ( «add_pos» ( «pow_pos» ( «lt_of_lt_of_le» «hm» «hr» ) 2 ) ( «mul_pos» «hm» ( «lt_of_lt_of_le» «hm» «hr» ) ) ) ( «mul_pos» «Nat».«ofNat_pos» ( «Iff».«mpr» «sub_pos» «hq» ) ) ) 2 ) ) )

-- sharp-sqrt-id · proof
theorem Mitty_572ce1ccc31a39a58640f8350db7ce7d91a6dbb119cd64113b01edbf5c91414f.result : Target_572ce1ccc31a39a58640f8350db7ce7d91a6dbb119cd64113b01edbf5c91414f.goal := by
  intro m a q
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) 2 ) ) «rfl»

-- sharp-sqrt-bound · proof
theorem Mitty_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b.result : Target_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b.goal := by
  intro m a q hm h
  apply «le_of_sq_le_sq»
  apply «Eq».«trans_le»
  apply «Eq».«trans»
  apply «mul_pow»
  apply «congrArg»
  apply «Real».«sq_sqrt»
  exact ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) )
  apply «Iff».«mp» «sub_nonneg»
  apply «Eq».«trans_ge»
  exact «Eq».«symm» ( «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «a» ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) 2 ) ) «rfl» )
  apply «add_nonneg»
  apply «sq_nonneg»
  apply «sq_nonneg»
  exact «Iff».«mpr» «sub_nonneg» ( «le_trans» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h» ) ( «le_mul_of_one_le_left» ( «sq_nonneg» «m» ) «one_le_two» ) )

-- sharp-entropy-id · proof
theorem Mitty_f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1.result : Target_f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1.goal := by
  intro m a q w
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«leaf» «a» ) ) ( «Lean».«RArray».«branch» 3 ( «Lean».«RArray».«leaf» «q» ) ( «Lean».«RArray».«leaf» «w» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 4 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 3 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) ) «rfl»

-- sharp-entropy · proof
theorem Mitty_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf.result : Target_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf.goal := by
  intro m a q hm h
  apply «Iff».«mp» «sub_nonpos»
  apply «Eq».«trans_le»
  apply «Mitty_f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1».«result»
  apply «Eq».«trans_le»
  apply «congrArg»
  apply «sub_eq_zero_of_eq»
  apply «Real».«sq_sqrt»
  exact ( «Iff».«mpr» «sub_nonneg» ( «Iff».«mpr» «le_sub_iff_add_le'» «h» ) )
  apply «Eq».«trans_le»
  apply «add_zero»
  apply «le_of_le_of_eq'»
  apply «Iff».«mpr» «sub_nonpos»
  exact «Mitty_7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b».«result» «m» «a» «q» «hm» «h»
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «m» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» ( «Real».«sqrt» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ( «Lean».«RArray».«leaf» «q» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«add» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«sub» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) 2 ) ) ( «Lean».«Grind».«CommRing».«Expr».«pow» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) 2 ) ) ) «rfl»

-- sharp-combine · proof
theorem Mitty_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709.result : Target_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709.goal := by
  intro L S B hS hSB h
  apply «Or».«elim» ( «le_total» 0 «L» )
  intro hL
  exact «le_trans» ( «mul_le_mul_of_nonneg_right» ( «mul_le_mul_of_nonneg_left» «hSB» ( «le_of_lt» «Nat».«ofNat_pos» ) ) «hL» ) «h»
  intro hL
  exact «le_trans» ( «mul_nonpos_of_nonneg_of_nonpos» ( «mul_nonneg» ( «le_of_lt» «Nat».«ofNat_pos» ) «hS» ) «hL» ) ( «le_of_lt» «Nat».«ofNat_pos» )

-- sharp-pi · proof
theorem Mitty_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f.result : Target_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f.goal := by
  intro L S hS h
  apply «le_of_le_of_eq'»
  apply «div_le_div_of_nonneg_right»
  exact «le_of_le_of_eq» ( «mul_le_mul_of_nonneg_left» «h» ( «le_of_lt» «Real».«pi_pos» ) ) ( «mul_comm» «Real».«pi» 4 )
  exact «le_of_lt» ( «mul_pos» «Nat».«ofNat_pos» ( «mul_pos» «Real».«pi_pos» «hS» ) )
  apply «Iff».«mpr» ( «eq_div_iff» ( «ne_of_gt» ( «mul_pos» «Nat».«ofNat_pos» ( «mul_pos» «Real».«pi_pos» «hS» ) ) ) )
  exact «Lean».«Grind».«CommRing».«Expr».«eq_of_toPoly_eq» ( «Lean».«RArray».«branch» 1 ( «Lean».«RArray».«leaf» «L» ) ( «Lean».«RArray».«branch» 2 ( «Lean».«RArray».«leaf» «S» ) ( «Lean».«RArray».«leaf» «Real».«pi» ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 27 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ) ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«var» 2 ) ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«mul» ( «Lean».«Grind».«CommRing».«Expr».«num» 27 ) ( «Lean».«Grind».«CommRing».«Expr».«var» 1 ) ) ( «Lean».«Grind».«CommRing».«Expr».«var» 0 ) ) ) «rfl»

-- sharp · proof
theorem Mitty_98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87.result : Target_98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87.goal := by
  intro m a q r0 hm h hr hring
  apply «Eq».«trans_le» ( «Mitty_578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7».«result» «m» «r0» «q» )
  apply «Mitty_e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f».«result»
  exact «add_pos_of_pos_of_nonneg» ( «pow_pos» ( «lt_of_lt_of_le» «hm» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) 2 ) ( «sq_nonneg» «a» )
  apply «Mitty_b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709».«result»
  exact «le_of_lt» ( «add_pos_of_pos_of_nonneg» ( «pow_pos» ( «lt_of_lt_of_le» «hm» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) ) 2 ) ( «sq_nonneg» «a» ) )
  exact «Mitty_0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf».«result» «m» «a» «q» «hm» «h»
  apply «Mitty_0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b».«result» «m» «r0» «q» «hm»
  exact «le_of_lt» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» )
  exact «lt_of_le_of_lt» ( «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h» ) ( «lt_of_eq_of_lt» ( «pow_two» «m» ) ( «mul_lt_mul_of_pos_left» ( «lt_of_le_of_lt» ( «le_add_of_nonneg_right» ( «Real».«sqrt_nonneg» ( «HSub».«hSub» ( «HSub».«hSub» ( «HPow».«hPow» «m» 2 ) ( «HPow».«hPow» «a» 2 ) ) ( «HPow».«hPow» «q» 2 ) ) ) ) «hr» ) «hm» ) )
  exact «le_trans» ( «le_add_of_nonneg_left» ( «sq_nonneg» «a» ) ) «h»
