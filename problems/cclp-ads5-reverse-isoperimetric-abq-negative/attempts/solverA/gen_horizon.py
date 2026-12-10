from lib import *
P = lambda z: f"(({z} + a ^ 2) * ({z} + b ^ 2) * (1 + g ^ 2 * {z}) + q ^ 2 + 2 * a * b * q)"
V = ["r", "rp", "a", "b", "q", "g"]
NUM = "(rp ^ 4 * (1 + g ^ 2 * (2 * rp ^ 2 + a ^ 2 + b ^ 2)) - (a * b + q) ^ 2)"
X = f"(r ^ 2 - rp ^ 2) * ({NUM} + rp ^ 2 * (r ^ 2 - rp ^ 2) * (1 + g ^ 2 * (r ^ 2 + 2 * rp ^ 2 + a ^ 2 + b ^ 2)))"
RHS = f"{P('r ^ 2')} * rp ^ 2 - {P('rp ^ 2')} * r ^ 2"
check_identity(X, RHS, V)
HCROSS = ("(Iff.mp (div_eq_div_iff (LT.lt.ne' (pow_pos hr 2)) (LT.lt.ne' (pow_pos hrp 2))) "
          "(Eq.trans (eq_of_sub_eq_zero hd) hm))")
HSQ = "(sq_lt_sq' (lt_trans (Iff.mpr neg_lt_zero hr) hrp) hlt)"   # rp^2 < r^2
SUMNN = (f"(add_nonneg (add_nonneg (add_nonneg (sq_nonneg r) (mul_nonneg zero_le_two (sq_nonneg rp))) (sq_nonneg a)) (sq_nonneg b))")
ONEP = f"(add_pos_of_pos_of_nonneg one_pos (mul_nonneg (sq_nonneg g) {SUMNN}))"
POS = (f"(mul_pos (Iff.mpr sub_pos {HSQ}) (add_pos_of_nonneg_of_pos hnum "
       f"(mul_pos (mul_pos (pow_pos hrp 2) (Iff.mpr sub_pos {HSQ})) {ONEP})))")
S = ["intro rp a b q g m hrp hm hnum r hr hd",
     "apply le_of_not_gt",
     "intro hlt",
     f"apply LT.lt.ne' {POS}",
     "apply Eq.trans"] + ident(X, RHS, V, nice=True) + [
     f"exact sub_eq_zero_of_eq {HCROSS}"]
save("horizon-converse", S)
