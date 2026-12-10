# Verification: kerr-newman-polar-view-size-inequalities

Consolidated record (ORCHESTRATOR section 6), by transcription of the existing reports. No new mathematics was done for this file.
Frozen parent: `lean/parent.target.json`, revision 1, fingerprint `bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883`.
Claimed proof: `attempts/solverC.md`. Source: Feng and Lü, arXiv:1911.12368 (EPJC 80 (2020) 551), Kerr–Newman, theta_0 = 0 (eqs. (2.33), (4.3), (4.5), (4.7)).

## 6.1 Statement fidelity: MATCHES

- **V1** (`verification_V1.md`): MATCHES. (2.33) directions and constants match the Lean inequalities. M = m (KN ADM mass). (4.3), (4.5), (4.7) appear verbatim. "Largest root" is encoded as p(r) = 0 together with the maximality clause, which is the literal meaning. The domain {0 < m, a^2+q^2 <= m^2} with a, q of either sign is the same claim as the source's (lambda, sigma) in [0,1]^2, because every quantity depends only on a^2 and q^2. V1 notes that the proof never uses the ring equation, so it covers every r > r_+.
- **V2** (`verification_V2.md`): MATCHES. Checked (4.5), (4.6), (4.7), the "[0,1]" domain sentence and the "formidable" remark against the arXiv v1 PDF. Non-vacuity of the largest-root hypothesis is settled by solverC Step 1a (a root exists in [2m, 3m]).
- **V3** (`verification_V3.md`): MATCHES. Source fidelity re-read from arXiv:1911.12368v1. Each `Target_` module's statement matches its `*.target.json` verbatim (substring match). The parent's type is definitionally and textually the frozen proposition. Nothing is squared away and no extra hypotheses are added.
- **Target review** (`lean/parent.review.json`): decision `approved`, reviewer "Claude Code target-fidelity reviewer (verifier subagent), 2026-12-10", fingerprint `bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883` (matches the frozen record). The review records: domain and sign conventions, M = m, the largest-root encoding, `assumptions` empty, import `Mathlib.Analysis.SpecialFunctions.Pow.Real`, and the exclusions (equality case, monotonicity remark, theta_0 = pi/2).
- **Re-checked in this run:** `.venv/bin/python -m mitty research show kerr-newman-polar-view-size-inequalities` returns the same fingerprint, decision `approved`, and status `verified`.

## 6.2 Novelty: NEW (confidence medium)

From `novelty_check.md` (lit-checker, 2026-12-10):

- Verdict: **NEW, confidence med.** No prior analytic proof of X, Y, Z >= 1 for Kerr–Newman at theta_0 = 0 was found. That includes the q = 0 (Kerr) special case, which the source also treated only numerically. The source calls the general proof "formidable" and verifies Sec. 4.1 by contour plots.
- Not a corollary of any known theorem found. The size-chain proofs in the literature (Yang–Lü arXiv:2001.00027, Hod, Lü–Lyu arXiv:1911.02019, Cvetič–Gibbons–Pope) are for static, spherically symmetric spacetimes.
- **Caveat (from the report):** the method is elementary (parametrise by r = r_ph, eliminate a^2 via the cubic, square once, bound linearly in q^2). The only prior appearance of an upper bound r_ph <= 3m for KN polar orbits is Chen, Huang and Jiang, arXiv:2210.08509 (PRD 107 (2023) 044066), who state 1 <= x_out <= 3 from plots, with no proof and no size inequalities. The sharper [2m, 3m] is a two-line IVT argument.
- Medium confidence reason: INSPIRE was blocked in this session (proxy 403). Semantic Scholar for arXiv:2210.08509 returned HTTP 429. The 2026-12-05 INSPIRE trace (60 citers) and the 2026-12-10 Semantic Scholar list (57 citers) agree that no resolution is known.
- Open after this (per the report): monotonicity in lambda, the theta_0 = pi/2 equatorial case, the general-theta_0 Kerr case, Kerr–Sen and Kerr–Cvetič–Youm.

## 6.3 Adversarial review of `attempts/solverC.md`

- **V1: CORRECT, 97%.** Re-derived every identity in sympy (E11, E12, (2.1), (2.3), (2.4), (2.5), (2.6), the X bracket, the Y difference, N, the expansion of D, and E8). Checked each sign step by hand. About 20,000 adversarial points at 40 digits, with no violation. Minor objections:
  1. solverC.md's summary says "not machine-checked in Lean". This is stale. The kernel proof is a separate lemma decomposition (see 6.4).
  2. Step 6 (equality cases) lies outside the frozen target and the source. It is correct, but it must not be reported as part of the verified result.
  3. The sympy check of (E5) needs s^2 = m^2 - A - Q. The identity is trivial by hand.
  4. The "closed bounded nonempty set" remark about non-vacuity is correct but overkill, since the root set is finite.
- **V2: CORRECT, 95%.** Independent derivation (p(2m) = -m(4m^2 - 3A - 4Q) <= 0, p(3m) = 2m(2A + 3Q) >= 0, IVT, maximality). Exact sympy audit of E1, the R_ph^2 and R_sh^2 formulas, the X and Y identities, N, the expansion E7 and the bound E8. Edge cases a = 0, q = 0, s = 0 and Schwarzschild checked. 12,000 mpmath points at 50 digits, with no failure. Minor objections:
  1. Step 5 ("Equality in Z"): the wording "since the bound above is <= D" is compressed. The logic (0 <= bound <= D = 0) is right. Affects only the informational equality claim.
  2. solverC's scripts were not rerun. V2 verified the identities and inequalities independently.
