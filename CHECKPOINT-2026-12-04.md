# Checkpoint 2026-12-04: first physics result (tag `first-physics-result`)

Written at the end of the Claude Code `/hunt` session on branch `codex`, which ran the arXiv physics discovery round. Read it together with `ORCHESTRATOR.md`, `STATUS.md` and `RESUME.md`. The 2026-11-30 handoff notes in `RESUME.md` still apply to the older queue.

## 1. Completed result: `myers-perry-single-spin-thermo-volumetric-inequality` (SOLVED_FORMAL)

**Claim refuted.** Mann–Pourhassan–Dehghani, arXiv:2609.14108v1 (Sep 2026), state that singly-rotating asymptotically flat Myers–Perry black holes satisfy the thermo-volumetric inequality (left step of their eq. (48)) "in any spacetime dimension". Their Result 2 makes the same claim for D ≥ 5. Both are false for every D ≥ 6.

- **Theorem A (kernel-verified).** D = 6, r_+ = 1, a = 10 satisfies the paper's filter (horizon, M > 0, T > 0), and the inequality fails there. The failure reduces to 101^5 < 2626^3.
- **Theorem B (prose, 3/3 verifiers).** For D ≥ 6 the inequality holds iff a²/r_+² ≤ x_D, with x_6 = 26+6√21, x_7 = 15, x_9 = 7. For D = 4, 5 it always holds. R_PII ≥ R_RII (Result 2) fails as well.
- **Framing.** All violations are in the ultraspinning regime (checked numerically, not proved). The result refutes the claim as written. It does not touch the paper's instability speculation. It nearly follows from Altamirano–Kubizňák–Mann–Sherkatghanad arXiv:1401.2586 (V unbounded at fixed M), so it is a correction of a published claim, not a substantial new theorem.

**Verification evidence** (`problems/myers-perry-single-spin-thermo-volumetric-inequality/`):

| step | evidence | file |
|---|---|---|
| lit check | OPEN-CLAIM-UNREFUTED (med-high) | `lit_check.md` |
| computation | exact certificate, V re-derived, independent 80-digit check | `compute/report.md`, `compute/*.py` |
| target review | separate reviewer approved all 7 targets | `lean/*.review.json` |
| 6.1 fidelity | MATCHES (V1 against source TeX) | `verification.md` |
| 6.2 novelty | NEW (med-high); credit arXiv:1401.2586 | `novelty_check.md`, `verification.md` |
| 6.3 | V1 97%, V2 95%, V3 97%: all CORRECT | `verification.md`, `verification_compute/` |
| 6.4 kernel | parent + 6 lemmas verified, axioms propext / Classical.choice / Quot.sound (certificate axiom-free); exported modules replayed fresh | `attempts/solverA/*.verify.json`, `lean/verified/` |
| manuscript | `writeup.tex` (**not compiled**: no TeX engine on the machine) | `writeup.tex` |

