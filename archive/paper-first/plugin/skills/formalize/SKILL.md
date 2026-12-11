---
name: formalize
description: Formalize one paper-verified result in Lean (ORCHESTRATOR §10). Manual step, outside the research loop. Use when the user says /formalize <slug>, "formalize this in Lean", or "kernel-check this result".
---

# /formalize <slug>

**Where:** Run from the Mitty checkout containing `mitty/research.py` and `ORCHESTRATOR.md`.

Lean formalization is separate from solving. Only the user starts it. Read `ORCHESTRATOR.md` §0 and §10 and `docs/RESEARCH.md` first. Run `.venv/bin/python -m mitty research doctor` (`./setup.sh --check` reports only the historical OpenProblems tier). If the pinned environment is missing, say so and stop.

1. **Check eligibility.** Run `.venv/bin/python scripts/ledger.py show <slug>`. The status must be `SOLVED_INFORMAL` or `PARTIAL`, and `writeup.tex` and at least one `verification*.md` report must exist. Otherwise tell the user why and stop. For a `PARTIAL`, formalize exactly the partial statement and keep the label.
2. **Target.** If a fidelity-approved, frozen parent target already exists in the store (`research show <slug>`) and still matches the claim, reuse it and skip to step 4. Otherwise dispatch the `formalizer` with `statement.md`, `writeup.tex`, the `verification*.md` reports. It drafts the target JSON from the ORIGINAL source statement under `problems/<slug>/lean/`.
3. **Fidelity review.** A separate heavy `verifier` compares the target with the original statement (domain, quantifiers, hypotheses, conclusion) and records the review tied to the exact fingerprint. If it is unresolved, mark it blocked and stop.
4. **Freeze, context, proof.** Freeze with `python3 -m mitty research freeze`, get a context, and have the `formalizer` translate the paper proof into supported steps. Give each useful intermediate lemma its own reviewed target. Submit with `python3 -m mitty research verify`. Save diagnostics in `problems/<slug>/lean/`.
5. **Record.** After every dispatch, add its record with tokens (§7). On success, upsert `SOLVED_FORMAL` (for a `SOLVED_INFORMAL` parent) with `frozen_fingerprint`, and extend `verification_level` with the kernel evidence. For a `PARTIAL`, add the fingerprint and evidence and keep the status. On failure, add a note with the blocker and keep the paper status. If the formalizer reports a real error in the paper proof, set `UNVERIFIED` and tell the user: the result goes back to §6. Commit.

Tell the user exactly what the kernel checked and what is still prose only.
