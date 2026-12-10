# Verification V3: kerr-newman-polar-view-size-inequalities (adversarial, formal angle)

Parent target fingerprint: bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883. I recomputed it with
`.venv/bin/python -m mitty research fingerprint lean/parent.target.json` and it matches.

## 1. Independent replay

- I copied all 42 files in `lean/verified/` (21 `Target_*`, 21 `Mitty_*`) to a scratch directory and recorded their sha256 hashes. The copies were byte-identical to the repo files.
- I worked out the dependency order from the `import` lines myself.
- I compiled every module with the toolchain of `mitty/environment` (leanprover/lean4 v4.24.0 with its Mathlib). The command was `lean --root=<scratch> -o <scratch>/out/M.olean`, with LEAN_PATH set to the environment's LEAN_PATH plus the scratch output directory, in a fresh process. I did not modify any tracked file in `mitty/environment`.
- **Result:** all 42 modules compiled with exit code 0 and produced no output at all: no errors, no warnings, and therefore no `sorry` warnings.
- **Text grep:** the files contain no `sorry`, `admit`, `native_decide` or `decide`. There are no `axiom`, `opaque`, `macro`, `syntax`, `notation` or `attribute` declarations. The only non-local import is `Mathlib.Analysis.SpecialFunctions.Pow.Real`. Each `Mitty_*` file declares exactly one `theorem ….result : Target_….goal`.
- I deleted the scratch directory afterwards.

## 2. Axioms

`#print axioms` was run, in a separate file that imports all 21 Mitty modules, on every `Mitty_*.result`, including the parent `Mitty_bd4ee9cf….result`. Each one gives exactly `[propext, Classical.choice, Quot.sound]`.

## 3. Statement fidelity (Lean side)

- **Target text.** `Target_bd4ee9cf….goal` contains, character for character, `goal : Prop := (<statement>)`, where `<statement>` is the `statement` field of `parent.target.json`. I checked this programmatically by substring match.
- **Elaborated type.** `example : Target_bd4ee9cf….goal = (<statement re-elaborated from the JSON string>) := rfl` succeeds, and so does `(Mitty_bd4ee9cf….result : (<statement>))`. So the theorem's type is exactly the frozen proposition. `#print` shows the same binders (∀ m a q r : ℝ), Real.sqrt, `/` and `^`.
- **Every other Target module** also matches its `*.target.json` statement verbatim.
- **Proof structure of the parent.** It is a pure term combination:
  - ph-ge-2m (largest root ⇒ 2m ≤ r) and ph-le-3m give the root location.
  - That location is fed into x, y and z, the literal X ≥ 1, Y ≥ 1 and Z ≥ 1 statements under hypotheses 0<m, a²+q²≤m², 2m≤r≤3m, p(r)=0.

## 4. Source fidelity

I fetched arXiv:1911.12368v1 independently and read the text with pdftotext.

- **(2.33):** X = 3√3 M/R_sh, Y = R_sh/(√3 R_ph), Z = 2R_ph/(3R_+), with the claim that each is ≥ 1.
- **(4.3):** r_+ = m + √(m²−a²−q²).
- **(4.5):** r³ − 3m r² + (a²+2q²) r + a² m = 0, with R_ph = √(r_ph²+a²) taken at the largest root.
- **(4.7):** R_sh = √((6m r² − 4q² r − 2a² m)/(r − m)).
- **(4.8):** λ, σ ∈ [0,1]. The claim is "Our numerical contour plots indicate that X ≥ 1, Y ≥ 1 and Z ≥ 1 for all λ, σ ∈ [0,1]".

The Lean statement copies all of these literally, with M = m. The domain {0<m, a²+q²≤m²} is the image of [0,1]² extended by sign symmetry; everything depends only on a² and q², so this is the same claim. "Largest root" is encoded as p(r)=0 together with ∀s, p(s)=0 → s≤r, which is the literal meaning. Nothing is squared away and no extra hypotheses are added.

Independent numeric spot checks, done by hand:
- Schwarzschild (r=3m): X=Y=Z=1.
- Extremal Kerr (r=(1+√2)m): R_sh = 2(1+√2)m, which is the known polar shadow, and X = 1.0762, matching the paper.
- Extremal RN (r=2m): R_sh = 4m, which is the known value.

## 5. Intermediate lemmas

None of the lemma hypotheses is vacuous or trivialising.
- **Location and literal lemmas.** x, y, z, x-poly, y-poly, z-poly and w-pos assume 2m≤r≤3m and p(r)=0. These hypotheses are satisfiable (Schwarzschild r=3m), and they are exactly what the parent discharges with ph-ge-2m and ph-le-3m.
- **Generic sqrt/div lemmas** (x-final, y-final, z-ratio, z-horizon). These have positivity hypotheses only, and those are mathematically correct conditions, not contradictions.
- **ph-le-3m** drops the domain hypothesis. That makes it stronger, which is harmless.
- **Identities** (cubic-diff, cubic-2m-id, le3m-id, w-id, z-id). These are unconditional polynomial identities.
- **quad-root** is a generic quadratic fact.

In every case the lemmas' types match how they are applied: the parent's term-mode applications typecheck against the frozen Target goals. The theorem is proved, so a false lemma is impossible. The only risk would be a trivialising hypothesis, and there is none.

## 6. Non-vacuity

At m=1, a=q=0, r=3: p(3) = 27 − 27 = 0. Maximality is `∀ s, s³ − 3s² = 0 → s ≤ 3`, which I proved in Lean in the check file by `nlinarith`; it compiles with the standard axioms. So the hypotheses are jointly satisfiable and the conclusion is not reached through Lean's junk values: on the domain, r−m ≥ m > 0, the R_sh radicand is > 0, and every denominator is positive.

## Objections (none fatal)

1. **MINOR.** The existence companion (kerr-newman-polar-photon-root-exists) and its helpers (cubic-at-3m, cubic-mono, root-ivt) are not among the exported verified modules. Existence at every domain point is therefore not kernel-checked. The frozen target explicitly excludes it, and the hypotheses are non-vacuous at least at the Schwarzschild point (checked above). Existence everywhere is elementary: a real cubic has a real root and finitely many roots. This does not affect the parent claim.
2. **MINOR, scope.** The equality case, the monotonicity remark and θ0 = π/2 are not covered. The target states this openly, and none of them is part of the frozen claim.
3. **Note.** Some planned targets (x-id, y-id, horizon-id, horizon-pos) are not in `verified/`. They are not imported by the parent's dependency closure, so this has no effect.

## VERDICT: CORRECT (confidence 97%)

The kernel replay is clean, the axioms are standard, the theorem type is definitionally and textually the frozen statement, and the statement faithfully encodes Feng–Lü Sec. 4.1 together with (2.33). The remaining 3% covers residual risk in my reading of the physics conventions (M = m for KN, R_+ = √(r_+²+a²)), not in the formal check.
