# Installing Mitty from this checkout

## 1. Prerequisites (check, then install what is missing)

| need | check | install if missing |
|---|---|---|
| git | `git --version` | package manager, or https://git-scm.com |
| Python ≥ 3.12 | `python3 --version` or `python --version` | package manager, python.org, or `winget install Python.Python.3.12` |
| C compiler + make (optional, for the fast solvers) | `gcc --version && make --version` | Debian/Ubuntu: `sudo apt-get install -y build-essential python3-venv python3-dev`; macOS: `xcode-select --install`; Windows: skip (see §3) |
| curl | `curl --version` | package manager |

Ask before running anything with `sudo`.

## 2. Sign in to Claude Code, Codex or both

Mitty works with either tool. Both use your subscription login. API keys are not used.

- **Claude Code:** install it from https://claude.com/claude-code, then run `claude` and sign in. Check with `claude auth status`.
- **Codex:** install the Codex CLI, run `codex login` and choose ChatGPT. Check with `codex login status`. Mitty's worker transport is tested against version 0.177.1 (`TESTED_VERSION` in `mitty/codex.py`), and another version prints a warning.

Both read the same skill from this checkout: `/mitty` in Claude Code and `$mitty` in Codex. Start a new session after installing. If `.claude/skills/mitty` is a text file instead of a link, your Git has symbolic links turned off. Run `git config core.symlinks true` and check the file out again, or use WSL2.

To check the installed command lines without spending anything, run `.venv/bin/python -m pytest tests/test_codex_cli_contract.py tests/test_orchestrator.py`. For one tiny live turn run `.venv/bin/python scripts/worker_smoke.py --backend claude` or `--backend codex`.

Building PDFs needs pdflatex (TeX Live). Lean is optional and only for `formalize`: install elan, run `elan toolchain install "$(cat lean-toolchain)"`, then follow [the Lean instructions](docs/RESEARCH.md).

## 3. Build the tools

```bash
./setup.sh
```

This creates `.venv`, installs the pinned Python packages, and, when gcc and
make exist, builds cadical, kissat, drat-trim and nauty into `tools/`. Without
a compiler it prints a notice and skips them: the Python tier still works
because pysat bundles a CaDiCaL solver, and the agents read
`tools/manifest.json` and adapt.

Platform notes:
- **macOS**: run `xcode-select --install` first if gcc is missing.
- **Windows, native (Git Bash)**: `./setup.sh` runs in Git Bash. There is
  usually no gcc, so expect the compiled solvers to be skipped. The venv lives
  in `.venv/Scripts/` instead of `.venv/bin/`; use `.venv/Scripts/python`
  wherever the repo says `.venv/bin/python`.
- **Windows, full power**: use WSL2 (`wsl --install -d Ubuntu`) and do the
  Linux steps inside it; everything builds there.

Optional tiers, only if the user wants them (they are large and slow):
- `./setup.sh --lean` — Build the historical Kogaion Lean project under `lean/OpenProblems` (~8 GB). The Mitty research checker uses the environment in `docs/RESEARCH.md`.
- `./setup.sh --gap` — GAP 4.16 (~1.7 GB). Needed for group-theory computations.

## 4. Verify

```bash
./setup.sh --check          # prints a table; writes tools/manifest.json
.venv/bin/python -m pytest tests -q     # (.venv/Scripts/python on Windows)
```

Expected: `venv OK`; `cadical`, `kissat`, `drat_trim`, `nauty` OK where a
compiler was present; `lean`/`gap` OK only if those tiers were installed;
all tests pass.

## 5. Preview the queue

```sh
source .venv/bin/activate
mitty hunt --mode local --limit 3
mitty benchmark
```

Both commands are free. See [the README](README.md) to start solving, and [unattended runs](docs/RUNNING.md) before spending your allowance.

On a fresh clone, restore the proof evidence before writing to the ledger. Skip this if `.mitty/research.sqlite3` already exists.

```sh
python3 scripts/restore_research_store.py backups/research-store-2026-12-10.sql.xz
```
