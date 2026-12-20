"""Proposed Lean translations of the two ledger questions. Neither is approved here."""

from mitty import kernel, research


SLUGS = {
    "kerr": "kerr-de-sitter-entropy-specific-heat-y4",
    "emd": "emd-black-hole-entropy-bound-z3",
}

# Use the actual powers and radicals of (88) and (93), including the two zeros
# outside the plotted domains. The exponent of the dilaton power is real.
Z3 = """
(fun Z : ℝ → ℝ → ℝ =>
  (∀ N b : ℝ, 3 < N → N < 4 → 0 < b → b < 2 / 3 → 0 ≤ Z N b) ∧ Z 4 0 = 0)
(fun N b =>
  -(N - 2) * b ^ (N / 4) + b ^ (N / 4 + 1)
  + 2 * b * (b + 1) ^ (N / 4) + (4 - N) * (b + 1) ^ (N / 4))
"""

Y4 = """
(fun Y : ℝ → ℝ → ℝ =>
  (∀ x y : ℝ, 0 ≤ x → x ≤ 1 → 0 < y → y < 1 → 0 ≤ Y x y) ∧ Y 1 0 = 0)
(fun x y =>
  2 * (y^2 + 3) * (3 * x^2 * (1 - y^2) + y^2 + 3)^2
    * Real.sqrt (-2 * x^2 * y^4 + 2 * (x^2 + 1) * y^2 + 6)
  + Real.sqrt (3 * x^2 * (1 - y^2) + y^2 + 3)
    * (3 * x^6 * y^2 * (y^2 - 3) * (y^2 - 1)^3
       - 3 * x^4 * (y^2 - 1)^2 * (2 * y^6 - 7 * y^4 - 30 * y^2 + 27)
       + x^2 * (y^2 + 3)^2 * (3 * y^6 - 26 * y^4 + 41 * y^2 - 18)
       + (y^2 + 1) * (y^2 + 3)^3))
"""


def propose(key, original):
    slug = SLUGS[key]
    equation, expression, module = {
        "kerr": ("Appendix C, Eq. (93)", Y4, "Mathlib.Data.Real.Sqrt"),
        "emd": ("Appendix B, Eq. (88)", Z3, "Mathlib.Analysis.MeanInequalities"),
    }[key]
    return {
        "id": slug, "problem": slug, "revision": 1, "original": original,
        "literature": [f"Lu and Lü, https://arxiv.org/pdf/2507.17812v1, {equation}."],
        "imports": [module], "assumptions": [], "statement": " ".join(expression.split()),
    }


def check_elaboration(directory, target):
    fp = research.proposed(target)
    module = research.build_target(directory, fp, target)
    kernel.audit(directory, module, module + ".goal", research.paths_for(target["imports"]),
                 theorem=False)
    return fp
