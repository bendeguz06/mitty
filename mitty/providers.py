"""Worker backends, sheet workers and a decoder for historical SSE captures."""
import argparse
import json
import shutil

from . import claude, codex
from .agents import system_prompt

BACKENDS = {"codex": codex, "claude": claude}
PROVIDERS = {"openai": codex, "anthropic": claude}


def default_backend():
    """Codex, unless only Claude Code is installed."""
    return "claude" if shutil.which("claude") and not shutil.which("codex") else "codex"


def order(value):
    """Check a comma-separated list of backends. Later ones take over when an earlier one hits its limit."""
    names = value.split(",")
    if not set(names) <= set(BACKENDS) or len(set(names)) < len(names):
        raise argparse.ArgumentTypeError(f"Choose from {', '.join(BACKENDS)}, each at most once")
    return value


def read_stream(response, provider, on_text):
    """Consume public text deltas only. Require an explicit provider stop event."""
    chunks, usage = [], {}
    finished = truncated = False
    data = []
    for raw in response:
        line = raw.decode("utf-8").rstrip("\r\n")
        if line.startswith("data:"):
            data.append(line[5:].lstrip())
        if line or not data:
            continue
        payload = "\n".join(data)
        data.clear()
        if payload == "[DONE]":
            break
        event = json.loads(payload)
        if event.get("error"):
            raise ValueError(f"{provider} reported an error while streaming.")
        text = None
        if provider == "anthropic":
            kind = event["type"]
            delta = event.get("delta", {})
            if kind == "content_block_delta" and delta.get("type") == "text_delta":
                text = delta["text"]
            if kind == "message_start":
                usage.update(event["message"].get("usage", {}))
            if kind == "message_delta":
                usage.update(event.get("usage", {}))
                truncated = delta.get("stop_reason") == "max_tokens"
            finished = finished or kind == "message_stop"
        else:
            usage.update(event.get("usage") or {})
            for choice in event.get("choices", []):
                text = choice.get("delta", {}).get("content")
                reason = choice.get("finish_reason")
                if reason:
                    finished = True
                    truncated = reason != "stop"
        if text:
            chunks.append(text)
            on_text(text)
    body = "".join(chunks)
    if not body.strip():
        raise ValueError(f"{provider} returned no public text.")
    return body, usage, "draft" if finished and not truncated else "partial"


def sheet_prompt(agent, sheet, previous):
    context = json.dumps({"sheet": sheet, "previous_agents": previous}, ensure_ascii=False)
    return system_prompt(agent["role"], sheet.get("profile", "auto")) + "\n" + context


def agent_response(agent, sheet, previous, on_text=None):
    if agent["provider"] not in PROVIDERS:
        raise ValueError("Use openai (Codex) or anthropic (Claude Code).")
    backend = PROVIDERS[agent["provider"]]
    backend.check_login()
    result = backend.execute(sheet_prompt(agent, sheet, previous), model=agent["model"])
    if result.error or not result.usage:
        raise ValueError(result.error or "No usage reported")
    if on_text:
        on_text(result.text)
    return result.text, result.usage, "draft"
