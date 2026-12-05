"""Generate restricted-language step lists for the kn-lyap-sharp-* targets and the sharp parent.
Premise placeholders {NAME} are substituted with Mitty_<fp>.result (real run) or stand-in names (scratch)."""
import json, sys, os
from reflect import parse, expr, ctx, refl
P = "Lean.Grind.CommRing."
FP = {
 'ID': 'a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182',
 'NN': '503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4',
 'POLY': 'c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6',
 'LB': '0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b',
 'SQID': '572ce1ccc31a39a58640f8350db7ce7d91a6dbb119cd64113b01edbf5c91414f',
 'SQB': '7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b',
 'ENTID': 'f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1',
 'ENT': '0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf',
 'COMB': 'b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709',
 'PI': 'e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f',
 'LR': '578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7',
 'HGM': '797f95659597ada2338860f8e34b5b84c16c3001d533c73658da3617bfb84212',
}
LIMIT = 1900

def reify(node, C, V, out):
    """Steps proving  <node> = Poly.denote C ?P  (goal RHS a metavariable), splitting on + * ^ when too long."""
    s = f"exact Eq.symm ({P}Expr.denote_toPoly {C} {expr(node, V)})"
    if len(s) <= LIMIT:
        out.append(s); return
    k = node[0]
    if k in ('+', '*'):
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out); reify(node[2], C, V, out)
        out += ["apply Eq.symm", f"apply {P}Poly.denote_" + ('combine' if k == '+' else 'mul')]
        return
    if k == '^':
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        reify(node[1], C, V, out)
        out += ["rfl", "apply Eq.symm", f"apply {P}Poly.denote_pow"]
        return
    raise ValueError(f"cannot split node {k} of length {len(s)}")

def identity(lhs, rhs, V, C=None):
    """Steps proving lhs = rhs (goal) by splitting reflection."""
    C = C or ctx(V)
    out = ["apply Eq.trans"]
    reify(parse(lhs), C, V, out)
    out += ["apply Eq.symm", "apply Eq.trans"]
    reify(parse(rhs), C, V, out)
    return out + ["apply congrArg", "rfl"]

def stmt(name):
    here = os.path.dirname(os.path.abspath(__file__))
    return json.load(open(os.path.join(here, f"../../lean/{name}.target.json")))['statement']

def split_eq(s):
    body = s.split(',', 1)[1].strip()
    l, r = body.split(' = ')
    return l, r

def sharp_identity():
    l, r = split_eq(stmt('sharp-identity'))
    return ["intro m r Q"] + identity(l, r, ['m', 'r', 'Q'])

def sharp_sqrt_id():
    l, r = split_eq(stmt('sharp-sqrt-id'))
    return ["intro m a q", "exact " + refl(l, r, ['m', 'a', 'q'])]

def sharp_entropy_id():
    l, r = split_eq(stmt('sharp-entropy-id'))
    return ["intro m a q w", "exact " + refl(l, r, ['m', 'a', 'q', 'w'])]

NUM = "exact le_of_lt Nat.ofNat_pos"
MN, AN = "apply mul_nonneg", "apply add_nonneg"
def sharp_nonneg():
    hm, hx, hQ = "exact le_of_lt hm", "exact hx", "exact hQ"
    hmQ = "exact Iff.mpr sub_nonneg hQm"
    pm = lambda k: f"exact pow_nonneg (le_of_lt hm) {k}"
    s = ["intro m x Q hm hx hQ hQm", AN, AN, AN]
    # T1: (21 * Q^2) * (x * (640 m^4 + 160 x^4 + (m*x) * ((40x-23m)^2 + 4831 m^2)))
    s += [MN, MN, NUM, "exact pow_nonneg hQ 2", MN, hx, AN, AN, MN, NUM, pm(4), MN, NUM, "exact pow_nonneg hx 4",
          MN, MN, hm, hx, AN, "apply sq_nonneg", MN, NUM, pm(2)]
    # T2: (3360 * (m^2-Q)^2) * (((x+m) * (x-2m)^2) * ((x^2 + (14m)x) + 4 m^2))
    s += [MN, MN, NUM, "apply sq_nonneg", MN, MN, AN, hx, hm, "apply sq_nonneg",
          AN, AN, "exact pow_nonneg hx 2", MN, MN, NUM, hm, hx, MN, NUM, pm(2)]
    # T3: ((10 * (m^2-Q)) * Q) * (x * (12096 m^4 + 672 x^4 + (m*x)*((84x-99m)^2 + 15567 m^2)))
    s += [MN, MN, MN, NUM, hmQ, hQ, MN, hx, AN, AN, MN, NUM, pm(4), MN, NUM, "exact pow_nonneg hx 4",
          MN, MN, hm, hx, AN, "apply sq_nonneg", MN, NUM, pm(2)]
    # T4: ((13440 * m^3) * (m^2-Q)) * Q^2
    s += [MN, MN, MN, NUM, pm(3), hmQ, "exact pow_nonneg hQ 2"]
    return s

