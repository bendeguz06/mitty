from lib import *
V = ["rp", "a", "b", "q", "g"]
N = "((rp ^ 2 + a ^ 2) * (rp ^ 2 + b ^ 2) + a * b * q)"
NUM = "(rp ^ 4 * (1 + g ^ 2 * (2 * rp ^ 2 + a ^ 2 + b ^ 2)) - (a * b + q) ^ 2)"
XA, XB = "(1 - a ^ 2 * g ^ 2)", "(1 - b ^ 2 * g ^ 2)"
EP = f"(2 * (rp ^ 2) ^ 2 + 2 * rp ^ 2 * (a ^ 2 + b ^ 2) + (a ^ 2) ^ 2 + (b ^ 2) ^ 2 + (2 * rp ^ 2 + (a ^ 2 + b ^ 2)) * (a ^ 2 * {XB} + b ^ 2 * {XA}))"
L = f"(4 * rp ^ 2 * (rp ^ 2 + (a ^ 2 + b ^ 2))) * {N}"
Rr = f"2 * {N} ^ 2 + (rp ^ 2) ^ 2 * {EP} + 2 * (a * b) ^ 2 * {NUM}"
check_identity(L, Rr, V)
SQ = lambda x: f"(sq_nonneg {x})"
y2 = "(pow_pos hrp 2)"
y2n = f"(le_of_lt {y2})"
s_nn = f"(add_nonneg {SQ('a')} {SQ('b')})"
XAp, XBp = "(Iff.mpr sub_pos ha)", "(Iff.mpr sub_pos hb)"
EPPOS = (f"(add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg "
         f"(mul_pos two_pos (pow_pos {y2} 2)) (mul_nonneg (mul_nonneg zero_le_two {y2n}) {s_nn})) (sq_nonneg (Monoid.npow 2 a))) "
         f"(sq_nonneg (Monoid.npow 2 b))) (mul_nonneg (add_nonneg (mul_nonneg zero_le_two {y2n}) {s_nn}) "
         f"(add_nonneg (mul_nonneg {SQ('a')} (le_of_lt {XBp})) (mul_nonneg {SQ('b')} (le_of_lt {XAp})))))")
RPOS = (f"(add_pos_of_pos_of_nonneg (add_pos_of_nonneg_of_pos (mul_nonneg zero_le_two (sq_nonneg {pre(N)})) "
        f"(mul_pos (pow_pos {y2} 2) {EPPOS})) (mul_nonneg (mul_nonneg zero_le_two (sq_nonneg (Mul.mul a b))) hnum))")
CNN = f"(mul_nonneg (mul_nonneg zero_le_four {y2n}) (add_nonneg {y2n} {s_nn}))"
S = ["intro rp a b q g hrp ha hb hnum"]
S += HAVE(f"(Eq {pre(L)} {pre(Rr)})", ident(L, Rr, V), "hI")
S += ["apply div_pos",
      f"exact mul_pos (mul_pos two_pos (pow_pos Real.pi_pos 2)) (pos_of_mul_pos_right (lt_of_lt_of_eq {RPOS} (Eq.symm hI)) {CNN})",
      f"exact mul_pos (mul_pos {XAp} {XBp}) hrp"]
save("area-pos", S)
