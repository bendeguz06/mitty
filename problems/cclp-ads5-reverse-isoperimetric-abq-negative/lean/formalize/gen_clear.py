"""clear-denominators: A/(2pi^2) = N/d, 2V/pi^2 = W/(3E), then cross-multiply:
W^3 d^4 - N^4 (3E)^3 = d^4 F (d = Xa Xb rp, E = Xa^2 Xb^2 rp^2)."""
from fz import *
from defs import *
INF = {"XA": Xa, "XB": Xb, "AL": al, "BE": be, "NN": N, "W1": W1, "W2": W2, "W3": W3}
SUB = {k: pre(v) for k, v in INF.items()}
SUB["pi"] = "Real.pi"
n1 = "pi ^ 2 * AL * BE * W1"; n2 = "pi ^ 2 * a * b * q * W2"; n3 = "pi ^ 2 * q ^ 2 * W3"
d1 = "6 * XA ^ 2 * XB ^ 2 * rp ^ 2"; d2 = "3 * XA ^ 2 * XB ^ 2 * rp ^ 2"; d3 = d1
WW = "AL * BE * W1 - 2 * a * b * q * W2 + q ^ 2 * W3"
SUB["WW"] = pre(WW, SUB)
for k, v in (("T1", f"{n1} / ({d1})"), ("T2", f"{n2} / ({d2})"), ("T3", f"{n3} / ({d3})")):
    SUB[k] = pre(v, SUB)
d = "XA * XB * rp"
SUBN = dict(SUB, N2=pre(n2, SUB))
HP = {"rp": "hrp", "XA": "(Iff.mpr sub_pos ha)", "XB": "(Iff.mpr sub_pos hb)", "pi": "Real.pi_pos"}
ne = lambda e: f"(LT.lt.ne' {pos(e, {}, HP, SUB)})"
TA = f"T1 * ({d1}) - 2 * (T2 * ({d2})) + T3 * ({d3})"
check_identity(TA, f"2 * (T1 - T2 + T3) * ({d2})")
check_identity(f"{n1} - 2 * ({n2}) + {n3}", "(WW) * pi ^ 2", {"WW": WW})
F = "WW ^ 3 - 27 * rp ^ 2 * NN ^ 4 * XA ^ 2 * XB ^ 2"
check_identity(f"({d}) ^ 4 * ({F})", f"WW ^ 3 * ({d}) ^ 4 - NN ^ 4 * ({d2}) ^ 3")
St = ["intro rp a b q g hrp ha hb hF",
      "apply le_of_eq_of_le",
      "apply Eq.trans",
      "apply congrArg (Monoid.npow 4)",
      "apply Eq.symm",
      f"apply Eq.trans (Eq.refl {pre(f'NN / ({d})', SUB)})",
      "apply Eq.symm",
      # eq1: A / (2 pi^2) = N / d
      f"apply Iff.mpr (div_eq_div_iff {ne('2 * pi ^ 2')} {ne(d)})",
      "apply Eq.trans",
      "apply IsUnit.div_mul_cancel", "exact Ne.isUnit " + ne(d),
      "apply mul_comm",
      "apply div_pow",
      "apply le_of_eq_of_le'",
      "apply Eq.symm",
      "apply Eq.trans",
      "apply congrArg (Monoid.npow 3)",
      "apply Eq.symm",
      f"apply Eq.trans (Eq.refl {pre(f'WW / ({d2})', SUB)})",
      "apply Eq.symm",
      # eq2: 2 V / pi^2 = W / (3E)
      f"apply Iff.mpr (div_eq_div_iff {ne('pi ^ 2')} {ne(d2)})",
      "apply Eq.trans", "apply mul_right_comm",
      "apply Eq.trans", "apply congr", "apply congrArg",
      "apply Eq.symm", f"apply Eq.trans (Eq.refl {pre(d1, SUB)})"]
St += ident(d1, f"2 * ({d2})", SUB)
St += ["rfl",
       "apply Eq.trans", "apply mul_comm",
       "apply Eq.trans",
       "apply Eq.trans", "apply add_mul",
       "apply congr", "apply congrArg",
       "apply Eq.trans", "apply sub_mul",
       "apply congr", "apply congrArg",
       "apply IsUnit.div_mul_cancel", "exact Ne.isUnit " + ne(d1),
       "apply Eq.trans", "apply div_mul_eq_mul_div",
       "apply div_eq_of_eq_mul", "exact " + ne(d2),
       "apply Eq.symm", f"apply Eq.trans (Eq.refl {pre(f'2 * N2 * ({d2})', SUBN)})"]
St += ident(f"2 * N2 * ({d2})", f"N2 * ({d1})", SUBN)
St += ["apply IsUnit.div_mul_cancel", "exact Ne.isUnit " + ne(d1)]
SUB2 = {k: v for k, v in SUB.items() if k != "WW"}
St += ident(f"{n1} - 2 * ({n2}) + {n3}", f"({WW}) * pi ^ 2", SUB2)
St += ["apply div_pow",
       "apply le_of_sub_nonneg",
       "apply le_of_eq_of_le'",
       "apply Eq.symm",
       "apply div_sub_div",
       "exact " + ne(f"({d2}) ^ 3"), "exact " + ne(f"({d}) ^ 4"),
       "apply div_nonneg",
       "apply le_of_le_of_eq",
       f"exact mul_nonneg (pow_nonneg {nonneg(d, {}, HP, SUB)} 4) hF"]
St += ident(f"({d}) ^ 4 * ({F})", f"WW ^ 3 * ({d}) ^ 4 - ({d2}) ^ 3 * NN ^ 4", SUB)
St += ["exact " + nonneg(f"({d2}) ^ 3 * ({d}) ^ 4", {}, HP, SUB)]
save("clear-denominators", St)
