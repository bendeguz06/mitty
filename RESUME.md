> **Branch `experimental/paper-first` (2026-12-11):** the pipeline is now triage, then probe, then novelty check, then paper solve, then paper verify. Lean moved to the manual `/formalize <slug>` step (ORCHESTRATOR §10). OPEN problems with frozen Lean targets (`cclp-ads5-reverse-isoperimetric-abq-negative`) keep them for a later `/formalize`; their next step is the §3b probe, then paper solving.

> **Newest store backup (2026-12-10):** `backups/research-store-2026-12-10.sql.xz` (adds kerr-newman-polar-view-size-inequalities SOLVED_FORMAL, CCLP targets frozen). Restore with `python3 scripts/restore_research_store.py backups/research-store-2026-12-10.sql.xz` on a fresh checkout.
# Resume Mitty research

Read [Mitty’s current queue](STATUS.md) and the [physics checkpoint](CHECKPOINT-2026-12-04.md). At that checkpoint Mitty had settled the single-spin Myers–Perry question. Two Kerr–Newman problems passed literature review and are ready for target review and freezing.

On a fresh checkout, restore the [checkpoint research store](CHECKPOINT-2026-12-04.md#5-how-to-resume) before regenerating reports. The verifier uses it to confirm the whole-problem proof. Use the existing store when resuming a running lab.

Run `python3 scripts/ledger.py list OPEN` to see the current queue.
