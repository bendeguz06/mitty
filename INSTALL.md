# Installing Mitty from this checkout

## 1. Prerequisites (check, then install what is missing)

| need | check | install if missing |
|---|---|---|
| git | `git --version` | package manager, or https://git-scm.com |
| Python ≥ 3.12 | `python3 --version` or `python --version` | package manager, python.org, or `winget install Python.Python.3.12` |
| C compiler + make (optional, for the fast solvers) | `gcc --version && make --version` | Debian/Ubuntu: `sudo apt-get install -y build-essential python3-venv python3-dev`; macOS: `xcode-select --install`; Windows: skip (see §3) |
| curl | `curl --version` | package manager |

Ask before running anything with `sudo`.

## 2. Prepare the research checker

Start in the Mitty checkout containing `mitty/research.py`. Install elan if needed, then run `elan toolchain install "$(cat lean-toolchain)"`. Use [the research instructions](docs/RESEARCH.md) to prepare Mathlib and the physics library or run the offline demo. The checkout supplies the Claude Code skills and the Codex CLI adapter. For Codex, install the CLI on PATH, sign in with `codex login`, then follow the [Codex CLI instructions](docs/RUNNING.md#codex-cli).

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
- `./setup.sh --lean` — Build the historical Kogaion Lean project under `lean/OpenProblems` (~8 GB). The Mitty research checker uses the environment in section 2.
- `./setup.sh --gap` — GAP 4.16 (~1.7 GB). Needed for group-theory computations.

## 4. Verify

```bash
./setup.sh --check          # prints a table; writes tools/manifest.json
.venv/bin/python -m pytest tests -q     # (.venv/Scripts/python on Windows)
```

Expected: `venv OK`; `cadical`, `kissat`, `drat_trim`, `nauty` OK where a
compiler was present; `lean`/`gap` OK only if those tiers were installed;
all tests pass.

## 5. Tell the user how to start

```
cd <mitty-checkout>
claude            # or your coding agent, started inside the folder
/hunt                                  # find and attack open problems on its own
/attack "<a conjecture, URL, or arXiv id>"   # bring one problem
```

Report the doctor table verbatim and list anything that was skipped.
