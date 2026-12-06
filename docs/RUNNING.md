# Running the lab: install options, cost and permissions

Everything here used to live in the README. It is the operational detail
behind the three-step quickstart: how else you can install, what a run costs,
how to make long runs smoother, and one note about
the repository's history. The methodology itself is in
[`METHODOLOGY.md`](METHODOLOGY.md) and the exact operating prompt is
[`ORCHESTRATOR.md`](../ORCHESTRATOR.md).

## From this checkout

Follow [the Mitty installation instructions](../INSTALL.md) and [the frozen-target workflow](RESEARCH.md). Run Claude Code from this checkout so its research agents use the local verifier.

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
