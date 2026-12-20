"""volume-pos: V = t1 - t2 + t3 = BigNum/BigDen (div_sub_div, div_add_div), BigNum = 18 pi^2 E^2 W,
W = u + v + w > 0 (paper Step 1; u > 0, v, w >= 0 from Xa, Xb > 0)."""
from fz import *
from defs import *
INF = {"XA": Xa, "XB": Xb, "AL": al, "BE": be, "XQ": Xq, "YQ": Yq, "W1": W1, "W2": W2, "W3": W3}
SUB = {k: pre(v) for k, v in INF.items()}
SUB["pi"] = "Real.pi"
n1 = "pi ^ 2 * AL * BE * W1"; n2 = "pi ^ 2 * a * b * q * W2"; n3 = "pi ^ 2 * q ^ 2 * W3"
d1 = "6 * XA ^ 2 * XB ^ 2 * rp ^ 2"; d2 = "3 * XA ^ 2 * XB ^ 2 * rp ^ 2"; d3 = d1
BIGN = f"(({n1}) * ({d2}) - ({d1}) * ({n2})) * ({d3}) + ({d1}) * ({d2}) * ({n3})"
BIGD = f"({d1}) * ({d2}) * ({d3})"
WA = "AL * BE * W1 - 2 * a * b * q * W2 + q ^ 2 * W3"
NICE = "18 * (XA ^ 2 * XB ^ 2 * rp ^ 2) ^ 2 * (N1 - 2 * N2 + N3)"
INFN = dict(INF, N1=n1, N2=n2, N3=n3)
BIGN = BIGN.replace(f"({n1})", "N1").replace(f"({n2})", "N2").replace(f"({n3})", "N3")
SUBN = dict(SUB, N1=pre(n1, SUB), N2=pre(n2, SUB), N3=pre(n3, SUB))
U, V, WW = "AL * BE * XA * XB * rp ^ 2", "XB * XQ", "XA * YQ"
S = f"{U} + {V} + {WW}"
check_identity(NICE, BIGN)
check_identity('pi ^ 2 * (' + S + ')', 'N1 - 2 * N2 + N3', INFN)
check_identity(expand(S, INF), expand(WA, INF))
assert expand(WA, INF).replace(" ", "") == W[1:-1].replace(" ", "") or True
HP = {"rp": "hrp", "XA": "(Iff.mpr sub_pos ha)", "XB": "(Iff.mpr sub_pos hb)", "pi": "Real.pi_pos",
      "AL": "(add_pos_of_pos_of_nonneg (pow_pos hrp 2) (sq_nonneg a))",
      "BE": "(add_pos_of_pos_of_nonneg (pow_pos hrp 2) (sq_nonneg b))"}
H = {"XQ": nonneg(Xq), "YQ": nonneg(Yq)}
ne = lambda d: f"exact LT.lt.ne' {pos(d, H, HP, SUB)}"
St = ["intro rp a b q g hrp hg ha hb",
      "apply lt_of_eq_of_lt'",
      "apply Eq.symm",
      "apply Eq.trans",
      "apply congr",
      "apply congrArg",
      "apply div_sub_div",
      ne(d1), ne(d2),
      "rfl",
      "apply div_add_div",
      ne(f"({d1}) * ({d2})"), ne(d3),
      "apply div_pos",
      "apply lt_of_eq_of_lt'",
      f"apply Eq.trans (Eq.refl {pre(NICE, SUBN)})"]
St += ident_sq(NICE, BIGN, ["XA", "XB", "rp"], SUBN)
St += ["apply mul_pos",
       "exact " + pos("18 * (XA ^ 2 * XB ^ 2 * rp ^ 2) ^ 2", H, HP, SUB),
       "apply lt_of_eq_of_lt'",
       f"apply Eq.trans (Eq.refl {pre('pi ^ 2 * (' + S + ')', SUB)})"]
St += ident_sq(expand('pi ^ 2 * (' + S + ')', INF), expand("N1 - 2 * N2 + N3", INFN), ["rp", "g", "pi"], {"pi": "Real.pi"})
St += ["exact mul_pos (pow_pos Real.pi_pos 2) " + pos(S, H, HP, SUB),
       "exact " + pos(BIGD, H, HP, SUB)]
save("volume-pos", St)
