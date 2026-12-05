"""Generate step lists for the remaining kn-lyap targets (restricted proof language).
Premise placeholders {CI},{CN},{CINEQ},{LR},{MB},{HGM},{EM} are substituted with Mitty_<fp>.result names."""
import json, sys
from reflect import parse, expr, ctx, refl

FP = {
 'CI': '87d7cf13d595e4a779fd74ec9686075bd8d1074b882b046e356d524cc8d12d64',
 'CN': '36aeb40f87515ab3c9150b8dd9deeaaba8774c6f027ccfd5dd6f6520bd52d0da',
 'CINEQ': '44d483139a87b9b34c3a47e608d00fc32006dadf62438baed53cada86cbfd0e4',
 'LR': '578abb9d0c326682e70f6f53808dd9ee7574101d48de48c3498fed29d8ddb4a7',
 'MB': 'b53580cbb27a5657d71b07c4d945cb35791176f890ea9a4136930d0ef02b4cfc',
 'HGM': '797f95659597ada2338860f8e34b5b84c16c3001d533c73658da3617bfb84212',
 'EM': '6932676b407a06a6d3c06139c5cdc9e81282d59ba46c3bef7dea7ebd26a15133',
}
def real_names():
    return {k: f"Mitty_{v}.result" for k, v in FP.items()}

def sum_reify(C, L, Rs, V):
    """Steps proving the goal  L = ((R1 + R2) + ...) + Rk  by Lean.Grind.CommRing reflection, one summand per step."""
    e = lambda x: expr(parse(x), V)
    def go(k, out):
        if k == 1:
            out.append(f"exact Eq.symm (Lean.Grind.CommRing.Expr.denote_toPoly {C} {e(Rs[0])})"); return
        out += ["apply Eq.trans", "apply congr", "apply congrArg"]
        go(k - 1, out)
        out.append(f"exact Eq.symm (Lean.Grind.CommRing.Expr.denote_toPoly {C} {e(Rs[k-1])})")
        out += ["apply Eq.symm", "apply Lean.Grind.CommRing.Poly.denote_combine"]
    out = [f"apply Eq.trans (Eq.symm (Lean.Grind.CommRing.Expr.denote_toPoly {C} {e(L)}))", "apply Eq.symm", "apply Eq.trans"]
    go(len(Rs), out)
    return out + ["apply congrArg", "rfl"]

def core_nonneg():
    s = ["intro m x t hm hx ht"] + ["apply add_nonneg"] * 9
    hm, hx, ht, six = "exact le_of_lt hm", "exact hx", "exact le_of_lt ht", "exact le_of_lt Nat.ofNat_pos"
    MN = "apply mul_nonneg"
    # R1 t * x^4
    s += [MN, ht, "exact pow_nonneg hx 4"]
    # R2 ((6*m)*t)*x * (x-m)^2
    s += [MN, MN, MN, MN, six, hm, ht, hx, "apply sq_nonneg"]
    # R3 ((6*m^3)*t)*x
    s += [MN, MN, MN, six, "exact pow_nonneg (le_of_lt hm) 3", ht, hx]
    # R4 x^2 * (2t-4m^2)^2
    s += [MN, "exact pow_nonneg hx 2", "apply sq_nonneg"]
    # R5 (m^2*t)*x^2
    s += [MN, MN, "exact pow_nonneg (le_of_lt hm) 2", ht, "exact pow_nonneg hx 2"]
    # R6 (m*x)*(..)^2
    s += [MN, MN, hm, hx, "apply sq_nonneg"]
    # R7 ((3*m)*x)*t^2
    s += [MN, MN, MN, six, hm, hx, "exact pow_nonneg (le_of_lt ht) 2"]
    # R8 (4*m^4)*t
    s += [MN, MN, six, "exact pow_nonneg (le_of_lt hm) 4", ht]
    # R9 (8*m^2)*t^2
    s += [MN, MN, six, "exact pow_nonneg (le_of_lt hm) 2", "exact pow_nonneg (le_of_lt ht) 2"]
    # R10 4*t^3
    s += [MN, six, "exact pow_nonneg (le_of_lt ht) 3"]
    return s

def core_ineq():
    return ["intro m r t hm hr ht", "apply Iff.mp sub_nonneg", "apply Eq.trans_ge",
            "exact Eq.symm ({CI} m r t)", "apply {CN}", "exact hm", "exact Iff.mpr sub_nonneg hr", "exact ht"]

def lambda_rewrite():
    V = ['m', 'r0', 'q']
    A = "(m - r0) ^ 2 * (4 * q ^ 2 - 3 * m * r0)"
    B = "(q ^ 2 - m * r0) * (r0 * (3 * m + r0) - 2 * q ^ 2) ^ 2"
    C = "(r0 - m) ^ 2 * (4 * (m * r0 - q ^ 2) - m * r0)"
    D = "(m * r0 - q ^ 2) * (r0 ^ 2 + m * r0 + 2 * (m * r0 - q ^ 2)) ^ 2"
    return ["intro m r0 q", "apply Eq.trans", "apply Eq.symm", "apply neg_div_neg_eq",
            "apply congr", "apply congrArg",
            "exact " + refl("-(" + A + ")", C, V), "exact " + refl("-(" + B + ")", D, V)]

