"""One isolated, metered Codex CLI turn. No fallback credentials or providers."""
import json
import os
import re
import signal
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

# The CLI interface tests/test_codex_cli_contract.py and scripts/worker_smoke.py were checked against.
TESTED_VERSION = "0.177.1"
DISABLED = ("shell_tool", "multi_agent", "apps", "hooks", "browser_use",
            "image_generation", "computer_use", "multi_agent_v2")
ENABLED = ("skip_host_skill_discovery",)
# How both tools word a used-up subscription. Matched only against a failed turn's error, never an answer.
LIMIT = re.compile(r"hit your .*limit|usage limit|quota exceeded|out of (extra |usage )?(credits|usage)", re.I)
NOTHING = dict.fromkeys(("input_tokens", "output_tokens", "cached_input_tokens", "reasoning_output_tokens"), 0)


@dataclass
class Result:
    text: str
    usage: dict | None
    error: str = ""
    searched: bool = False
    thread: str | None = None
    limited: bool = False


def environment():
    return {k: v for k, v in os.environ.items()
            if not k.startswith(("OPENAI_", "CODEX_API_", "CODEX_THREAD_", "AZURE_OPENAI_"))}


def installed_version():
    try:
        proc = subprocess.run(["codex", "--version"], env=environment(), capture_output=True,
                              text=True, timeout=15)
    except (OSError, subprocess.SubprocessError):
        return None
    match = re.search(r"\b(\d+\.\d+\.\d+)\b", proc.stdout) if not proc.returncode else None
    return match.group(1) if match else None


def check_version():
    version = installed_version()
    if version != TESTED_VERSION:
        print(f"Warning: Codex CLI {version or 'version unknown'} differs from the tested {TESTED_VERSION}. "
              "Run pytest tests/test_codex_cli_contract.py before live work.", file=sys.stderr, flush=True)
    return version


def check_login():
    proc = subprocess.run(["codex", "login", "status"], env=environment(), capture_output=True,
                          text=True, timeout=15)
    if proc.returncode or not re.search(r"Logged in using ChatGPT\b", proc.stdout + proc.stderr, re.I):
        raise ValueError("Sign in to Codex with ChatGPT using codex login. API keys are disabled.")
    check_version()


def usage_counts(raw):
    if not isinstance(raw, dict):
        return None
    counts = {key: raw.get(key, 0) for key in
              ("input_tokens", "output_tokens", "cached_input_tokens", "reasoning_output_tokens")}
    if not {"input_tokens", "output_tokens"} <= raw.keys() or any(
            type(n) is not int or n < 0 for n in counts.values()):
        return None
    if (counts["cached_input_tokens"] > counts["input_tokens"]
            or counts["reasoning_output_tokens"] > counts["output_tokens"]
            or not counts["input_tokens"]):
        return None
    return counts


def parse_events(events, text, error=""):
    usage = None
    searched = worked = False
    thread = None
    for line in events.splitlines():
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except ValueError:
            return Result("", None, "Malformed Codex telemetry")
        if not isinstance(event, dict):
            return Result("", None, "Invalid Codex event")
        kind = event.get("type")
        if kind == "thread.started" and re.fullmatch(r"[0-9a-fA-F-]{36}", str(event.get("thread_id"))):
            thread = event["thread_id"]
        if kind == "turn.completed":
            if usage is not None:
                return Result("", None, "Unexpected additional Codex turn")
            usage = usage_counts(event.get("usage"))
            if usage is None:
                return Result("", None, "Invalid Codex usage")
        elif kind == "turn.failed":
            failure = event.get("error", "Turn failed")
            error = str(failure.get("message", failure) if isinstance(failure, dict) else failure)[:500]
        elif str(kind).startswith("item.") and isinstance(event.get("item"), dict):
            item = event["item"]
            worked = worked or item.get("type") != "error"  # warnings arrive as items too
            if kind != "item.completed":
                continue
            if item.get("type") == "web_search" and item.get("status", "completed") == "completed":
                searched = True
    limited = bool(LIMIT.search(error))
    if limited and not worked:
        usage = usage or NOTHING  # refused before it started
    if not usage or not text.strip():
        error = error or "Missing usage or final answer"
    return Result(text, usage, error, searched, thread, limited)


def build_command(tmp, *, schema=None, model=None, effort="medium", web=False, persistent=False, thread=None):
    """The exact argument list for one turn, without the trailing stdin marker."""
    last = Path(tmp) / "answer"
    command = ["codex", "--ask-for-approval", "never", "exec", "--ignore-user-config",
               "--skip-git-repo-check", "--json", "--sandbox", "read-only",
               "--output-last-message", str(last), "-c", 'model_provider="openai"',
               "-c", 'forced_login_method="chatgpt"', "-c", "project_doc_max_bytes=0",
               "-c", "model_reasoning_effort=" + json.dumps(effort),
               "-c", 'web_search="live"' if web else 'web_search="disabled"']
    for feature in DISABLED:
        command.extend(["--disable", feature])
    for feature in ENABLED:
        command.extend(["--enable", feature])
    if not persistent:
        command.append("--ephemeral")
    if model:
        command.extend(["--model", model])
    if schema:
        path = Path(tmp) / "schema.json"
        path.write_text(json.dumps(schema))
        command.extend(["--output-schema", str(path)])
    if thread:
        if not persistent or not re.fullmatch(r"[0-9a-fA-F-]{36}", thread):
            raise ValueError("Expected an explicit solver thread ID")
        command.extend(["--cd", str(tmp), "resume", thread])
    return command


def communicate(command, prompt, cwd, env, timeout):
    """Run one worker in its own process group and kill the whole group on a timeout or interrupt."""
    proc = subprocess.Popen(command, cwd=cwd, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, start_new_session=True)
    try:
        out, err = proc.communicate(prompt.encode(), timeout=timeout)
    except BaseException:
        if proc.poll() is None:
            if os.name == "posix":
                os.killpg(proc.pid, signal.SIGKILL)
            else:
                proc.kill()
        proc.wait()
        raise
    return out, err, proc.returncode


def execute(prompt, *, schema=None, model=None, effort="medium", web=False, timeout=300, persistent=False, thread=None):
    with tempfile.TemporaryDirectory(prefix="mitty-") as tmp:
        last = Path(tmp) / "answer"
        command = build_command(tmp, schema=schema, model=model, effort=effort, web=web,
                                persistent=persistent, thread=thread)
        out, err, code = communicate([*command, "-"], prompt, tmp, environment(), timeout)
        error = (f"Codex exit {code}: " + err.decode(errors="replace")[-500:]) if code else ""
        return parse_events(out, last.read_text() if last.is_file() else "", error)
