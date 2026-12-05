# Checkpoint 2026-12-05: two Kerr–Newman bounds kernel-verified

Written at the end of the Claude Code `/hunt resume` session of 2026-12-05. Per a user instruction, no discovery ran: only existing registry problems were worked. Read this file together with `ORCHESTRATOR.md`, `STATUS.md` and `CHECKPOINT-2026-12-04.md`.

## 1. Results

| problem | status | what is kernel-verified | prose only (3/3 verifiers) |
|---|---|---|---|
| `kerr-newman-hod-orbital-period-bound` | SOLVED_FORMAL | Peng's eq. (4): every positive root has T ≥ 4πM (parent `75faafb1…` + 13 lemmas); T ≥ 2π(r+M) for all real a, strict unless extremal Kerr (where it is attained); T_min strictly decreasing in \|Q\| and in a, at fixed M (5 extension tops + 28 lemmas) | the infimum 4πM approached only at (M,0,M); the T_min/M rescaling |
| `kerr-newman-lyapunov-entropy-bound` | SOLVED_FORMAL | GKR eq. (5.6) λ² ≤ π/(4S) (parent `f220bd69…` + 7 lemmas); sharp λ² ≤ 4π/(27S) on the outer ring (`98ba2b64…` + 10 lemmas) | the sharp bound at every r₀ > r₊, with equality only for Schwarzschild |
| `kamatchi-arumugam-distance-antimagic` | PARTIAL | — | finite check: twin-free graphs of order ≤ 10 and trees ≤ 26 (independent recomputation) |
| `horak-rosa-extended-petersen-class-1` | PARTIAL | — | finite check: Class 1 for k = 2..11 (two independent certificate checks) |

All kernel proofs report only the axioms `propext`, `Classical.choice` and `Quot.sound`. Polynomial identities were proved in the restricted proof language by reflection through `Lean.Grind.CommRing` (`Expr.denote_toPoly` / `eq_of_toPoly_eq` closed by `rfl`). See the generators in `problems/kerr-newman-*/attempts/solverA*/` and `attempts/solverC/`; they are reusable for any polynomial or 1/r² identity.

Both SOLVED_FORMAL entries need review by a human expert before any announcement.

## 2. Research store

`backups/research-store-2026-12-05.sql.xz` is an xz-compressed SQL dump, 410 KB, sha256 `1ef3049af13de893e079a5909f8cf189a4ba9b9651ec765e5285db19982e2dc7`. It holds 74 frozen targets, 96 context offers and 73 verified declarations. It was taken from a consistent snapshot after `pragma integrity_check`, and a test restore matched every table. CI now restores this file. `scripts/restore_research_store.py` accepts `.gz` and `.xz`.

```sh
.venv/bin/python scripts/restore_research_store.py backups/research-store-2026-12-05.sql.xz
```

## 3. Paused or blocked

- **Paused by the user** (lit-checked OPEN; first rounds stopped mid-run): `refined-bmv-lower-bound`, `cclp-ads5-reverse-isoperimetric-abq-negative`, `kerr-newman-polar-view-size-inequalities`.
- **Blocked by tools on the laptop** (no GAP, no SAT solvers, no numpy in `.venv`; run `python3 -m mitty setup` and `./setup.sh --gap`): the Kourovka 20.37 and 21.27 verifications, `gyarfas-3-colour-6-chromatic-monochromatic-p3`, and the GAP-dependent Kourovka problems. These Kogaion-era records are in `archive/kogaion/ledger.jsonl`.
- **Question for the human:** read Horák–Rosa 2005 (see `STATUS.md`).

## 4. Machine notes

- The laptop has 14 GB of RAM. Run at most two or three concurrent Lean/Mathlib processes, and stream large certificate checks. One unstreamed check reached 10.8 GB and was killed.
- `research context` does not always offer a needed premise unless its target id appears in the query. Solvers then inline the proof.
