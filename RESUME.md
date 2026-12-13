# Resume Mitty on codex-experimental

To start the next interactive research session from a terminal, run `python3 -m mitty session resume`. Inside Codex use `$mitty resume`. Both direct the researcher to [the latest handoff](CONTEXT.md). Interactive Codex usage is separate from Mitty worker budgets.

Run `python3 -m mitty status` in the checkout. Use `python3 -m mitty cost SLUG` to inspect recorded usage, then `python3 -m mitty resume SLUG` for a zero-token local report. Explicitly select `--mode economical` for one live turn or `--mode publication` for the full workflow. Token ceilings are optional. Set `--budget TOTAL` to cap an account or use `--no-budget` to ignore saved limits for one run. A hunt shares its ceiling across its problems. Repeating a live `hunt` starts a new account.

Keep both databases in `.mitty/`. The Codex database holds billing observations and stage checkpoints. The research database holds verified Lean declarations. On a fresh checkout without a research store, use the [restore command](README.md#start-locally) before regenerating reports.

The CCLP result is SOLVED_INFORMAL. Rebuild the existing manuscript with `python3 -m mitty paper cclp-ads5-reverse-isoperimetric-abq-negative`. Its separate Lean work is still in progress. See [the ledger](ledger.jsonl) for the recorded history.
