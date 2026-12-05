> **Newest checkpoint (2026-12-05):** see `CHECKPOINT-2026-12-05.md` (two Kerr–Newman bounds kernel-verified, new research-store backup `backups/research-store-2026-12-05.sql.xz`).
# Resume Mitty research

Read [Mitty’s current queue](STATUS.md) and the [physics checkpoint](CHECKPOINT-2026-12-04.md). At that checkpoint Mitty had settled the single-spin Myers–Perry question. Two Kerr–Newman problems passed literature review and are ready for target review and freezing.

On a fresh checkout, restore the [checkpoint research store](CHECKPOINT-2026-12-04.md#5-how-to-resume) before regenerating reports. The verifier uses it to confirm the whole-problem proof. Use the existing store when resuming a running lab.

Run `python3 scripts/ledger.py list OPEN` to see the current queue.
