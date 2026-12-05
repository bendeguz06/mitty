import Mathlib.Analysis.SpecialFunctions.Pow.Real
set_option autoImplicit false
def Target_b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc.goal : Prop := (∀ m r t : ℝ, 0 < m → m ≤ r → 0 < t → (r - m) ^ 2 * (4 * t - m * r) / (t * (r ^ 2 + m * r + 2 * t) ^ 2) ≤ 1 / (16 * m ^ 2))
