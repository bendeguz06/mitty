---
name: attack
description: Bring one conjecture or open problem (plain statement, URL, or arXiv reference) and run the lab's lit-check, solve, and verify pipeline on it alone. Use when the user says /attack, "try to prove this", or pastes a conjecture.
---

# /attack <statement | URL | arXiv id[, section]>

**Where:** Run from the Mitty checkout containing `mitty/research.py` and `ORCHESTRATOR.md`.

Run the lab on exactly one user-supplied problem. Read `ORCHESTRATOR.md` first; §0 (honesty), §3, §5, §6 and §9 apply verbatim. This is the paper-first pipeline: no Lean during the attack (Lean is `/formalize`, §10). Run `./setup.sh --check` so `tools/manifest.json` is fresh.

1. **Intake.**
   - URL or arXiv id: dispatch a `scout` to fetch it and return the verbatim statement, source citation, and known partial results. Do not paraphrase.
   - Plain text: use it verbatim; source is `user, <today's date>`. Ask the user only if a quantifier or definition is genuinely ambiguous; otherwise record your reading in `statement.md` under "Interpretation".
   - Pick a kebab-case slug (`<author>-<key-terms>`), write the statement to a temp file, and run:
     ```
     .venv/bin/python scripts/new_problem.py <slug> --title "<title>" --source "<source>" --statement-file <tmpfile> --N <1-5> --T <0-1> [--source-key erdos:123]
     ```
2. **Triage (§3a).** If the source has a stable id, pass `--source-key` at intake. Run `.venv/bin/python scripts/ledger.py reuse <slug>` first; if it reuses a verdict, tell the user and stop. Otherwise dispatch `lit-checker` with `problems/<slug>/statement.md` as triage with `model: sonnet` (it runs the mandatory GitHub sweep, `scripts/github_search.py`); save its report as `problems/<slug>/lit_check.md`. If `SOLVED`: upsert status `ALREADY_SOLVED` with the citation, tell the user, stop. If `AMBIGUOUS`: upsert `AMBIGUOUS`, tell the user what is unclear, stop.
   Record every dispatch with its tokens (§7, token ledger).
3. **Probe (§3b).** Dispatch `prober` with the statement and the triage report; it writes `problems/<slug>/probe.md`. `ALREADY_SETTLED`: upsert `KNOWN_RESULT` / `ALREADY_SOLVED` with the lit-check citation, stop. `TRIVIAL`: if the residual is open in the literature, run the §3b″ cheap confirm and continue to step 7 on success; otherwise upsert `TRIVIAL`, show the user the sketch, stop (the user may still ask for more). `ILL_POSED`: upsert `AMBIGUOUS`, stop. If `INTENDED_READING` is not `none`, open the intended statement as a new candidate with `--parent` (§3b) and tell the user. Otherwise continue; if `RESIDUAL_NARROWER: yes`, re-scope `statement.md` and the ledger per §3b first. If the probe lists a finite counterexample search, run the §3b′ quick kill before step 4.
4. **Novelty (§3c).** Dispatch `lit-checker` on its default heavy model; append to `lit_check.md`. Handle `SOLVED` / `AMBIGUOUS` as in step 2.
5. **Score (§4)** with the probe's `T_ESTIMATE` and upsert `OPEN` with `N`, `T`.
6. **Solve on paper (§5).** Under the §9 budget: one `computer` plus up to three `solver`s with different strategies (seeded from `probe.md`), then a fresh critic. Attempts go to `problems/<slug>/attempts/`, code and outputs to `problems/<slug>/compute/` with a `report.md`. Do not dispatch the formalizer.
7. **Verify (§6)** anything claimed: 6.1 statement fidelity, 6.2 novelty re-check (`"pass":"recheck"`), 6.3 three adversarial `verifier`s who never saw the solving process. Reports go to `problems/<slug>/verification.md`.
8. **Record.** Upsert the final status with `result_summary` and `verification_level` (`SOLVED_INFORMAL` is refused without the §6 evidence). If the status is PARTIAL or higher, write `problems/<slug>/writeup.tex`. Commit. Tell the user the status, exactly what was and was not verified, and that `/formalize <slug>` can attempt a Lean proof.
