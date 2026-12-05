import json
SRC = "Y. Peng, 'Lower bound on the orbital period of Kerr-Newman black holes', arXiv:2503.21218v1, eqs. (4), (5), (7); EPJC 85 (2025) 1113."
LIT = [SRC,
 "G. Liu, Y. Peng, H. Huang, F. Yang, arXiv:2505.23000v2 (NPB 2026): 'Of the two algebraic branches, we take the branch, which gives the shorter period for a >= 0'; KN lower bound numerical only (Fig. 2).",
 "S. Hod, 'The fastest way to circle a black hole', PRD 84 (2011) 104024, arXiv:1201.0068, eq. (37): conjecture T_inf >= 4 pi M; Kerr case proved there.",
 "Mitty records problems/kerr-newman-hod-orbital-period-bound/ (statement.md, lit_check.md, compute/report.md)."]
P = ("Source (arXiv:2503.21218v1, verbatim): Kerr-Newman metric, Delta = r^2 - 2Mr + a^2 + Q^2, r_horizon = M + sqrt(M^2 - a^2 - Q^2). "
 "Equatorial light-speed circular motion (ds^2 = 0, dphi = 2 pi, dt = T(r)): "
 "-(1 - (2Mr - Q^2)/r^2) T(r)^2 - (4 pi a(2Mr - Q^2)/r^2) T(r) + 4 pi^2 [r^2 + a^2 + a^2(2Mr - Q^2)/r^2] = 0  (4). "
 "Closed form (5): T(r) = 2 pi [sqrt(r^2-2Mr+a^2+Q^2) - 2Ma/r + aQ^2/r^2]/[1 - 2M/r + Q^2/r^2]. "
 "Claim (7): T(r) >= 4 pi M (\"we found a lower bound for the orbital period of Kerr-Newman black holes as T(r) >= 4 pi M\"); numerical evidence only, open per lit_check. "
 "FORMAL TARGET: for all real M, a, Q with M > 0, a >= 0, a^2 + Q^2 <= M^2 (sub-extremal or extremal KN black hole), every radius r > M + sqrt(M^2 - a^2 - Q^2) (strictly outside the outer horizon), "
 "and every T > 0 satisfying eq. (4) written verbatim (with the divisions by r^2), we have T >= 4 pi M. "
 "Encoding choices for review: (i) Eq. (4) is used instead of the closed form (5); (5) is the '+' root 2 pi (r^2 sqrt(Delta) - a g)/(r^2 - g), g = 2Mr - Q^2, whose denominator vanishes at the ergosurface r^2 = g; wherever (5) is defined it is a root of (4), so the target implies (5) >= 4 pi M wherever (5) is defined and positive. "
 "(ii) Root choice: the target quantifies over EVERY positive root of (4). Outside the ergoregion (r^2 > g) eq. (4) has exactly one positive root (the prograde period, = (5)); on the ergosurface (r^2 = g, a > 0) eq. (4) is linear with one positive root; inside the ergoregion (r^2 < g, requires a > 0) both roots of (4) are positive (both co-rotating light rays, dragged by the ergoregion), the smaller being (5). "
 "The most literal reading (Peng / Liu et al.: 'the branch which gives the shorter period') is 'smallest positive root of (4) >= 4 pi M'; the target (every positive root) is formally stronger and implies it; since the larger root exceeds the smaller one, the two readings are in fact equivalent. "
 "(iii) a >= 0 is the prograde convention of the source (2505.23000: 'for a >= 0'). For a < 0, eq. (4) is the retrograde equation of a hole with spin |a| (no positive root inside the ergoregion, a larger root outside it); that case is not claimed by the source and is excluded. "
 "(iv) Q is any real (only Q^2 enters); M > 0 is the black-hole mass; G = c = 1 as in the source. "
 "(v) r is the Boyer-Lindquist radius; r > r_+ is strict (the horizon itself excluded; r_+ >= M > 0 so the divisions by r^2 are well defined). "
 "(vi) The conclusion is the non-strict >= of the source; the bound is not attained for r > r_+ (infimum approached as (a, Q, r) -> (M, 0, M)), so a strict variant would also be true but is not what was claimed. "
 "Out of scope: Hod's general conjecture for other spacetimes (false in general, see lit_check), the companion upper bound T_min <= 6 sqrt3 pi M (already proved), and monotonicity of T_min.")
