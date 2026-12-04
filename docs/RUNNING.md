# Running the lab: install options, cost and permissions

Everything here used to live in the README. It is the operational detail
behind the three-step quickstart: how else you can install, what a run costs,
how to make long runs smoother, and one note about
the repository's history. The methodology itself is in
[`METHODOLOGY.md`](METHODOLOGY.md) and the exact operating prompt is
[`ORCHESTRATOR.md`](../ORCHESTRATOR.md).

## From this checkout

Follow [the Mitty installation instructions](../INSTALL.md) and [the frozen-target workflow](RESEARCH.md). Run either client from this checkout so its research agents use the local verifier.

The optional `./setup.sh --lean` build is for historical Kogaion proofs. The MVP uses the Lean pin at the repository root and the existing Analysis Mathlib lock. The optional GAP tier supports computational investigations.

### Requirements

Linux (macOS with Homebrew is best-effort; Windows via Git Bash or WSL2 as
described in `INSTALL.md`), Python 3.12 or newer, gcc, make, git, curl.

### Starting Claude Code

```bash
cd <mitty-checkout>
claude            # start a Claude Code session
```

Then, inside the agent:

- `/hunt` runs the autonomous loop: discover, lit-check, prioritize, solve,
  verify, repeat. `/hunt resume` picks up interrupted work from `RESUME.md`.
- `/attack <statement | URL | arXiv id>` skips discovery and runs lit-check,
  solve, and verify on one problem you bring.

With the plugin, the same commands are `/kogaion:hunt` and `/kogaion:attack`.

## Codex CLI

Install the OpenAI Codex CLI on PATH, run `codex login` once, and check `codex login status`. The adapter was tested with `codex-cli 0.173.0-alpha.4.1`. For an automated account, Codex also supports `CODEX_API_KEY` on the invoking process. MITTY delegates authentication to the CLI. See [OpenAI's noninteractive CLI guide](https://developers.openai.com/codex/noninteractive/).

```sh
python3 -m mitty codex setup
python3 -m mitty codex attack 'Your exact conjecture'
python3 -m mitty codex attack - --timeout 900 --json < conjecture.txt > events.jsonl
python3 -m mitty codex hunt kourovka
python3 -m mitty codex hunt resume
```

Run in the checkout root or specify `--repo PATH`. Before each research session MITTY prepares the dependencies on the host, outside the Codex sandbox. If `.venv` is missing or was not built from the current `requirements.txt`, it runs `./setup.sh` (core tier). It then refreshes `tools/manifest.json` and checks the research kernel (`mitty research doctor`). The summary goes to stderr and into the orchestrator's prompt. Agents are told that dependencies are host-managed and not to create venvs or install packages. A stage that needs a missing tool is reported as blocked. `--no-setup` skips installation but still reports. `python3 -m mitty codex setup` (or the backend-neutral `python3 -m mitty setup [--lean] [--gap]`) runs the full setup without starting a model.

MITTY then starts `codex exec` and sends the workflow and its argument through stdin. Normal output is the final response on stdout and progress on stderr. With `--json`, stdout streams Codex events, including tool activity. The session uses the workspace-write sandbox with noninteractive approvals and live web search. Two settings differ from Codex's defaults. Network access is on (`sandbox_workspace_write.network_access=true`) so agents can fetch papers and data; `--offline` turns it off. The repository's Git directory is added as a writable root (`--add-dir`) so the workflow can commit; Codex otherwise mounts `.git` read-only. Nothing is pushed. An unavailable source, tool or permission can still block a research stage. Check the final report and kernel evidence for the research outcome.

The orchestrator uses Codex's configured model unless you pass `--model NAME`. Subagents use the tier table in `plugin/models.json`: heavy for solving, verification, formalization and literature checks, standard for exploratory computation and scouting, light for mechanical chores. `mitty codex` passes the table into the prompt, and the orchestrator sets `model` and `reasoning_effort` on each `spawn_agent`. Override a tier for one run with `--tier light=MODEL` (repeatable), or edit the `codex` table. The available model names depend on the Codex account.

The orchestrator loads the existing skill, assigns the shared role prompts to fresh Codex subagents, and waits for independent attempts or reviews. It uses the same problem directories, ledger and checkout-local `.mitty/research.sqlite3`. A new Git worktree starts with its own local database. Use `hunt resume` to read that checkout's ledger and resume notes. See [research state and proof verification](RESEARCH.md).

A research command returns the Codex process status. On Linux or macOS, Ctrl-C exits 130, SIGTERM exits 143, and `--timeout SECONDS` exits 124 after stopping the local process group. Omit the timeout for an open-ended hunt. Files written before interruption remain available for inspection. Use WSL for POSIX process-group cancellation on Windows.

For sheet labs, add an agent with `--provider codex`. Each turn runs read-only in a fresh temporary directory with a 180-second timeout. MITTY sends the sheet role, profile and preceding outputs on stdin and records the final text and token usage in the lab database. A failed turn records a failed output, and the sheet run exits 1. Use `results RUN_ID` and `trace RUN_ID` as for other providers.

## What it costs

Agents run on the tier their role is given in `plugin/models.json`. On Claude Code that means Opus for solver, verifier, formalizer and lit-checker, Sonnet for computer and scout, and Haiku for the light chores the orchestrator hands off. The `model:` line in each `plugin/agents/*.md` file (symlinked into `.claude/agents/`) must match the table; `tests/test_models.py` checks it. ORCHESTRATOR.md section 7 has the dispatch rules: verification, critics, novelty checks and fidelity reviews never run below heavy. A
full solving round on one problem (one computer, three solvers, one critic) is
on the order of 1.5M subagent tokens, and the budget policy in
`ORCHESTRATOR.md` section 9 caps most problems at two rounds. Verification is
never budget-limited. The results in the README were produced on a 16-core
machine with 7 GB of RAM; long SAT sweeps run under `timeout`.

## Permissions during long runs

A multi-hour `/hunt` triggers many approval prompts in Claude Code's default
mode. The Claude Code docs describe how to pre-approve a project's own
commands (the lab's Python, `tools/`, `scripts/`, `git add` and `git commit`)
and the maths sites the lit-checker reads; that is your call and is not
shipped in this repo.

## Repo history note

History was rewritten on 2026-11-30 to remove an accidentally committed GAP
install and superseded raw compute outputs (old head `944a7e27`, new head
`283cd6f1`; every commit and the final tree are unchanged). Clones made before
that date must be re-cloned.
