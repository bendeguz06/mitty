#!/usr/bin/env bash
# Install the Mitty implementation from this checkout.
#   ./install.sh --dir ~/mitty
# Clones only what the lab needs (excluding CI), builds the core
# tools, and prints what to do next. Re-running inside an existing install just updates it.
# Options: --dir <path> (default ~/mitty), --lean, --gap, --all, --no-setup
# Windows: use install.ps1 (runs this inside WSL2).
set -euo pipefail
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="${MITTY_REPO:-${KOGAION_REPO:-$SOURCE_DIR}}"
DIR="${MITTY_DIR:-${KOGAION_DIR:-$HOME/mitty}}"
SETUP_FLAGS=()
RUN_SETUP=1
while [ $# -gt 0 ]; do case "$1" in
  --dir) DIR="$2"; shift;;
  --lean|--gap|--all) SETUP_FLAGS+=("$1");;
  --no-setup) RUN_SETUP=0;;
  -h|--help) sed -n '2,8p' "$0"; exit 0;;
  *) echo "unknown option $1"; exit 1;;
esac; shift; done

say() { printf '\n\033[1m%s\033[0m\n' "$*"; }
need() { for c in "$@"; do command -v "$c" >/dev/null 2>&1 || { echo "missing: $c. Install it with your package manager and re-run."; exit 1; }; done; }
# On Debian/Ubuntu (including a fresh WSL), offer to install the build tools we need.
if [ "$RUN_SETUP" = 1 ] && command -v apt-get >/dev/null 2>&1; then
  missing=()
  for c in git curl python3 gcc make; do command -v "$c" >/dev/null 2>&1 || missing+=("$c"); done
  python3 -c 'import venv, ensurepip' >/dev/null 2>&1 || missing+=("python3-venv")
  if [ ${#missing[@]} -gt 0 ]; then
    cmd="sudo apt-get update && sudo apt-get install -y git curl build-essential python3 python3-venv python3-dev"
    say "Missing build tools: ${missing[*]}"
    echo "This needs:  $cmd"
    ans=""
    if [ -r /dev/tty ]; then printf "Run it now? [y/N] "; read -r ans < /dev/tty; fi
    case "$ans" in
      y|Y|yes) eval "$cmd";;
      *) echo "Not running it. Install those tools yourself, then re-run this installer."; exit 1;;
    esac
  fi
fi
need git curl python3 gcc make
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3,12) else 1)' || { echo "Python 3.12 or newer is required (found $(python3 --version))."; exit 1; }

if git -C "$DIR" rev-parse --git-dir >/dev/null 2>&1 && [ -e "$DIR/.git" ]; then
  [ -f "$DIR/mitty/research.py" ] || { echo "Choose a directory containing the Mitty implementation or a new destination."; exit 1; }
  say "Updating existing install in $DIR"
  if git -C "$DIR" rev-parse --verify '@{upstream}' >/dev/null 2>&1; then git -C "$DIR" pull --ff-only; fi
else
  say "Cloning Mitty into $DIR (lab files only)"
  git clone --sparse "$REPO" "$DIR"
  git -C "$DIR" sparse-checkout set .claude .claude-plugin plugin scripts tests tools lean problems discovery docs mitty formalizations examples skills
fi

[ -f "$DIR/mitty/research.py" ] || { echo "The selected revision has no Mitty research implementation."; exit 1; }

if [ "$RUN_SETUP" = 1 ]; then
  say "Building the core tools (Python venv, SAT solvers, nauty)"
  (cd "$DIR" && ./setup.sh "${SETUP_FLAGS[@]+"${SETUP_FLAGS[@]}"}")
fi

say "Done. Next:"
echo "  cd $DIR"
if command -v claude >/dev/null 2>&1; then
  echo "  claude              # then type /hunt, or /attack \"<your conjecture>\""
else
  echo "  npm install -g @anthropic-ai/claude-code   # Claude Code, the agent that runs the lab"
  echo "  claude              # then type /hunt, or /attack \"<your conjecture>\""
fi
echo "  See docs/RESEARCH.md for the required pinned Lean checker and offline demo."
echo "  ./setup.sh --gap    # optional: GAP, for group theory"
