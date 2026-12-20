from fz import *
from defs import *
# S = y^2 K + p^2 f1 + f2 f2 + 2 y (y+s) f2 = 0 identically; y^2 K > 0, rest >= 0 (f1 = NUM >= 0, f2 = -N >= 0).
K = f"(rp ^ 4 + 2 * rp ^ 2 * a ^ 2 + a ^ 4 + b ^ 2 * (2 * rp ^ 2 + a ^ 2 + b ^ 2) * XA)"
SUB = {"XA": pre(Xa), "NUMX": pre(NUM), "NN": pre(N)}
SINF = {"XA": Xa, "NUMX": NUM, "NN": N}
Ssum = f"rp ^ 4 * {K} + (a * b) ^ 2 * NUMX + (-NN) * (-NN) + 2 * rp ^ 2 * (rp ^ 2 + a ^ 2 + b ^ 2) * (-NN)"
check_identity(Ssum, "0", SINF)
HP = {"rp": "hrp", "XA": "(Iff.mpr sub_pos ha)"}
H = {"NUMX": "hnum", "a": None}
e = parse(Ssum)
t1 = pos_t(e[1][1][1], {}, HP, SUB)          # rp^4 * K
n1 = nonneg_t(e[1][1][2], {"NUMX": "hnum"}, HP, SUB)
n2 = f"(mul_self_nonneg (Neg.neg {SUB['NN']}))"
n3 = f"(mul_nonneg {nonneg_t(e[2][1], {}, HP, SUB)} (Iff.mpr neg_nonneg hN))"
POS = f"(add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg (add_pos_of_pos_of_nonneg {t1} {n1}) {n2}) {n3})"
S = ["intro rp a b q g hrp ha hb hnum",
     "apply div_pos",
     "apply mul_pos",
     "exact mul_pos two_pos (pow_pos Real.pi_pos 2)",
     "apply lt_of_not_ge",
     "intro hN",
     f"apply LT.lt.ne' {POS}"] + ident(expand(Ssum, SINF), "0") + [
     "exact mul_pos (mul_pos (Iff.mpr sub_pos ha) (Iff.mpr sub_pos hb)) hrp"]
save("area-pos", S)
