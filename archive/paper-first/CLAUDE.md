# Mitty — session rules

This repo is an autonomous mathematics research lab run inside Claude Code.

- On session start read `ORCHESTRATOR.md`, then run `.venv/bin/python scripts/ledger.py status` and read `STATUS.md`, then `RESUME.md` if present. The ledger is the memory.
- Branch `experimental/paper-first`: results are produced and verified on paper; a verbal `prober` pass skips TRIVIAL problems; lit-checks include a mandatory GitHub + Zenodo sweep (`scripts/github_search.py`).
- Agent definitions load at session start: after editing `plugin/agents/*.md`, start a new session, or dispatch `general-purpose` told to read the role file from disk (ORCHESTRATOR §7).
- Entry points: `/hunt` (autonomous loop), `/attack <problem>` (one user-supplied problem), and `/formalize <slug>` (manual Lean step for a paper-verified result; read `docs/RESEARCH.md` for its freeze, context and kernel gate). All delegate to `ORCHESTRATOR.md`; the loop never dispatches the formalizer.
- Python is `.venv/bin/python`. Dependencies are host-managed: `python3 -m mitty setup` installs or refreshes them without a model; agents never build venvs or install packages. External tools live under `tools/`; `tools/manifest.json` (from `./setup.sh --check`) says which exist.
- Subagent types: `scout`, `lit-checker`, `prober`, `solver`, `computer`, `verifier`, `formalizer` in `plugin/agents/` (symlinked from `.claude/agents/`; skills likewise in `plugin/skills/`). Their model tiers come from `plugin/models.json` (ORCHESTRATOR §7); cheap models get only light or standard work. The same files ship as the `mitty` Claude Code plugin. The orchestrator never does the mathematics itself.
- Honesty rules (ORCHESTRATOR §0) are non-negotiable: a status is never higher than its verification evidence. Statement drift and "already known" are the two failure modes to check first.
- Never commit compute artifacts over 5 MB; list them in `.gitignore` and say in `compute/report.md` how to regenerate them.
- `STATUS.md` is generated; edit the ledger, not the file. The README scoreboard is regenerated with `scripts/ledger.py readme`.
- Tests: `.venv/bin/python -m pytest tests -q`.
- No absolute machine paths in prompts, scripts, or docs; the repo root is the directory containing `ORCHESTRATOR.md`.
