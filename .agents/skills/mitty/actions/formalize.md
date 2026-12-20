# formalize: a Lean proof of a solved draft

This pipeline is separate from solving. Only the user starts it. Read `ORCHESTRATOR.md` section 9 and `docs/RESEARCH.md`, then run `.venv/bin/python -m mitty research doctor`. If the pinned Lean environment is missing, say so and stop.

1. **Eligible?** Run `.venv/bin/python scripts/ledger.py show <slug>`. The status must be `SOLVED_INFORMAL` or `PARTIAL`, with `writeup.tex` and a `verification*.md`. For a `PARTIAL`, formalize exactly the partial statement and keep the label. Otherwise explain and stop.
2. **Target.** Reuse a frozen parent target if `mitty research show <slug>` has one that still matches the claim. Otherwise send a `formalizer` to draft the target JSON in `lean/` from the original source statement.
3. **Fidelity.** A separate `verifier` compares the target with the original: domain, quantifiers, hypotheses and conclusion. It records a review tied to the exact fingerprint. If that is unresolved, mark it blocked and stop.
4. **Freeze and prove.** Run `mitty research freeze` and `mitty research context`. The `formalizer` translates the paper proof into supported steps, with a separate reviewed target for each useful lemma. Submit with `mitty research verify` and keep the diagnostics in `lean/`.
5. **Record.** On success set `SOLVED_FORMAL` with `frozen_fingerprint` for a solved parent. A `PARTIAL` keeps its status and gains the evidence. On failure add a note with the blocker and keep the paper status. If Lean exposes a real error in the paper proof, set `UNVERIFIED` and tell the user, because the result returns to review.

`mitty formalize <slug>` runs one metered worker turn against a frozen target. `--candidate FILE` checks a local proof without a model.

Tell the user exactly what the kernel checked and what is still prose.
