import json, sys
D = sys.argv[1]  # lean dir
PID = "kerr-newman-hod-orbital-period-bound"
IMPORTS = ["Mathlib.Analysis.SpecialFunctions.Pow.Real", "Mathlib.Analysis.SpecialFunctions.Sqrt"]
g = "(2 * M * r - Q ^ 2)"
F4 = lambda T: f"-(1 - {g} / r ^ 2) * {T} ^ 2 - 4 * Real.pi * a * {g} / r ^ 2 * {T} + 4 * Real.pi ^ 2 * (r ^ 2 + a ^ 2 + a ^ 2 * {g} / r ^ 2)"
c = "(4 * Real.pi * M)"
PC = "(M - a) ^ 4 + 4 * M * (M - a) ^ 2 * (r - M) + (a ^ 2 + 2 * M ^ 2) * (r - M) ^ 2 + 4 * M * (r - M) ^ 3 + (r - M) ^ 4 + (2 * M - a) ^ 2 * (M ^ 2 - a ^ 2 - Q ^ 2)"
WC = "(M - a) * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (r ^ 2 - M * a + a ^ 2)"
VC = "2 * M * (r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2) + a * (2 * M * r - 2 * M * a - Q ^ 2)"
EW = f"-(1 - {g} / r ^ 2) * (4 * Real.pi * M) - 4 * Real.pi * a * {g} / r ^ 2"
EV = f"-(1 - {g} / r ^ 2) * (4 * Real.pi * M + 4 * Real.pi * M) - 4 * Real.pi * a * {g} / r ^ 2"

parent_stmt = ("∀ M a Q : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → ∀ r : ℝ, M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r → "
               f"∀ T : ℝ, 0 < T → {F4('T')} = 0 → T ≥ 4 * Real.pi * M")

T = {}
T["parent"] = (PID, parent_stmt)
T["quad-diff"] = ("kn-hod-quad-diff", "∀ A B C c T : ℝ, A * T ^ 2 - B * T + C = 0 → A * c ^ 2 - B * c + C = (c - T) * (A * (c + T) - B)")
T["lin-between"] = ("kn-hod-lin-between", "∀ A B c T : ℝ, 0 ≤ T → T ≤ c → A * c - B ≤ 0 → A * (c + c) - B ≤ 0 → A * (c + T) - B ≤ 0")
T["root-exclusion"] = ("kn-hod-root-exclusion", "∀ A B C c T : ℝ, A * T ^ 2 - B * T + C = 0 → 0 ≤ T → T < c → A * c - B ≤ 0 → A * (c + c) - B ≤ 0 → A * c ^ 2 - B * c + C ≤ 0")
T["horizon"] = ("kn-hod-horizon", "∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M + Real.sqrt (M ^ 2 - a ^ 2 - Q ^ 2) < r → M < r ∧ 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 ∧ a ≤ M")
T["value-identity"] = ("kn-hod-value-identity", f"∀ M a Q r : ℝ, r ≠ 0 → {F4(c)} = 4 * Real.pi ^ 2 * ({PC}) / r ^ 2")
T["pcert-pos"] = ("kn-hod-pcert-pos", f"∀ M a Q r : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < {PC}")
T["value-pos"] = ("kn-hod-value-pos", f"∀ M a Q r : ℝ, 0 < M → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < {F4(c)}")
T["w-identity"] = ("kn-hod-w-identity", f"∀ M a Q r : ℝ, r ≠ 0 → {EW} = -(4 * Real.pi * ({WC}) / r ^ 2)")
T["w-nonneg"] = ("kn-hod-w-nonneg", f"∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ≤ M → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → 0 ≤ {WC}")
T["endpoint-w"] = ("kn-hod-endpoint-w", f"∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ≤ M → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → {EW} ≤ 0")
T["v-identity"] = ("kn-hod-v-identity", f"∀ M a Q r : ℝ, r ≠ 0 → {EV} = -(4 * Real.pi * ({VC}) / r ^ 2)")
T["v-nonneg"] = ("kn-hod-v-nonneg", f"∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → 0 ≤ {VC}")
T["endpoint-v"] = ("kn-hod-endpoint-v", f"∀ M a Q r : ℝ, 0 < M → 0 ≤ a → a ^ 2 + Q ^ 2 ≤ M ^ 2 → M < r → 0 < r ^ 2 - 2 * M * r + a ^ 2 + Q ^ 2 → {EV} ≤ 0")

ORIG = open("scratch/originals.json").read()
orig = json.loads(ORIG)
for key, (tid, stmt) in T.items():
    rec = {"id": tid, "problem": PID, "revision": 1, "original": orig[key]["original"],
           "literature": orig[key]["literature"], "statement": stmt, "imports": IMPORTS, "assumptions": []}
    json.dump(rec, open(f"{D}/{key}.target.json", "w"), ensure_ascii=False, indent=2)
    open(f"{D}/{key}.target.json", "a").write("\n")
json.dump({k: v[1] for k, v in T.items()}, open("scratch/stmts.json", "w"), ensure_ascii=False)
