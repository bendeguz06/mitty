"""rpow-reduction: Z = X^(1/4) Y^(1/3) >= 0 and Z^12 = X^3 Y^4 = x^3 / y^4 >= 1 (X = 4V/(2pi^2) = x = 2V/pi^2,
Y = 2pi^2/A = 1/y, y = A/(2pi^2)); then one_le_pow_iff_of_nonneg."""
from fz import *
SUB = {"pi": "Real.pi"}
X = "4 * V / (2 * pi ^ 2)"; Y = "2 * pi ^ 2 / A"; x = "2 * V / pi ^ 2"; y = "A / (2 * pi ^ 2)"
SUB.update({"XX": pre(X, SUB), "YY": pre(Y, SUB), "xx": pre(x, SUB), "yy": pre(y, SUB)})
HP = {"pi": "Real.pi_pos", "A": "hA", "V": "hV"}
hX = nonneg(X, {}, HP, SUB); hY = nonneg(Y, {}, HP, SUB)
ne = lambda e: f"(LT.lt.ne' {pos(e, {}, HP, SUB)})"
E = G + "Expr."
CT = "(Lean.RArray.leaf Real.pi)"
def natfix(k, d):
    # goal: 1 * cast 12 = ?e * d  (assigns ?e := cast k)
    return (f"exact {E}eq_of_toPoly_eq {CT} ({E}mul ({E}num 1) ({E}natCast 12)) "
            f"({E}mul ({E}natCast {k}) ({E}num {d})) rfl")
def factor(h, num, k):
    # goal: (B ^ (1/d)) ^ (11+1) = ?y  ;  assigns ?y := B ^ k
    return ["apply Eq.trans", "apply Eq.symm", f"apply Real.rpow_mul_natCast {h}",
            "apply Eq.trans", "apply congrArg",
            "apply Eq.trans", "apply div_mul_eq_mul_div",
            "apply div_eq_of_eq_mul", f"exact {'four_ne_zero' if num == 4 else 'three_ne_zero'}",
            natfix(k, num),
            "apply Real.rpow_natCast"]
St = ["intro A V hA hV h",
      f"apply Iff.mp (one_le_pow_iff_of_nonneg (mul_nonneg (Real.rpow_nonneg {hX} (Div.div 1 4)) (Real.rpow_nonneg {hY} (Div.div 1 3))) (Nat.succ_ne_zero 11))",
      "apply le_of_eq_of_le'", "apply Eq.symm", "apply mul_pow",
      "apply le_of_eq_of_le'", "apply Eq.symm",
      "apply congr", "apply congrArg"] + factor(hX, 4, 3) + factor(hY, 3, 4)
St += ["apply le_of_eq_of_le'", "apply Eq.symm",
       f"apply Iff.mpr (eq_div_iff {ne('yy ^ 4')})",
       "apply Eq.trans", "apply Eq.symm", f"apply Eq.trans (Eq.refl {pre('XX ^ 3 * (YY * yy) ^ 4', SUB)})"]
St += ident("XX ^ 3 * (YY * yy) ^ 4", "XX ^ 3 * YY ^ 4 * yy ^ 4", SUB)
St += ["apply Eq.trans", "apply congrArg", "apply congrArg (Monoid.npow 4)",
       "apply Eq.trans", "apply div_mul_div_comm",
       f"apply Iff.mpr (div_eq_one_iff_eq {ne('A * (2 * pi ^ 2)')})", "apply mul_comm",
       "apply Eq.trans", "apply Eq.symm", f"apply Eq.trans (Eq.refl {pre('XX ^ 3', SUB)})"]
St += ident("XX ^ 3", "XX ^ 3 * 1 ^ 4", SUB)
St += ["apply congrArg (Monoid.npow 3)",
       "apply Eq.symm", f"apply Eq.trans (Eq.refl {pre(x, SUB)})", "apply Eq.symm",
       f"apply Iff.mpr (div_eq_div_iff {ne('2 * pi ^ 2')} {ne('pi ^ 2')})"]
St += ident(f"4 * V * pi ^ 2", f"2 * V * (2 * pi ^ 2)", SUB)
St += [f"apply Iff.mpr (one_le_div {pos('yy ^ 4', {}, dict(HP, yy=pos(y, {}, HP, SUB)), SUB)})", "exact h"]
save("rpow-reduction", St)
