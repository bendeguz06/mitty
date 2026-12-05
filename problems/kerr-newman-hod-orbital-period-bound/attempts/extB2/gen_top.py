"""Generator for the B2 top kn-hod-tmin-mono-spin, modelled on extB1's tmin-mono-charge (imports its helpers).
Writes tmin-mono-spin.steps.json."""
import json, os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("genB1", os.path.join(HERE, "..", "extB1", "gen.py"))
sys.path.insert(0, os.path.join(HERE, "..", "extB1"))
B1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(B1)
sys.path.pop(0)
sys.path.insert(0, HERE)
import gen as G2
L, X, P3, HQ, HM3 = B1.L, B1.X, B1.P3, B1.HQ, B1.HM3
RP, HRM0, HR0, P20pi, WITpi, EQ4 = B1.RP, B1.HRM0, B1.HR0, B1.P20pi, B1.WITpi, B1.EQ4
X2 = "HSub.hSub (HSub.hSub (HPow.hPow M 2) (HPow.hPow a2 2)) (HPow.hPow Q 2)"
PPa2 = G2.pre("r0 ^ 2 * (T0 ^ 2 - 4 * p ^ 2 * (r0 ^ 2 + a2 ^ 2)) - (2 * M * r0 - Q ^ 2) * (T0 - 2 * p * a2) ^ 2", {'p': 'Real.pi'})
T0POS = "(And.left (And.right hT))"
H3 = "(And.left (And.right (And.right hT)))"
HMAX = f"({L('max-property')} M a Q Real.pi T0 hM Real.pi_pos hK {T0POS} (And.right (And.right (And.right hT))))"
HRM = f"(lt_of_le_of_lt (le_add_of_nonneg_right (Real.sqrt_nonneg ({X}))) hi)"
HY = f"(le_of_not_gt (mt ({L('key')} M a Q r0 T0 Real.pi hM Real.pi_pos hK {HRM} (le_of_lt {T0POS})) (not_lt_of_ge {H3})))"
HP0 = f"(le_antisymm ({HMAX} r0 (And.left hT)) {H3})"
HSQ = "(sq_lt_sq' (lt_of_lt_of_le (Iff.mpr neg_lt_zero (lt_of_le_of_lt ha haa)) ha) haa)"
# horizon-mono inlined (its verified proof is add_lt_add_left (Real.sqrt_lt_sqrt h0 h1) M)
MONO = f"(add_lt_add_left (Real.sqrt_lt_sqrt (Iff.mpr sub_nonneg (Iff.mpr le_sub_iff_add_le' hK2)) (sub_lt_sub_right (sub_lt_sub_left {HSQ} (HPow.hPow M 2)) (HPow.hPow Q 2))) M)"
import re
# horizon-delta inlined (not offered by the context): extB1's verified steps with r := r0, hr := Eq.symm hb
_hd = json.load(open(os.path.join(HERE, "..", "extB1", "steps", "horizon-delta.json")))[1:]
HDELTA = [re.sub(r"(?<![A-Za-z0-9_.'])hr(?![A-Za-z0-9_'])", "(Eq.symm hb)", re.sub(r"(?<![A-Za-z0-9_.'])r(?![A-Za-z0-9_'])", "r0", x)) for x in _hd]
steps = ["intro M a a2 Q hM ha haa hK hK2",
    f"apply Exists.elim ({L('minimiser')} M a Q Real.pi hM Real.pi_pos hK)",
    "intro r0 h", "apply Exists.elim h", "intro T0 hT",
    f"apply Or.elim (Classical.em (LT.lt 0 {PPa2}))", "intro hg",
    f"apply Exists.elim ({L('ivt')} M a2 Q r0 Real.pi T0 (le_of_lt {T0POS}) ({L('p0-neg')} M a2 Q r0 Real.pi hM Real.pi_pos {HQ} {HRM0}) hg)",
    "intro T1 hT1",
    f"apply Exists.elim ({L('ivt')} M a Q {P3} Real.pi {P20pi} (le_of_lt (mul_pos (mul_pos Nat.ofNat_pos Real.pi_pos) hM)) ({L('p0-neg')} M a Q {P3} Real.pi hM Real.pi_pos {HQ} (le_of_lt {HM3})) (And.right {WITpi}))",
    "intro Tw hTw",
    # sinf-compare inlined: lt_of_le_of_lt (csInf_le BDD MEM) (lt_of_lt_of_le T1<T0 (le_csInf NE LB))
    "apply lt_of_le_of_lt", "apply csInf_le", "apply Exists.intro 0",
    "intro t ht", "apply Exists.elim ht", "intro r hr", "exact le_of_lt (And.left (And.right hr))",
    f"exact Exists.intro r0 (And.intro (lt_of_lt_of_le {MONO} (And.left hT)) (And.intro (And.left hT1) (Iff.mpr ({EQ4} M a2 Q r0 T1 Real.pi (ne_of_gt {HR0})) (And.right (And.right hT1)))))",
    "apply lt_of_lt_of_le (And.left (And.right hT1))", "apply le_csInf",
    f"exact Exists.intro Tw (Exists.intro {P3} (And.intro (And.left {WITpi}) (And.intro (And.left hTw) (Iff.mpr ({EQ4} M a Q {P3} Tw Real.pi (ne_of_gt (lt_trans hM {HM3}))) (And.right (And.right hTw))))))",
    "intro t ht", "apply Exists.elim ht", "intro r hr",
    f"exact And.right (And.right (And.right hT)) r t (le_of_lt (And.left hr)) (And.left (And.right hr)) (le_of_eq (Eq.symm (Iff.mp ({EQ4} M a Q r t Real.pi (ne_of_gt (lt_of_lt_of_le hM (le_trans (le_add_of_nonneg_right (Real.sqrt_nonneg ({X}))) (le_of_lt (And.left hr)))))) (And.right (And.right hr)))))",
    # not (gain) branch: derive the gain, contradiction
    "intro hn", "apply False.elim", "apply hn",
    "apply Or.elim (lt_or_eq_of_le (And.left hT))",
    "intro hi",
    f"apply {L('spin-gain-interior')} M a a2 Q r0 T0 Real.pi hM Real.pi_pos ha haa hK2 {HRM} {HY} {HP0}",
    f"apply {L('fermat')} M a Q Real.pi T0 r0 {RP} hi", "intro r hr", f"exact le_trans ({HMAX} r (le_of_lt hr)) {H3}",
    "intro hb",
    f"apply {L('spin-gain-horizon')} M a a2 Q r0 T0 Real.pi hM Real.pi_pos ha haa hK2 {HRM0}",
    *HDELTA, f"exact {H3}"]
json.dump(steps, open(os.path.join(HERE, "tmin-mono-spin.steps.json"), "w"), indent=1)
print(len(steps), max(map(len, steps)))
