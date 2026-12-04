"""Prepare the lab's dependencies on the host, outside any agent sandbox.

Backends call this before a research session so agents find a working
environment instead of trying (and failing) to install one from a sandbox.
No model is involved; `python3 -m mitty setup` runs it on its own.
"""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

STAMP = ".mitty-requirements"


def venv_python(root):
    for rel in (".venv/bin/python", ".venv/Scripts/python.exe"):
        path = root / rel
        if path.exists():
            return path
    return None


def requirements_digest(root):
    return hashlib.sha256((root / "requirements.txt").read_bytes()).hexdigest()


def venv_current(root):
    """True when the venv was populated by setup.sh from the current requirements.txt."""
    python = venv_python(root)
    if python is None:
        return False
    stamp = root / ".venv" / STAMP
    return stamp.is_file() and stamp.read_text().strip() == requirements_digest(root)


def _run(command, root, log):
    print("mitty: $ " + " ".join(map(str, command)), file=log, flush=True)
    return subprocess.run(command, cwd=root, stdout=log, stderr=log).returncode


def _kernel(root):
    """Ask the research checker whether the pinned Lean environment is ready."""
    result = subprocess.run([sys.executable, "-m", "mitty", "research", "doctor"], cwd=root,
                            capture_output=True, text=True)
    if result.returncode == 0:
        return {"ready": True, "compiler": json.loads(result.stdout).get("compiler")}
    return {"ready": False, "reason": (result.stderr or result.stdout).strip()[-400:]}


def prepare(root, *, install=True, force=False, tiers=(), log=sys.stderr):
    """Install what is missing (if allowed), then report what exists.

    tiers: extra setup.sh tiers to install, e.g. ("--lean", "--gap").
    Returns a dict with the tool manifest, kernel readiness and any setup failure.
    """
    root = Path(root).resolve()
    report = {"setup": "skipped"}
    posix = os.name == "posix"
    if install and (force or tiers or not venv_current(root)):
        if not posix:
            report["setup"] = "unsupported: run install.ps1 (see INSTALL.md), then retry"
        else:
            code = _run(["bash", str(root / "setup.sh"), *tiers], root, log)
            report["setup"] = "ok" if code == 0 else f"failed (setup.sh exit {code}); see the log above"
    elif install:
        report["setup"] = "up to date"
    python = venv_python(root) or Path(sys.executable)
    subprocess.run([str(python), str(root / "scripts" / "doctor.py"), "--root", str(root), "--json"],
                   cwd=root, stdout=subprocess.DEVNULL, stderr=log)
    manifest = root / "tools" / "manifest.json"
    report["tools"] = json.loads(manifest.read_text()) if manifest.is_file() else {}
    report["tools"].pop("checked_at", None)
    report["research_kernel"] = _kernel(root)
    return report


def summary(report):
    tools = report["tools"]
    ok = [name for name, value in tools.items() if value is True]
    missing = [name for name, value in tools.items() if value is False]
    kernel = report["research_kernel"]
    lines = [f"setup: {report['setup']}",
             f"available: {', '.join(ok) or 'none'}",
             f"missing: {', '.join(missing) or 'none'}",
             "research kernel: " + ("ready" if kernel["ready"] else f"NOT ready ({kernel['reason']})")]
    return "\n".join(lines)


def configure(commands):
    p = commands.add_parser("setup", help="install the lab's dependencies on this machine (no model)")
    p.add_argument("--repo", type=Path, default=Path.cwd(), help="MITTY checkout root")
    p.add_argument("--lean", action="store_true", help="also install the historical Lean/Mathlib tier")
    p.add_argument("--gap", action="store_true", help="also install GAP")
    p.add_argument("--check", action="store_true", help="only report what is installed")


def run(args):
    root = args.repo.resolve()
    if not (root / "ORCHESTRATOR.md").is_file():
        raise ValueError("Run from the MITTY checkout or pass --repo PATH.")
    tiers = tuple(flag for flag, on in (("--lean", args.lean), ("--gap", args.gap)) if on)
    report = prepare(root, install=not args.check, force=True, tiers=tiers)
    print(summary(report))
    if not report["research_kernel"]["ready"]:
        print("Prepare the research checker per docs/RESEARCH.md (elan toolchain, then "
              "`lake exe cache get && lake build` in mitty/environment).")
    return 1 if report["setup"].startswith(("failed", "unsupported")) else 0
