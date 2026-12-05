"""Generate restricted-language steps for kn-lyap-core-identity via Lean.Grind.CommRing reflection.
Each summand of the RHS is reified separately (Expr.denote_toPoly), combined with Poly.denote_combine,
and the final Poly equality is closed by rfl (kernel evaluation of Expr.toPoly)."""
import json, sys
from reflect import parse, expr, ctx
V = ['m', 'r', 't']
C = ctx(V)
L = "t * (r ^ 2 + m * r + 2 * t) ^ 2 - 16 * m ^ 2 * ((r - m) ^ 2 * (4 * t - m * r))"
Rs = ["t * (r - m) ^ 4", "6 * m * t * (r - m) * ((r - m) - m) ^ 2", "6 * m ^ 3 * t * (r - m)",
      "(r - m) ^ 2 * (2 * t - 4 * m ^ 2) ^ 2", "m ^ 2 * t * (r - m) ^ 2", "m * (r - m) * (4 * m * (r - m) - 3 * t) ^ 2",
      "3 * m * (r - m) * t ^ 2", "4 * m ^ 4 * t", "8 * m ^ 2 * t ^ 2", "4 * t ^ 3"]
def e(s): return expr(parse(s), V)
def reify(k, out):
    if k == 1:
        out.append(f"exact Eq.symm (Lean.Grind.CommRing.Expr.denote_toPoly {C} {e(Rs[0])})"); return
    out += ["apply Eq.trans", "apply congr", "apply congrArg"]
    reify(k - 1, out)
    out.append(f"exact Eq.symm (Lean.Grind.CommRing.Expr.denote_toPoly {C} {e(Rs[k-1])})")
    out += ["apply Eq.symm", "apply Lean.Grind.CommRing.Poly.denote_combine"]
def steps():
    out = ["intro m r t",
           f"apply Eq.trans (Eq.symm (Lean.Grind.CommRing.Expr.denote_toPoly {C} {e(L)}))",
           "apply Eq.symm", "apply Eq.trans"]
    reify(len(Rs), out)
    out += ["apply congrArg", "rfl"]
    return out
if __name__ == "__main__":
    s = steps(); print(len(s), max(map(len, s)), file=sys.stderr)
    json.dump(s, sys.stdout, indent=1)