def sharp_poly():
    return ["intro m r q hm hr hq", "apply Iff.mp sub_nonneg",
            "apply nonneg_of_mul_nonneg_right",
            "apply Eq.trans_ge",
            "exact Eq.symm ({ID} m r (HPow.hPow q 2))",
            "exact {NN} m (HSub.hSub r m) (HPow.hPow q 2) hm (Iff.mpr sub_nonneg hr) (sq_nonneg q) hq",
            "exact mul_pos Nat.ofNat_pos (pow_pos hm 3)"]

def sharp_lambda_bound():
    hr1 = "(lt_of_lt_of_le hm hr)"
    hP = "(Iff.mpr sub_pos hq)"
    HQ = f"(add_pos (add_pos (pow_pos {hr1} 2) (mul_pos hm {hr1})) (mul_pos Nat.ofNat_pos {hP}))"
    HD = f"(mul_pos {hP} (pow_pos {HQ} 2))"
    return ["intro m r q hm hr hq hq2", "apply Eq.trans_le", "apply Eq.symm", "apply mul_div_assoc",
            "apply le_of_le_of_eq", "apply div_le_div_of_nonneg_right", "exact {POLY} m r q hm hr hq2",
            f"exact le_of_lt {HD}", "apply IsUnit.mul_div_cancel_right", f"exact Ne.isUnit (ne_of_gt {HD})"]

D = "(HSub.hSub (HSub.hSub (HPow.hPow m 2) (HPow.hPow a 2)) (HPow.hPow q 2))"
HD = "(Iff.mpr sub_nonneg (Iff.mpr le_sub_iff_add_le' h))"
def sharp_sqrt_bound():
    return ["intro m a q hm h", "apply le_of_sq_le_sq",
            "apply Eq.trans_le", "apply Eq.trans", "apply mul_pow", "apply congrArg", "apply Real.sq_sqrt",
            f"exact {HD}",
            "apply Iff.mp sub_nonneg", "apply Eq.trans_ge", "exact Eq.symm (" + refl(*split_eq(stmt("sharp-sqrt-id")), ["m", "a", "q"]) + ")",  # SQID inlined: not offered by context
            "apply add_nonneg", "apply sq_nonneg", "apply sq_nonneg",
            "exact Iff.mpr sub_nonneg (le_trans (le_trans (le_add_of_nonneg_left (sq_nonneg a)) h) (le_mul_of_one_le_left (sq_nonneg m) one_le_two))"]

def sharp_entropy():
    V = ['m', 'w', 'q']
    C = f"(Lean.RArray.branch 1 (Lean.RArray.leaf m) (Lean.RArray.branch 2 (Lean.RArray.leaf (Real.sqrt {D})) (Lean.RArray.leaf q)))"
    L = "2 * m * (w - m) + q ^ 2"
    R = "2 * m * w - (2 * m ^ 2 - q ^ 2)"
    from reflect import expr as ex
    eq = f"Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {C} {ex(parse(L), V)} {ex(parse(R), V)} rfl"
    return ["intro m a q hm h", "apply Iff.mp sub_nonpos", "apply Eq.trans_le", "apply {ENTID}",
            "apply Eq.trans_le", "apply congrArg", "apply sub_eq_zero_of_eq", "apply Real.sq_sqrt", f"exact {HD}",
            "apply Eq.trans_le", "apply add_zero",
            "apply le_of_le_of_eq'", "apply Iff.mpr sub_nonpos", "exact {SQB} m a q hm h",
            "exact " + eq]

