# Running the lab: install options, cost and permissions

Everything here used to live in the README. It is the operational detail
behind the three-step quickstart: how else you can install, what a run costs,
how to make long runs smoother, and one note about
the repository's history. The methodology itself is in
[`METHODOLOGY.md`](METHODOLOGY.md) and the exact operating prompt is
[`ORCHESTRATOR.md`](../ORCHESTRATOR.md).

## Install options

All four roads end with a lab in `~/kogaion`. The lab runs on Claude Code
today; Codex and other coding agents are planned.

**1. Paste one sentence into your coding agent (easiest, any OS).** Open the
agent anywhere and paste:

```
Install kogaion: fetch https://raw.githubusercontent.com/TRBF/kogaion/main/INSTALL.md and follow it.
```

The agent clones the lab, builds what your machine can build, verifies it,
and tells you what to type next. [`INSTALL.md`](../INSTALL.md) is written for
the agent, with notes for macOS, Linux, and Windows (native Git Bash or WSL2).

**2. As a Claude Code plugin.** Three commands inside Claude Code, from any
directory:

```
/plugin marketplace add TRBF/kogaion
/plugin install kogaion@kogaion
/kogaion:setup
```

After that `/kogaion:hunt` and `/kogaion:attack "<conjecture>"` work from
anywhere; they find the lab in `~/kogaion`. The plugin is the
[`plugin/`](../plugin/) directory of this repository.

**3. One shell line.**

```bash
curl -fsSL https://raw.githubusercontent.com/TRBF/kogaion/main/install.sh | bash     # Linux / macOS
irm  https://raw.githubusercontent.com/TRBF/kogaion/main/install.ps1 | iex           # Windows PowerShell (sets up WSL2)
```

`install.sh` accepts `--dir <path>`, `--lean`, `--gap`, `--all` and
`--no-setup`; re-running it inside an existing install updates it.

**4. From source.**

```bash
git clone https://github.com/TRBF/kogaion && cd kogaion
./setup.sh            # core: Python venv + cadical, kissat, drat-trim, nauty  (~5 min)
./setup.sh --lean     # optional: Lean 4 + Mathlib                              (~8 GB, ~15 min)
./setup.sh --gap      # optional: GAP 4.16 with packages                        (~1.7 GB, ~10 min)
./setup.sh --check    # see which tiers are present (writes tools/manifest.json)
```

### Optional tiers

Both are large and slow and neither is needed to start:

- `./setup.sh --lean` installs Lean 4 + Mathlib, needed for machine-checked
  proofs (the `formalizer` agent is not dispatched without it).
- `./setup.sh --gap` installs GAP, needed for group-theory computations.

Without a C compiler the installer skips the compiled solvers and the Python
tier still works (pysat bundles a CaDiCaL solver). Agents read
`tools/manifest.json`, skip strategies whose tool is not installed, and say so
in their reports.

### Requirements

Linux (macOS with Homebrew is best-effort; Windows via Git Bash or WSL2 as
described in `INSTALL.md`), Python 3.12 or newer, gcc, make, git, curl.

### Starting the lab

```bash
cd ~/kogaion
claude            # open your coding agent in the folder (Claude Code today; Codex and others coming)
```

Then, inside the agent:

- `/hunt` runs the autonomous loop: discover, lit-check, prioritize, solve,
  verify, repeat. `/hunt resume` picks up interrupted work from `RESUME.md`.
- `/attack <statement | URL | arXiv id>` skips discovery and runs lit-check,
  solve, and verify on one problem you bring.

With the plugin, the same commands are `/kogaion:hunt` and `/kogaion:attack`.

## What it costs

Agents run on Claude Opus by default; the `model:` line in each
`plugin/agents/*.md` file (symlinked into `.claude/agents/`) is the knob. A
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
