"""One isolated, metered Claude Code turn on a claude.ai subscription. The same contract as codex.py."""
import json
import os
import subprocess
import tempfile

from .codex import LIMIT, NOTHING, Result, communicate, usage_counts

WEB = "WebSearch,WebFetch"


def environment():
    """Drop API keys, other providers and the parent session. Keep a custom login directory."""
    return {k: v for k, v in os.environ.items()
            if k == "CLAUDE_CONFIG_DIR" or not k.startswith(("ANTHROPIC_", "CLAUDE"))}


def check_login():
    proc = subprocess.run(["claude", "auth", "status"], env=environment(), capture_output=True,
                          text=True, timeout=15)
    try:
        status = json.loads(proc.stdout)
    except ValueError:
        status = {}
    if proc.returncode or not status.get("loggedIn") or status.get("authMethod") != "claude.ai":
        raise ValueError("Sign in to Claude Code with your Claude subscription using claude auth login. "
                         "API keys are disabled.")


def parse_events(events, error=""):
    """Read the single result event. modelUsage also counts the helper model behind web search."""
    final = None
    for line in events.splitlines():
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except ValueError:
            return Result("", None, "Malformed Claude telemetry")
        if isinstance(event, dict) and event.get("type") == "result":
            if final is not None:
                return Result("", None, "Unexpected additional Claude turn")
            final = event
    if final is None:
        return Result("", None, error or "Missing usage or final answer")
    models = list((final.get("modelUsage") or {}).values())
    try:
        cached = sum(m["cacheReadInputTokens"] for m in models)
        usage = usage_counts({
            "input_tokens": cached + sum(m["inputTokens"] + m["cacheCreationInputTokens"] for m in models),
            "cached_input_tokens": cached,
            "output_tokens": sum(m["outputTokens"] for m in models),
            "reasoning_output_tokens": sum(m.get("thinkingTokens", 0) for m in models)})
        searched = sum(m.get("webSearchRequests", 0) for m in models) > 0
    except (KeyError, TypeError):
        return Result("", None, "Invalid Claude usage")
    text = final.get("result") or ""
    if final.get("is_error") or final.get("subtype") != "success":
        error = (str(text) or error or f"Claude turn ended with {final.get('subtype')}")[:500]
    limited = bool(error) and (final.get("api_error_status") == 429 or bool(LIMIT.search(error)))
    if limited and not usage:
        usage = NOTHING  # refused before it started
    if not usage or not text.strip():
        error = error or "Missing usage or final answer"
    return Result(text, usage, error, searched, limited=limited)


def build_command(*, schema=None, model=None, effort="medium", web=False):
    """The exact argument list for one turn. The prompt goes to stdin."""
    tools = WEB if web else ""
    command = ["claude", "--print", "--output-format", "stream-json", "--verbose", "--safe-mode", "--restricted",
               "--strict-mcp-config", "--disable-slash-commands", "--no-session-persistence",
               "--system-prompt", "You are a mathematics research worker.", "--effort", effort, "--tools", tools]
    if web:
        command.extend(["--allowedTools", tools])
    if model:
        command.extend(["--model", model])
    if schema:
        command.extend(["--json-schema", json.dumps(schema)])
    return command


def execute(prompt, *, schema=None, model=None, effort="medium", web=False, timeout=300, persistent=False, thread=None):
    """Every turn is fresh. `persistent` and `thread` exist for the Codex signature; callers resend context instead."""
    if thread:
        raise ValueError("Claude workers do not resume threads")
    with tempfile.TemporaryDirectory(prefix="mitty-") as tmp:
        out, err, code = communicate(build_command(schema=schema, model=model, effort=effort, web=web),
                                     prompt, tmp, environment(), timeout)
    return parse_events(out, f"Claude exit {code}: " + err.decode(errors="replace")[-500:] if code else "")