Solver attempts: `attempts/solverA/` (restricted-language kernel proofs, written without reading the formalizer's chain) and `attempts/solverB.md` (prose proof). The formalizer's planning chain and its scratch proof are in `lean/PLAN.md`, `lean/chain.steps.json` and `lean/scratch/`.

**Not formally verified:** Theorem B; the physical reading (the horizon follows from the parametrisation; the T formula is derived, not printed in the paper); the ultraspinning location of the violations.

## 2. Verified lemma library (central research store)

Store `.mitty/research.sqlite3` is gitignored. Its contents are 7 frozen targets, 9 context offers and 7 verified declarations, all from this session.

| id | fingerprint |
|---|---|
| myers-perry-single-spin-thermo-volumetric-inequality (parent) | b74b1a51672322121eea068992ff0a74e64fd2203c754dc470b8a177f989b5b9 |
| myers-perry-mp6-integer-certificate | 16291f04b7fc9e5cde46a254d8d04e40d4c3ee99ead83fae9ec3cf2ea8af8a9b |
| myers-perry-mp6-root-comparison | 5cad62908a78655f5c024f44e0cad713411cb5b1adb3357d8f1c93e309c406a7 |
| myers-perry-mp6-sum-of-squares | 1861b63fd868d4f9296f618122a9728ac40edcabdbc200e029c42b517a8f2dea |
| myers-perry-mp6-volume-factor | ac3ca3264d08cba0df189d3cc575fcae49b3af9bf5cf785733ce4cbc68e51053 |
| myers-perry-mp6-mass-base | c076d16642db9d6292652b48846c8e02dd93ec8627c7685b03d7d3c59158a2ec |
| myers-perry-mp6-volume-base | 3c33135da45b6331455aca13994f8b617478697c7650317b73f4223d4d2ed93c |

**Backup.** `backups/research-store-2026-12-04.sql.gz` (gzip'd SQL dump, 2.1 MB, sha256 `700e888199e7fa3cbc55ec6d0044d78f7dff78155915b511729faaac8a0c2bc0`) was taken from a consistent snapshot after `pragma integrity_check` returned ok. A test restore gave every table identical to the live store. Local binary copies stay beside the store in `.mitty/` and are not committed.

## 3. Queued problems (OPEN, lit-checked, not yet frozen)

- **`kerr-newman-hod-orbital-period-bound`** (N=2, T=0.5). Hod's lower bound T_min ≥ 4πM for light-speed circular orbits around Kerr–Newman has only numerical support (Peng 2503.21218 / EPJC 85 1113; 2505.23000v2). It is equivalent to the prograde critical impact parameter satisfying b ≥ 2M (Gallo–Villanueva 1509.07379). Fidelity for the target: take a ≥ 0 and use the smallest positive root of the quadratic eq. (4), not the closed form eq. (5). The companion upper bound 6√3πM is already proved (2505.23000v2).
- **`kerr-newman-lyapunov-entropy-bound`** (N=2, T=0.5). GKR arXiv:2403.10605 eq. (5.6) gives λ² ≤ π/(4S) for the outer (retrograde) photon ring, with coordinate-time λ and S = π(r_+²+a²). Only the case with both charge and spin is open. The Kerr edge is trivial and the RN edge is covered by Gallo–Mädler 2412.10328. The sharper 4π/(27S) holds numerically. Grid script: `compute/litcheck_grid_check.py`.

The other 23 candidates from this round are CANDIDATE in the ledger (`discovery/arxiv_physics_*.json`). The older queue and the UNVERIFIED items are listed in `RESUME.md`.

## 4. Known limitations of the tooling

- **Restricted proof language.** The proof language is `mitty/kernel.py:proof_body`: `intro`, `exact`/`apply` of named-term applications, `rfl`, `assumption`, `decide`, `constructor`, ASCII only. `decide` fails on the top-level frozen goal (a `def`). Genuine inequalities (both queued problems) need long `apply` chains through separately frozen lemma targets.
- **PhysLean.** PhysLean is built but these targets only imported Mathlib.
- **Environment.**
  - `tools/manifest.json` reports `venv: false` / `lean: false` even though `.venv/bin/python` and elan work.
  - The venv has no pip, pytest, numpy or mpmath, and the system Python has no `ensurepip`, so **the test suite was not run** this session. The ledger lint reports 0 errors.
- **Codex runner.** The working-tree change (commit "Drop --no-daemon and agents.enabled …") removes `--no-daemon` and `-c agents.enabled=true` from the Codex runner. codex-cli 0.174.0 still accepts `--no-daemon`. Without it, runs may attach to a shared background server.

## 5. How to resume

```sh
cd <your mitty checkout>
git fetch origin && git checkout codex && git pull --ff-only    # or: git checkout first-physics-result
# Lean environment (once per machine)
elan toolchain install "$(cat lean-toolchain)"
(cd mitty/environment && lake exe cache get && lake build PhysLean.ClassicalMechanics.HarmonicOscillator.Basic)
.venv/bin/python -m mitty research doctor
# Research store (only on a fresh checkout or machine without .mitty/)
.venv/bin/python scripts/restore_research_store.py backups/research-store-2026-12-04.sql.gz
.venv/bin/python -m mitty research show myers-perry-single-spin-thermo-volumetric-inequality
.venv/bin/python scripts/ledger.py status          # SOLVED_FORMAL stays only if the store check passes
```

Continue the research loop in Claude Code from the repo root:

```sh
claude --resume b57f0309-e00d-425d-a67f-d30f001555b3   # this exact session (same machine only; transcripts are local)
claude --continue                                      # most recent session in this directory
claude                                                 # fresh session, then: /hunt resume  (or /attack kerr-newman-hod-orbital-period-bound)
```

With Codex: `python3 -m mitty codex hunt`.

A fresh session needs nothing beyond this file, `RESUME.md`, `STATUS.md` and the ledger. Subagent transcripts from this session are not in the repo. Every result they produced is transcribed into the problem directories.
