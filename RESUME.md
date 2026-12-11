# Resume Mitty on codex-experimental

Run `python3 -m mitty status` in the checkout. Use `python3 -m mitty cost SLUG` to inspect recorded usage, then `python3 -m mitty resume SLUG` to continue within the saved allowance. A job that has never run under Codex needs an explicit `--budget TOTAL`. A hunt shares its ceiling across its problems. Repeating `hunt` starts a new account.

Keep both databases in `.mitty/`. The Codex database holds billing observations and stage checkpoints. The research database holds verified Lean declarations. On a fresh checkout without a research store, use the [restore command](README.md#start-here) before regenerating reports.

The CCLP result is SOLVED_INFORMAL. Rebuild the existing manuscript with `python3 -m mitty paper cclp-ads5-reverse-isoperimetric-abq-negative`. Its separate Lean work is still in progress. See [the ledger](ledger.jsonl) for the recorded history.
