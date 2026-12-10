from lib import *
V = ["rp", "a", "b", "q", "g", "D", "X", "R"]
AL = "(g ^ 2 * rp ^ 2)"
BE = "(rp ^ 2 * (1 + g ^ 2 * (rp ^ 2 + a ^ 2 + b ^ 2)))"
C = "((a * b + q) ^ 2)"
NUM = "(rp ^ 4 * (1 + g ^ 2 * (2 * rp ^ 2 + a ^ 2 + b ^ 2)) - (a * b + q) ^ 2)"
Bx = lambda z: f"({AL} * {z} ^ 2 + {BE} * {z} - {C})"
P = lambda z: f"(({z} + a ^ 2) * ({z} + b ^ 2) * (1 + g ^ 2 * {z}) + q ^ 2 + 2 * a * b * q)"
DDARG = f"{BE} ^ 2 + 4 * {AL} * {C}"
# identities
IB_L = f"{Bx('X')} * ({BE} + D) ^ 2"
IB_R = f"(X * ({BE} + D) - 2 * {C}) * ({AL} * (4 * {C} + (X * ({BE} + D) - 2 * {C})) + {BE} * ({BE} + D)) - {C} * (D ^ 2 - ({DDARG}))"
IY_L = f"(X - rp ^ 2) * ({AL} * (X + rp ^ 2) + {BE})"
IY_R = f"{Bx('X')} + -{NUM}"
ID_L = f"{P('R ^ 2')} * rp ^ 2 - {P('rp ^ 2')} * R ^ 2"
ID_R = f"(R ^ 2 - rp ^ 2) * {Bx('X')} + (R ^ 2 - rp ^ 2) * (R ^ 2 - X) * ({AL} * (R ^ 2 + X) + {BE})"
for l, r in [(IB_L, IB_R), (IY_L, IY_R), (ID_L, ID_R)]:
    check_identity(l, r, V)
SUM3 = "(add_nonneg (add_nonneg (sq_nonneg rp) (sq_nonneg a)) (sq_nonneg b))"
TBE = f"(mul_pos (pow_pos hrp 2) (add_pos_of_pos_of_nonneg one_pos (mul_nonneg (sq_nonneg g) {SUM3})))"
DDNN = (f"(add_nonneg (sq_nonneg {pre(BE)}) (mul_nonneg (mul_nonneg zero_le_four (mul_nonneg (sq_nonneg g) (sq_nonneg rp))) "
        f"(sq_nonneg {pre('a * b + q')})))")
HD0 = f"(le_of_le_of_eq (Real.sqrt_nonneg {pre(DDARG)}) hD)"
HDEN = f"(add_pos_of_pos_of_nonneg {TBE} {HD0})"
HD2 = f"(Eq.trans (Eq.symm (congrArg (Monoid.npow 2) hD)) (Real.sq_sqrt {DDNN}))"
TWOC = pre(f"2 * {C}")
HE1 = (f"(Eq.trans (congrFun (congrArg Mul.mul (Eq.symm hX)) {pre(BE + ' + D')}) "
       f"(IsUnit.div_mul_cancel (Iff.mpr isUnit_iff_ne_zero (LT.lt.ne' {HDEN})) {TWOC}))")
HX0 = f"(le_of_le_of_eq (div_nonneg (mul_nonneg zero_le_two (sq_nonneg {pre('a * b + q')})) (le_of_lt {HDEN})) hX)"
HR2 = f"(Eq.trans (Eq.symm (congrArg (Monoid.npow 2) hR)) (Real.sq_sqrt {HX0}))"
HFAC = f"(add_pos_of_nonneg_of_pos (mul_nonneg (mul_nonneg (sq_nonneg g) (sq_nonneg rp)) (add_nonneg {HX0} (sq_nonneg rp))) {TBE})"
HRPOS = "(lt_of_lt_of_eq (Iff.mpr Real.sqrt_pos (lt_trans (pow_pos hrp 2) hyX)) hR)"
VB = ["AL", "BE", "C", "D", "X"]
SB = {"AL": pre(AL), "BE": pre(BE), "C": pre(C)}
proofB = [f"apply eq_zero_of_ne_zero_of_mul_right_eq_zero (LT.lt.ne' (pow_pos {HDEN} 2))", "apply Eq.trans"] + \
    ident(IB_L.replace(AL, "AL").replace(BE, "BE").replace(C, "C"), IB_R.replace(AL, "AL").replace(BE, "BE").replace(C, "C"), VB, SB, nice=True) + [
    f"exact sub_eq_zero_of_eq (Eq.trans (Iff.mpr mul_eq_zero (Or.inl (sub_eq_zero_of_eq {HE1}))) "
    f"(Eq.symm (Iff.mpr mul_eq_zero (Or.inr (sub_eq_zero_of_eq {HD2})))))"]
proofY = ["apply Iff.mp sub_pos", f"exact pos_of_mul_pos_left (lt_of_lt_of_eq (add_pos_of_nonneg_of_pos (le_of_eq (Eq.symm hB)) (Iff.mpr neg_pos hneg)) (Eq.symm hIY)) (le_of_lt {HFAC})"]
S = ["intro rp a b q g m hrp hm hmax", "apply le_of_not_gt", "intro hneg"]
S += NAME(f"(Real.sqrt {pre(DDARG)})", "D")
S += NAME(f"(Div.div {TWOC} {pre(BE + ' + D')})", "X")
S += NAME("(Real.sqrt X)", "R")
S += HAVE(f"(Eq {pre(Bx('X'))} 0)", proofB, "hB")
S += HAVE(f"(Eq {pre(IY_L)} {pre(IY_R)})", ident(IY_L, IY_R, V), "hIY")
S += HAVE("(LT.lt (Monoid.npow 2 rp) X)", proofY, "hyX")
S += ["apply absurd hyX", "apply not_lt_of_ge", f"apply le_of_eq_of_le (Eq.symm {HR2})",
      f"apply sq_le_sq' (le_of_lt (lt_trans (Iff.mpr neg_lt_zero hrp) {HRPOS}))", f"apply hmax R {HRPOS}",
      "apply sub_eq_zero_of_eq", "apply Eq.symm", "apply Eq.trans hm", "apply Eq.symm",
      f"apply Iff.mpr (div_eq_div_iff (LT.lt.ne' (pow_pos {HRPOS} 2)) (LT.lt.ne' (pow_pos hrp 2)))",
      "apply eq_of_sub_eq_zero", "apply Eq.trans"] + ident(ID_L, ID_R, V, nice=True) + [
      f"exact Eq.trans (congr (congrArg HAdd.hAdd (Iff.mpr mul_eq_zero (Or.inr hB))) (Iff.mpr mul_eq_zero (Or.inl (Iff.mpr mul_eq_zero (Or.inr (sub_eq_zero_of_eq {HR2})))))) (add_zero 0)"]
save("horizon-forward", S)
