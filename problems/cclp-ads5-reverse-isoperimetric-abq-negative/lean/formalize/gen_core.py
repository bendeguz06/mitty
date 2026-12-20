"""core-poly: F = W^3 - 27 rp^2 N^4 Xa^2 Xb^2 >= 0 via the paper's AM-GM route:
27 rp^2 N^4 Xa^2 Xb^2 = K N^4 <= K * al be Xq Yq = 27 u v w <= (u+v+w)^3 = W^3."""
from fz import *
from defs import *
INF = {"XA": Xa, "XB": Xb, "AL": al, "BE": be, "NN": N, "XQ": Xq, "YQ": Yq}
SUB = {k: pre(v) for k, v in INF.items()}
U, V, WW = "AL * BE * XA * XB * rp ^ 2", "XB * XQ", "XA * YQ"
KK = "27 * XA ^ 2 * XB ^ 2 * rp ^ 2"
PP = "AL * BE * XQ * YQ"
D = "q ^ 2 * ((a ^ 2 + b ^ 2) * rp ^ 2 * NN ^ 2 + a ^ 2 * b ^ 2 * q ^ 2 * (rp ^ 2) ^ 2)"
S = f"{U} + {V} + {WW}"
HP = {"rp": "hrp", "XA": "(Iff.mpr sub_pos ha)", "XB": "(Iff.mpr sub_pos hb)"}
H = {"AL": nonneg(al), "BE": nonneg(be), "XQ": nonneg(Xq), "YQ": nonneg(Yq)}
# sanity (sympy): base identities and atom identities
check_identity(f"{KK} * NN ^ 4", f"27 * rp ^ 2 * NN ^ 4 * XA ^ 2 * XB ^ 2", INF)
check_identity(D, f"{PP} - NN ^ 4", INF)
check_identity(f"27 * ({U}) * ({V}) * ({WW})", f"({KK}) * ({PP})", INF)
check_identity(S, W, INF)
uvw = {"u": pre(U, SUB), "v": pre(V, SUB), "w": pre(WW, SUB)}
CERT = "(u + v + w) * ((u - v) ^ 2 + (v - w) ^ 2 + (w - u) ^ 2) + 6 * (u * (v - w) ^ 2 + v * (w - u) ^ 2 + w * (u - v) ^ 2)"
check_identity(CERT, "2 * ((u + v + w) ^ 3 - 27 * u * v * w)")
nnu = {k: nonneg_t(parse(x), H, HP, SUB) for k, x in (("u", U), ("v", V), ("w", WW))}
sq = lambda x, y: f"(sq_nonneg (Sub.sub {uvw[x]} {uvw[y]}))"
St = ["intro rp a b q g hrp hg ha hb habq hnum",
      "apply sub_nonneg_of_le",
      "apply le_of_eq_of_le",
      "apply Eq.symm",
      f"apply Eq.trans (Eq.refl {pre(KK + ' * NN ^ 4', SUB)})"]
St += ident(f"{KK} * NN ^ 4", "27 * rp ^ 2 * NN ^ 4 * XA ^ 2 * XB ^ 2", SUB)
St += ["apply le_trans",
       "apply mul_le_mul_of_nonneg_left",
       f"apply Eq.mpr (Eq.refl (LE.le {pre('NN ^ 4', SUB)} {pre(PP, SUB)}))",
       "apply le_of_sub_nonneg",
       "apply le_of_le_of_eq",
       "exact " + nonneg(D, H, HP, SUB)]
St += ident_sq(expand(D, INF), expand(f"{PP} - NN ^ 4", INF), ["rp"])
St += ["exact " + nonneg(KK, H, HP, SUB),
       "apply le_of_eq_of_le",
       "apply Eq.symm",
       f"apply Eq.trans (Eq.refl {pre(f'27 * ({U}) * ({V}) * ({WW})', SUB)})"]
St += ident(f"27 * ({U}) * ({V}) * ({WW})", f"({KK}) * ({PP})", SUB)
St += ["apply le_of_eq_of_le'",
       "apply Eq.symm",
       "apply congrArg (Monoid.npow 3)",
       "apply Eq.symm",
       f"apply Eq.trans (Eq.refl {pre(S, SUB)})"]
St += ident_sq(expand(S, INF), W, ["rp", "g"])
St += ["apply le_of_sub_nonneg",
       "apply Iff.mp (mul_nonneg_iff_of_pos_left two_pos)",
       "apply le_of_le_of_eq",
       "apply add_nonneg",
       "apply mul_nonneg",
       f"exact add_nonneg (add_nonneg {nnu['u']} {nnu['v']}) {nnu['w']}",
       f"exact add_nonneg (add_nonneg {sq('u', 'v')} {sq('v', 'w')}) {sq('w', 'u')}",
       "apply mul_nonneg", "exact Nat.ofNat_nonneg 6",
       "apply add_nonneg", "apply add_nonneg",
       f"exact mul_nonneg {nnu['u']} {sq('v', 'w')}",
       f"exact mul_nonneg {nnu['v']} {sq('w', 'u')}",
       f"exact mul_nonneg {nnu['w']} {sq('u', 'v')}",
       ] + ident(CERT, "2 * ((u + v + w) ^ 3 - 27 * u * v * w)", uvw, ["u", "v", "w"])
save("core-poly", St)
