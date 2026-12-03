"""Provider requests and response normalization for lab agents."""
import json
import os
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from .agents import system_prompt
from .codex import sheet_response

PROVIDERS = {
    "openai": ("OPENAI_API_KEY", "https://api.openai.com/v1/chat/completions"),
    "anthropic": ("ANTHROPIC_API_KEY", "https://api.anthropic.com/v1/messages"),
    "deepseek": ("DEEPSEEK_API_KEY", "https://api.deepseek.com/chat/completions"),
}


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


def agent_response(agent, sheet, previous, on_text=None):
    provider = agent["provider"]
    system = system_prompt(agent["role"], sheet.get("profile", "auto"))
    context = json.dumps({"sheet": sheet, "previous_agents": previous}, ensure_ascii=False)
    if provider == "codex":
        model = None if agent["model"] == "default" else agent["model"]
        return sheet_response(system, context, model, on_text)
    key_name, endpoint = PROVIDERS[provider]
    key = os.environ.get(key_name)
    if not key:
        raise ValueError(f"Set {key_name} to run this agent.")
    messages = [{"role": "user", "content": context}]
    payload = {"model": agent["model"], "messages": messages}
    headers = {"Content-Type": "application/json"}
    if provider == "anthropic":
        headers.update({"x-api-key": key, "anthropic-version": "2023-06-01"})
        payload.update({"system": system, "max_tokens": 8192})
    else:
        headers["Authorization"] = f"Bearer {key}"
        messages.insert(0, {"role": "system", "content": system})
    if on_text is not None:
        payload["stream"] = True
        if provider != "anthropic":
            payload["stream_options"] = {"include_usage": True}
    request = Request(endpoint, data=json.dumps(payload).encode(), headers=headers)
    try:
        with urlopen(request, timeout=180) as response:
            if on_text is not None:
                return read_stream(response, provider, on_text)
            result = json.load(response)
    except HTTPError as exc:
        raise ValueError(f"{provider} returned HTTP {exc.code}: {exc.reason}") from exc
    if provider == "anthropic":
        content = "\n".join(block["text"] for block in result["content"] if block["type"] == "text")
        truncated = result.get("stop_reason") == "max_tokens"
    else:
        choice = result["choices"][0]
        content = choice["message"]["content"]
        truncated = choice.get("finish_reason") == "length"
    if not isinstance(content, str) or not content.strip():
        raise ValueError(f"{provider} returned no text.")
    return content, result.get("usage", {}), "partial" if truncated else "draft"
