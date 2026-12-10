> **Newest store backup (2026-12-10):** `backups/research-store-2026-12-10.sql.xz` (adds kerr-newman-polar-view-size-inequalities SOLVED_FORMAL, CCLP targets frozen). Restore with `python3 scripts/restore_research_store.py backups/research-store-2026-12-10.sql.xz` on a fresh checkout.
# Resume Mitty research

Read [Mitty’s current queue](STATUS.md) and the [physics checkpoint](CHECKPOINT-2026-12-04.md). At that checkpoint Mitty had settled the single-spin Myers–Perry question. Two Kerr–Newman problems passed literature review and are ready for target review and freezing.

On a fresh checkout, restore the [checkpoint research store](CHECKPOINT-2026-12-04.md#5-how-to-resume) before regenerating reports. The verifier uses it to confirm the whole-problem proof. Use the existing store when resuming a running lab.

Run `python3 scripts/ledger.py list OPEN` to see the current queue.