def sharp_combine():
    return ["intro L S B hS hSB h", "apply Or.elim (le_total 0 L)",
            "intro hL",
            "exact le_trans (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hSB (le_of_lt Nat.ofNat_pos)) hL) h",
            "intro hL",
            "exact le_trans (mul_nonpos_of_nonneg_of_nonpos (mul_nonneg (le_of_lt Nat.ofNat_pos) hS) hL) (le_of_lt Nat.ofNat_pos)"]

def sharp_pi():
    V = ['L', 'S', 'p']
    C = "(Lean.RArray.branch 1 (Lean.RArray.leaf L) (Lean.RArray.branch 2 (Lean.RArray.leaf S) (Lean.RArray.leaf Real.pi)))"
    eq = f"Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {C} {expr(parse('L * (27 * (p * S))'), V)} {expr(parse('p * (27 * S * L)'), V)} rfl"
    HP = "(mul_pos Nat.ofNat_pos (mul_pos Real.pi_pos hS))"
    return ["intro L S hS h", "apply le_of_le_of_eq'", "apply div_le_div_of_nonneg_right",
            "exact le_of_le_of_eq (mul_le_mul_of_nonneg_left h (le_of_lt Real.pi_pos)) (mul_comm Real.pi 4)",
            f"exact le_of_lt {HP}", f"apply Iff.mpr (eq_div_iff (ne_of_gt {HP}))",
            "exact " + eq]

HGM_INLINE = f"(le_add_of_nonneg_right (Real.sqrt_nonneg {D}))"
def sharp(inline_hgm=False):
    h = HGM_INLINE if inline_hgm else "({HGM} m a q)"
    s = ["intro m a q r0 hm h hr hring",
         "apply Eq.trans_le ({LR} m r0 q)",
         "apply {PI}",
         f"exact add_pos_of_pos_of_nonneg (pow_pos (lt_of_lt_of_le hm {h}) 2) (sq_nonneg a)",
         "apply {COMB}",
         f"exact le_of_lt (add_pos_of_pos_of_nonneg (pow_pos (lt_of_lt_of_le hm {h}) 2) (sq_nonneg a))",
         "exact {ENT} m a q hm h",
         "apply {LB} m r0 q hm",
         f"exact le_of_lt (lt_of_le_of_lt {h} hr)",
         f"exact lt_of_le_of_lt (le_trans (le_add_of_nonneg_left (sq_nonneg a)) h) (lt_of_eq_of_lt (pow_two m) (mul_lt_mul_of_pos_left (lt_of_le_of_lt {h} hr) hm))",
         "exact le_trans (le_add_of_nonneg_left (sq_nonneg a)) h"]
    return s

ALL = {'sharp-identity': sharp_identity, 'sharp-sqrt-id': sharp_sqrt_id, 'sharp-entropy-id': sharp_entropy_id,
       'sharp-nonneg': sharp_nonneg, 'sharp-poly': sharp_poly, 'sharp-lambda-bound': sharp_lambda_bound,
       'sharp-sqrt-bound': sharp_sqrt_bound, 'sharp-entropy': sharp_entropy, 'sharp-combine': sharp_combine,
       'sharp-pi': sharp_pi, 'sharp': lambda: sharp(inline_hgm=True)}  # horizon-ge-mass not offered by context: inlined
def render(steps, names):
    out = []
    for s in steps:
        for k, v in names.items(): s = s.replace('{' + k + '}', v)
        out.append(s)
    return out
def real_names(): return {k: f"Mitty_{v}.result" for k, v in FP.items()}
if __name__ == "__main__":
    for k, f in ALL.items():
        s = render(f(), real_names())
        json.dump(s, open(f"{k}.steps.json", "w"), indent=1)
        print(k, len(s), max(map(len, s)), file=sys.stderr)
