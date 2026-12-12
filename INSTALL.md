# Installing Mitty from this checkout

## 1. Prerequisites (check, then install what is missing)

| need | check | install if missing |
|---|---|---|
| git | `git --version` | package manager, or https://git-scm.com |
| Python ≥ 3.12 | `python3 --version` or `python --version` | package manager, python.org, or `winget install Python.Python.3.12` |
| C compiler + make (optional, for the fast solvers) | `gcc --version && make --version` | Debian/Ubuntu: `sudo apt-get install -y build-essential python3-venv python3-dev`; macOS: `xcode-select --install`; Windows: skip (see §3) |
| curl | `curl --version` | package manager |

Ask before running anything with `sudo`.

## 2. Prepare Codex and optional Lean

Start in the Mitty checkout containing `mitty/research.py`. Install Codex CLI and TeX Live with pdflatex. Run `codex login` and choose ChatGPT. Mitty's transport is tested against Codex CLI 0.177.1 (`TESTED_VERSION` in `mitty/codex.py`); a different version prints a warning at login.

To check the installed CLI without spending allowance, run `.venv/bin/python -m pytest tests/test_codex_cli_contract.py`. It confirms that every flag and feature switch Mitty passes still exists, and it is skipped when `codex` is not on PATH. For one tiny live turn through the same transport, run `.venv/bin/python scripts/codex_smoke.py`. Add `--effort xhigh` or `--model MODEL` to try a reviewer override from `plugin/models.json`, or `--web` to exercise search. It spends a small amount of ChatGPT allowance, prints the reported usage and writes nothing to the ledger. For optional formalization, install elan if needed, then run `elan toolchain install "$(cat lean-toolchain)"`. Use [the research instructions](docs/RESEARCH.md) to prepare Mathlib and the physics library or run the offline demo. Use Linux, macOS or WSL for the local controller.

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

## 5. Preview the queue

```sh
source .venv/bin/activate
mitty hunt --mode local --limit 3
mitty benchmark
```

See [the research commands](README.md) before spending your allowance.
