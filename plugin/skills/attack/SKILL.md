---
name: attack
description: Bring one conjecture or open problem (plain statement, URL, or arXiv reference) and run the lab's lit-check, solve, and verify pipeline on it alone. Use when the user says /attack, "try to prove this", or pastes a conjecture.
---

# /attack <statement | URL | arXiv id[, section]>

**Where:** Run from the Mitty checkout containing `mitty/research.py` and `ORCHESTRATOR.md`.

Run the lab on exactly one user-supplied problem. Read `ORCHESTRATOR.md` first; §0 (honesty), §3, §5, §6 and §9 apply verbatim. Run `./setup.sh --check` so `tools/manifest.json` is fresh.

1. **Intake.**
   - URL or arXiv id: dispatch a `scout` to fetch it and return the verbatim statement, source citation, and known partial results. Do not paraphrase.
   - Plain text: use it verbatim; source is `user, <today's date>`. Ask the user only if a quantifier or definition is genuinely ambiguous; otherwise record your reading in `statement.md` under "Interpretation".
   - Pick a kebab-case slug (`<author>-<key-terms>`), write the statement to a temp file, and run:
     ```
     .venv/bin/python scripts/new_problem.py <slug> --title "<title>" --source "<source>" --statement-file <tmpfile> --N <1-5> --T <0-1> [--source-key erdos:123]
     ```
2. **Lit-check (§3, §7 passes).** If the source has a stable id, pass `--source-key` at intake. Run `.venv/bin/python scripts/ledger.py reuse <slug>` first; if it reuses a verdict, tell the user and stop. Otherwise dispatch `lit-checker` with `problems/<slug>/statement.md`, first as triage with `model: sonnet`, then on its default heavy model only if triage would leave it open; save its report as `problems/<slug>/lit_check.md`. If `SOLVED`: upsert status `ALREADY_SOLVED` with the citation, tell the user, stop. If `AMBIGUOUS`: upsert `AMBIGUOUS`, tell the user what is unclear, stop.
   Record every dispatch with its tokens (§7, token ledger).
3. **Score (§4)** and upsert `OPEN` with the revised `N`, `T`.
4. **Freeze and solve (§5).** Use the formalizer and a separate fidelity reviewer as described in `docs/RESEARCH.md`. Only dispatch with a successful frozen context. Solve under the §9 budget: one `computer` plus up to three `solver`s with different strategies, then a fresh critic. Attempts go to `problems/<slug>/attempts/`, code and outputs to `problems/<slug>/compute/` with a `report.md`.
5. **Verify (§6)** anything claimed: 6.1 statement fidelity, 6.2 novelty re-check, 6.3 three adversarial `verifier`s who never saw the solving process, 6.4 mandatory frozen-target kernel verification. Reports go to `problems/<slug>/verification.md`.
6. **Record.** Include the current verified fingerprint in any solved promotion. Upsert the final status with `result_summary` and `verification_level`. If the status is PARTIAL or higher, write `problems/<slug>/writeup.tex`. Commit. Tell the user the status and exactly what was and was not verified.

Keep intermediate lemmas under their own target IDs.