def mass_bound():
    hr1 = "(lt_of_lt_of_le hm hr)"
    HQ = f"(add_pos (add_pos (pow_pos {hr1} 2) (mul_pos hm {hr1})) (mul_pos Nat.ofNat_pos ht))"
    HD = f"(mul_pos ht (pow_pos {HQ} 2))"
    return ["intro m r t hm hr ht", "apply le_of_le_of_eq'",
            f"exact le_of_le_of_eq (div_le_div_of_nonneg_right ({{CINEQ}} m r t hm hr ht) (le_of_lt (mul_pos (mul_pos Nat.ofNat_pos (pow_pos hm 2)) {HD}))) (IsUnit.div_mul_left (Ne.isUnit (ne_of_gt {HD})))",
            "apply Eq.symm", "apply mul_div_mul_left", "exact ne_of_gt (mul_pos Nat.ofNat_pos (pow_pos hm 2))"]

def entropy_mass():
    D = "(HSub.hSub (HSub.hSub (HPow.hPow m 2) (HPow.hPow a 2)) (HPow.hPow q 2))"
    HD = "(Iff.mpr sub_nonneg (Iff.mpr le_sub_iff_add_le' h))"
    HDle = "(le_trans (Iff.mpr sub_le_iff_le_add (le_add_of_nonneg_right (sq_nonneg q))) (Iff.mpr sub_le_iff_le_add (le_add_of_nonneg_right (sq_nonneg a))))"
    HMS = f"(Iff.mpr sub_nonneg (le_of_le_of_eq (Real.sqrt_le_sqrt {HDle}) (Real.sqrt_sq (le_of_lt hm))))"
    HDS = f"(le_of_eq (Eq.symm (sub_eq_zero_of_eq (Eq.symm (Real.sq_sqrt {HD})))))"
    HZ = f"add_nonneg (add_nonneg (add_nonneg (mul_nonneg (le_of_lt hm) {HMS}) (mul_nonneg (le_of_lt hm) {HMS})) (sq_nonneg q)) {HDS}"
    V = ['m', 's', 'a', 'q']
    Z = "(m * (m - s) + m * (m - s) + q ^ 2 + ((m ^ 2 - a ^ 2 - q ^ 2) - s ^ 2))"
    X = f"{Z} + {Z} + {Z} + {Z}"
    Y = "16 * m ^ 2 - 4 * ((m + s) ^ 2 + a ^ 2)"
    ctxs = f"(Lean.RArray.branch 2 (Lean.RArray.branch 1 (Lean.RArray.leaf m) (Lean.RArray.leaf (Real.sqrt {D}))) (Lean.RArray.branch 3 (Lean.RArray.leaf a) (Lean.RArray.leaf q)))"
    R = ["apply Eq.symm"] + sum_reify(ctxs, Y, [Z] * 4, V)
    return ["intro m a q hm h", "apply le_of_eq_of_le'", "apply Eq.symm", "apply Eq.trans", "apply congrArg",
            "apply mul_left_comm", "apply IsUnit.div_mul_right", "exact Ne.isUnit (ne_of_gt Real.pi_pos)",
            "apply one_div_le_one_div_of_le", "apply mul_pos", "exact Nat.ofNat_pos",
            "apply add_pos_of_pos_of_nonneg", "apply pow_pos", "apply add_pos_of_pos_of_nonneg", "exact hm",
            "apply Real.sqrt_nonneg", "apply sq_nonneg", "apply Iff.mp sub_nonneg", "apply le_of_le_of_eq",
            "apply add_nonneg", "apply add_nonneg", "apply add_nonneg"] + ["exact " + HZ] * 4 + R

def horizon():
    return ["intro m a q", "apply le_add_of_nonneg_right", "apply Real.sqrt_nonneg"]

HGM_INLINE = "(le_add_of_nonneg_right (Real.sqrt_nonneg (HSub.hSub (HSub.hSub (HPow.hPow m 2) (HPow.hPow a 2)) (HPow.hPow q 2))))"
def parent():
    # horizon-ge-mass is verified but the context ranker never offers it for the parent, so it is inlined.
    return [s.replace("({HGM} m a q)", HGM_INLINE) for s in parent_skeleton()]
def parent_skeleton():
    return ["intro m a q r0 hm h hr hring",
            "apply Eq.trans_le ({LR} m r0 q)",
            "apply le_trans",
            "apply {MB}",
            "exact hm",
            "exact le_of_lt (lt_of_le_of_lt ({HGM} m a q) hr)",
            "apply Iff.mpr sub_pos",
            "apply lt_of_le_of_lt (le_trans (le_add_of_nonneg_left (sq_nonneg a)) h)",
            "apply lt_of_eq_of_lt (pow_two m)",
            "exact mul_lt_mul_of_pos_left (lt_of_le_of_lt ({HGM} m a q) hr) hm",
            "exact {EM} m a q hm h"]

ALL = {'core-nonneg': core_nonneg, 'core-ineq': core_ineq, 'lambda-rewrite': lambda_rewrite,
       'mass-bound': mass_bound, 'entropy-mass': entropy_mass, 'horizon-ge-mass': horizon, 'parent': parent}
def render(steps, names):
    out = []
    for s in steps:
        for k, v in names.items(): s = s.replace('{' + k + '}', v)
        out.append(s)
    return out
if __name__ == "__main__":
    names = real_names()
    for k, f in ALL.items():
        s = render(f(), names)
        json.dump(s, open(f"{k}.steps.json", "w"), indent=1)
        print(k, len(s), max(map(len, s)), file=sys.stderr)
