# hunt: find problems and work through them

Hunt does not stop for direction. It takes its own best direction, writes down why, and the user can redirect it at any time by editing `direction.md` or telling you.

1. Run `mitty hunt --mode local --limit 3`, with `--match` for a topic. This is free. Read `STATUS.md` for questions that wait on the user.
2. If fewer than ten scored problems are open, or the topic has none, send `scout`s to different sources (`ORCHESTRATOR.md` section 2). Give each one the output of `py scripts/ledger.py keys <prefix>` so it skips known problems. Merge with `py scripts/merge_discovery.py`.
3. Rank by N × T and tell the user which problems you will take, in one line each.
4. Take each problem through [attack.md](attack.md) with two changes. At step 3, choose the best direction yourself and record your reason in `attempts/rounds.md`. After a GAP, move to the next round size yourself and stop the problem after `stark`.
5. Work through three problems, then report and offer to continue. Continue without asking if the user said to keep going.

If only the user can answer something, set `blocked_on_human` on that problem in the ledger and take the next one.

With `auto`, run `mitty hunt --auto --backend <claude or codex, the tool you are in> --limit 3` instead and report how to follow it.
