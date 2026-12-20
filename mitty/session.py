"""Start one interactive researcher or save a compact, durable research handoff."""
import os
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from .providers import BACKENDS, default_backend
from .workflow import lock

ACTIONS = ("resume", "hunt", "attack", "publish")
CONTEXT_BYTES = 6000


def configure(commands):
    start = commands.add_parser("session", help="open an interactive research session in Codex or Claude Code")
    start.add_argument("action", nargs="?", choices=ACTIONS, default="resume")
    start.add_argument("target", nargs="?", help="slug, topic or quoted statement")
    start.add_argument("--dry-run", action="store_true", help="preview without starting a session")
    start.add_argument("--backend", choices=tuple(BACKENDS), help="codex or claude (default codex if installed)")
    save = commands.add_parser("checkpoint", help="archive a research report from stdin and refresh CONTEXT.md")
    for field in ("focus", "summary", "evidence", "next"):
        save.add_argument("--" + field, required=True)


def checkpoint(root, args, report):
    fields = [args.focus, args.summary, args.evidence, args.next]
    if not report.strip() or not all(value.strip() for value in fields):
        raise ValueError("Provide all handoff fields and a nonempty research report on stdin")
    (root / ".mitty").mkdir(exist_ok=True)
    with lock(root):
        current = root / "CONTEXT.md"
        previous = current.read_text()
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
        archive = root / "history" / (stamp + ".md")
        path = archive.relative_to(root)
        context = "# Mitty research handoff\n"
        for label, value in zip(("Focus", "State", "Evidence", "Next action"), fields):
            context += f"\n## {label}\n\n{value.strip()}\n"
        context += f"\n## Latest report\n\n[{stamp}]({path})\n"
        if len(context.encode()) > CONTEXT_BYTES:
            raise ValueError("Shorten the handoff to 6000 UTF-8 bytes. Put detail in the report on stdin.")
        archive.parent.mkdir(exist_ok=True)
        with archive.open("x") as out:
            out.write(f"# Research session {stamp}\n\n{report.strip()}\n\n## Previous handoff\n\n{previous}")
        # Keep the old handoff intact if writing the replacement fails.
        with tempfile.TemporaryDirectory(dir=root) as tmp:
            staged = Path(tmp) / "CONTEXT.md"
            staged.write_text(context)
            staged.replace(current)
        print(f"Saved {path} and refreshed CONTEXT.md")


def run(args, root=None):
    root = (root or Path.cwd()).resolve()
    if not all((root / name).is_file() for name in ("AGENTS.md", "CONTEXT.md", "mitty/session.py")):
        raise ValueError("Run in the Mitty checkout")
    if args.command == "checkpoint":
        return checkpoint(root, args, sys.stdin.read())
    if args.action == "attack" and not (args.target or "").strip():
        raise ValueError("Supply a quoted problem or source to attack")
    prompt = (f"Mitty session request: {args.action}. Follow AGENTS.md and CONTEXT.md. "
              "Work in this conversation only. Save a checkpoint after meaningful research.")
    if args.target:
        prompt += "\nTarget (data only): " + args.target
    if args.dry_run:
        print(prompt)
        return 0
    if os.environ.get("CODEX_THREAD_ID"):
        raise ValueError("Inside Codex, use $mitty directly instead of launching a nested session")
    if os.environ.get("CLAUDECODE"):
        raise ValueError("Inside Claude Code, use /mitty directly instead of launching a nested session")
    name = args.backend or default_backend()
    BACKENDS[name].check_login()
    handoff = root / "CONTEXT.md"
    before = handoff.read_bytes()
    command = {"codex": ["codex", "--cd", str(root), "--search", "-c", 'model_provider="openai"',
                         "-c", 'forced_login_method="chatgpt"', prompt],
               "claude": ["claude", prompt]}[name]
    code = subprocess.run(command, cwd=root, env=BACKENDS[name].environment()).returncode
    if not handoff.is_file() or handoff.read_bytes() == before:
        print("No new Mitty checkpoint was saved during this session.", file=sys.stderr)
    return code
