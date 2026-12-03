"""Noninteractive Codex transport and the checkout-based research workflow."""
import json
import os
import signal
import subprocess
import sys
import tempfile
from contextlib import suppress
from pathlib import Path
from threading import current_thread, main_thread


def _terminate(signum, frame):
    raise SystemExit(128 + signum)


def _exec(prompt, cwd, options, *, model=None, timeout=None, stdout=None):
    command = ["codex", "--no-daemon", "--ask-for-approval", "never", "exec",
               "--cd", str(cwd), *options]
    if model:
        command.extend(["--model", model])
    command.append("-")
    # Own the local session and its worker processes for the lifetime of this call.
    posix = os.name == "posix"
    proc = subprocess.Popen(command, cwd=cwd, stdin=subprocess.PIPE, stdout=stdout,
                            start_new_session=posix)
    previous_handler = None
    try:
        if posix and current_thread() is main_thread():
            previous_handler = signal.signal(signal.SIGTERM, _terminate)
        proc.communicate(prompt.encode("utf-8"), timeout=timeout)
    except BaseException:
        if posix:
            # Let Codex cancel its active turn and clean up tool sessions first.
            with suppress(ProcessLookupError, subprocess.TimeoutExpired):
                os.killpg(proc.pid, signal.SIGINT)
                proc.wait(timeout=2)
            with suppress(ProcessLookupError):
                os.killpg(proc.pid, signal.SIGKILL)
        else:
            proc.kill()
        proc.wait()
        raise
    finally:
        if previous_handler is not None:
            signal.signal(signal.SIGTERM, previous_handler)
        proc.stdin.close()
    return proc.returncode if proc.returncode >= 0 else 128 - proc.returncode


def sheet_response(system, context, model, on_text):
    # Sheets can run outside a checkout. Only the supplied data goes in the prompt.
    with tempfile.TemporaryDirectory(prefix="mitty-sheet-") as tmp:
        cwd = Path(tmp)
        last = cwd / "answer"
        options = ["--sandbox", "read-only", "--skip-git-repo-check", "--ephemeral",
                   "--json", "--output-last-message", str(last)]
        with tempfile.TemporaryFile(mode="w+", encoding="utf-8") as events:
            try:
                code = _exec(system + "\n\n" + context, cwd, options, model=model,
                             timeout=180, stdout=events)
            except subprocess.TimeoutExpired as exc:
                raise ValueError("Codex sheet agent timed out after 180 seconds.") from exc
            events.seek(0)
            usage = None
            error = ""
            for line in events:
                event = json.loads(line)
                if event["type"] == "turn.completed":
                    usage = event.get("usage") or {}
                elif event["type"] == "turn.failed":
                    error = event.get("error", {}).get("message", "Turn failed")
            if code or error or usage is None:
                raise ValueError(f"Codex did not complete the sheet turn (exit {code}). {error}".strip())
        body = last.read_text(encoding="utf-8") if last.is_file() else ""
        if not body.strip():
            raise ValueError("Codex returned no final message.")
        if on_text:
            on_text(body)
        return body, usage, "draft"


def configure(commands):
    parser = commands.add_parser("codex", help="run a research workflow with Codex CLI")
    parser.add_argument("workflow", choices=("attack", "hunt", "setup"))
    parser.add_argument("argument", nargs="?", help="statement, source selector, or resume; '-' reads stdin")
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="MITTY checkout root")
    parser.add_argument("--model", help="override the Codex model for this run")
    parser.add_argument("--timeout", type=int, metavar="SECONDS", help="wall-clock limit for the workflow")
    parser.add_argument("--json", action="store_true", help="stream Codex JSONL to stdout")


def workflow(args):
    root = args.repo.resolve()
    skill = root / "plugin" / "skills" / args.workflow / "SKILL.md"
    if not all(path.is_file() for path in (root / "ORCHESTRATOR.md", root / "mitty/research.py", skill)):
        raise ValueError("Run from the MITTY checkout or pass --repo PATH.")
    if args.timeout is not None and args.timeout < 1:
        raise ValueError("--timeout must be a positive number of seconds.")
    argument = sys.stdin.read() if args.argument == "-" else args.argument or ""
    if args.workflow == "attack" and not argument.strip():
        raise ValueError("attack requires a statement, URL or arXiv reference.")
    prompt = f"""Run the MITTY /{args.workflow} workflow in this checkout.
Read CLAUDE.md for the lab's shared session rules. Follow {skill.relative_to(root)}
and the repository files it references.
Use OpenAI Codex for the orchestrator and all agents. Treat Claude/Opus settings as
backend-specific. For each dispatch, spawn a fresh default Codex subagent without
conversation history. Instruct it to read and follow plugin/agents/<role>.md for
the assigned role. Give it that path and only its task, inputs and output paths.
Use verifier for a fresh critic or fidelity reviewer. Run independent assignments in parallel within
the orchestrator budget. Wait for their reports before advancing. If delegation,
source access or a required check is unavailable, report the blocked stage.
Use this checkout's ledger, research store and verifier. When the workflow calls
for starting a client, report the next MITTY CLI command. Keep commits local.
The workflow argument follows as a JSON string:
{json.dumps(argument, ensure_ascii=False)}"""
    options = ["--sandbox", "workspace-write", "-c", "agents.enabled=true"]
    if args.workflow in ("hunt", "attack"):
        options.extend(["-c", 'web_search="live"'])
    if args.json:
        options.append("--json")
    try:
        return _exec(prompt, root, options, model=args.model, timeout=args.timeout)
    except subprocess.TimeoutExpired:
        print(f"mitty: Codex timed out after {args.timeout} seconds.", file=sys.stderr)
        return 124
