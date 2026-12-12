# Review the entropy draft and attempt Lean formalization

From the checkout root, run an offline preflight with the pinned Lean environment and Python virtual environment installed.

```sh
.venv/bin/python -m examples.algebra.entropy.run --daily-budget 600000 --budget 300000
```

The preflight runs the exact SymPy checks, compiles the paper and checks that both proposed statements elaborate in Lean. It spends no model tokens. Add `--live` to authorize the full run with a ChatGPT-authenticated Codex CLI. Add `--claim kerr` or `--claim emd` to select one claim.

The example sets a 600,000-token checkout-wide ceiling for the current UTC day and an absolute 300,000-token ceiling for each problem and its account. Existing usage counts. A single call can exceed the ceiling.

Each claim gets the same draft and its own original ledger statement. The runner requests the standard five paper checks. Only a fully verified paper can proceed to the separate Lean target review. The reviewer must approve the exact target fingerprint before Mitty freezes it and attempts a kernel-checked proof. The targets cover the original Appendix B and C inequalities and the stated endpoint zeros. The stronger estimates and thermodynamic interpretation remain outside these Lean targets.

The live run writes the normal Mitty ledger, budget and research records. Inspect `problems/<slug>/codex/` for the paper and reviews and `problems/<slug>/lean/codex/` for the target and formalization evidence. A stalled attempt can leave a verified paper without a Lean proof. Check `.venv/bin/mitty cost` before retrying. The same command reuses compatible reviews and skips completed claims. Reconcile any differing local manuscript before rerunning.