lemma_lit = ["Intermediate lemma for " + "kerr-newman-hod-orbital-period-bound; see problems/kerr-newman-hod-orbital-period-bound/lean/PLAN.md."]
O = {"parent": {"original": P, "literature": LIT}}
desc = {
 "quad-diff": "Generic algebra for any real quadratic: if T is a root of A x^2 - B x + C, then the value at c factors as (c - T)(A(c + T) - B). Used with A, B, C the verbatim coefficients of Peng's eq. (4) and c = 4 pi M.",
 "lin-between": "Generic: the affine function x -> A(c + x) - B is <= 0 on [0, c] if it is <= 0 at both endpoints x = 0 and x = c.",
 "root-exclusion": "Generic: if T is a root of A x^2 - B x + C with 0 <= T < c and A c - B <= 0 and A(2c) - B <= 0, then the quadratic is <= 0 at c (combines kn-hod-quad-diff and kn-hod-lin-between).",
 "horizon": "Kerr-Newman horizon facts: for M > 0, a >= 0, a^2 + Q^2 <= M^2 and r > r_+ = M + sqrt(M^2 - a^2 - Q^2): r > M, Delta = r^2 - 2Mr + a^2 + Q^2 > 0 and a <= M.",
 "value-identity": "Algebraic identity: the left side of Peng's eq. (4) at T = 4 pi M equals 4 pi^2 Pcert / r^2, where Pcert = (M-a)^4 + 4M(M-a)^2(r-M) + (a^2+2M^2)(r-M)^2 + 4M(r-M)^3 + (r-M)^4 + (2M-a)^2(M^2-a^2-Q^2) is the certificate form of P = r^4 + (a^2-4M^2) r^2 + (2M-a)^2(2Mr-Q^2).",
 "pcert-pos": "Positivity of the certificate form Pcert for M > 0, a^2 + Q^2 <= M^2, r > M (each summand >= 0, (r-M)^4 > 0).",
 "value-pos": "The left side of Peng's eq. (4) at T = 4 pi M is > 0 for M > 0, a^2 + Q^2 <= M^2, r > M.",
 "w-identity": "Algebraic identity: A c - B at c = 4 pi M (A, B the eq. (4) coefficients, sign convention A x^2 - B x + C) equals -4 pi W / r^2, W = (M-a) Delta + a (r^2 - M a + a^2).",
 "w-nonneg": "W = (M-a) Delta + a (r^2 - M a + a^2) >= 0 for M > 0, 0 <= a <= M, r > M, Delta > 0.",
 "endpoint-w": "A c - B <= 0 at c = 4 pi M (endpoint T = 0 of the linear factor).",
 "v-identity": "Algebraic identity: A (c + c) - B at c = 4 pi M equals -4 pi V / r^2, V = 2M Delta + a (2Mr - 2Ma - Q^2) (vertex condition).",
 "v-nonneg": "V = 2M Delta + a (2Mr - 2Ma - Q^2) >= 0 for M > 0, a >= 0, a^2 + Q^2 <= M^2, r > M, Delta > 0 (2Mr - 2Ma - Q^2 >= (M-a)^2).",
 "endpoint-v": "A (c + c) - B <= 0 at c = 4 pi M (endpoint T = c of the linear factor; vertex of eq. (4) at or beyond 4 pi M in the ergoregion).",
}
for k, v in desc.items():
    O[k] = {"original": v + " Intermediate lemma (problem = kerr-newman-hod-orbital-period-bound); not a claim from the source.", "literature": lemma_lit}
json.dump(O, open("scratch/originals.json", "w"), indent=1)