- **V3: CORRECT, 97%.** Formal and source replay (see 6.4). Numeric spot checks at Schwarzschild, extremal Kerr and extremal RN. Minor objections:
  1. The existence companion and its three helpers were absent from `lean/verified/` at V3's replay (42 files then). They have since been exported (see 6.4), so this objection is superseded. V3 did not replay the current export.
  2. Scope: the equality case, the monotonicity remark and theta_0 = pi/2 are not covered. The target says so openly.
  3. Some planned targets (x-id, y-id, horizon-id, horizon-pos) are not in `lean/verified/`. They are not in the parent's import closure, so this has no effect.

**Verdict on the prose:** all three verifiers judge the statement faithful and the prose proof correct (CORRECT at 95–97%). This is an adversarial consensus on the prose, not a machine check of solverC.md itself.

## 6.4 Formal verification

- **Parent** (`bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883`): kernel-verified via `mitty research verify` (solverD, `attempts/solverD/parent.verify.json`, stderr empty). Toolchain Lean 4.24.0 (leanprover/lean4 v4.24.0, Mathlib pinned in the environment). Axioms: `Classical.choice`, `Quot.sound`, `propext`. `research show` reports status `verified`. The parent's own proof is the combination of kn-size-x, kn-size-y, kn-size-z, kn-size-ph-ge-2m and kn-size-ph-le-3m, following the 6-step skeleton in `lean/scratch/skeleton_steps.json`.
- **Context receipt (this run):** `.venv/bin/python -m mitty research context kerr-newman-polar-view-size-inequalities bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883 --query "sqrt div" --limit 8` returned fingerprint bd4ee9cf…, offer `6906ea619d3a55a3875b3625aee2abbaf64c516ea937de131f45e06d55417650`, and the frozen goal. The solverC receipt was offer `c57ffec1…` (a different query). Both are offers for the same frozen fingerprint.
- **Environment note:** the first `research context` and `research doctor` calls failed with `[Errno 2] No such file or directory: 'lean'`. The Lean 4.24.0 binary is installed at `~/.elan/bin/lean` but is not on the default PATH. With `~/.elan/bin` prepended to PATH, both commands succeed. No package was installed.
- **Intermediate lemmas: 24 verified** (`lean/PLAN.md` fingerprints; solverA.md and solverB.md statuses):
  - solverA (15): kn-size-cubic-diff (7585d533…), kn-size-quad-root (e671e78f…), kn-size-cubic-2m-id (fa26a0cd…), kn-size-cubic-at-2m (3ebbddcd…), kn-size-ph-ge-2m (ffc95d22…), kn-size-le3m-id (2edde96e…), kn-size-ph-le-3m (f43d8b29…), kn-size-y-id (22301d72…), kn-size-y-poly (811c990d…), kn-size-y-final (fb3fcb97…), kn-size-y (55636b0d…), kn-size-x-id (c0b7fa47…), kn-size-x-poly (174693f9…), kn-size-x-final (85d961fe…), kn-size-x (b423d838…).
  - solverB (9): kn-size-w-id (644a820f…), kn-size-w-pos (759c0e9d…), kn-size-z-id (3e6d62a3…), kn-size-z-poly (02ab009d…), kn-size-horizon-id (a5a1859d…), kn-size-z-horizon (df77c243…), kn-size-horizon-pos (2d60d8ba…), kn-size-z-ratio (553dc75f…), kn-size-z (fbced863…).
  - Of these 24, 20 are in the parent's export closure (`lean/verified/`). The other four (x-id, y-id, horizon-id, horizon-pos) are verified but not imported by the parent, so they are not exported.
- **Export:** `lean/verified/` holds 50 files, i.e. 25 `Mitty_` and 25 `Target_` modules. These are: the parent; the 20 closure intermediates; and the four companion-related modules below. The export was written by `research export` (solverD: "21 modules in the closure", before the companion modules were added).
- **Existence companion (separate, not part of the parent):** `kerr-newman-polar-photon-root-exists` (fingerprint 13d116c8…), verified separately in `attempts/solverE.md`. Its three helpers, `kn-size-cubic-at-3m` (474ddf09…), `kn-size-cubic-mono` (512d9769…) and `kn-size-root-ivt` (5a0f482d…), are also verified there (axioms `Classical.choice`, `Quot.sound`, `propext`). The companion does not promote the parent, and the parent does not depend on it. It only shows that the maximality hypothesis is satisfiable at every point of the domain.
- **Not verified formally (explicit):**
  - **The equality case** (a = q = 0 iff X = Y = Z = 1). This is prose only, solverC.md Step 6. No Lean target exists for it.
  - **The monotonicity remark** (the bigger the angular momentum, the smaller the black hole size). Not in the target. Source gives numerics only.
  - **theta_0 = pi/2** (equatorial view, Sec. 4.2). Not in the target and not attempted.
  - **solverC.md's prose itself.** The kernel proof is a lemma decomposition written by solvers A, B and D, and is not a transcription of solverC.md.
