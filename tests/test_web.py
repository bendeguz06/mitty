"""Exercise streaming and persistence offline, including the actual kernel."""
import io
import json
import os
import shutil
import sqlite3
import tempfile
import unittest
from contextlib import closing, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from mitty.lean import PROMPT
from mitty.providers import read_stream
from mitty.web import initial_settings, run_prompt


def sse(events):
    return io.BytesIO("".join("data: " + json.dumps(e) + "\n\n" for e in events).encode())


class StreamTest(unittest.TestCase):
    def test_chat_delta_filters_internal_fields_and_requires_stop(self):
        content = {"choices": [{"delta": {"content": "∀", "reasoning_content": "internal"}}]}
        stop = {"choices": [{"delta": {}, "finish_reason": "stop"}]}
        for provider in ("openai", "deepseek"):
            with self.subTest(provider=provider):
                received = []
                self.assertEqual(read_stream(sse([content, stop, {"usage": {"total_tokens": 3}}]),
                                             provider, received.append), ("∀", {"total_tokens": 3}, "draft"))
                self.assertEqual(received, ["∀"])
                self.assertEqual(read_stream(sse([content]), provider, received.append)[2], "partial")

    def test_anthropic_text_usage_and_partial(self):
        events = [
            {"type": "message_start", "message": {"usage": {"input_tokens": 10}}},
            {"type": "content_block_delta", "delta": {"type": "thinking_delta", "thinking": "private"}},
            {"type": "content_block_delta", "delta": {"type": "text_delta", "text": "public"}},
            {"type": "message_delta", "delta": {"stop_reason": "max_tokens"}, "usage": {"output_tokens": 4}},
            {"type": "message_stop"},
        ]
        received = []
        result = read_stream(sse(events), "anthropic", received.append)
        self.assertEqual(received, ["public"])
        self.assertEqual(result, ("public", {"input_tokens": 10, "output_tokens": 4}, "partial"))

    @unittest.skipUnless(shutil.which("lean"), "Lean required for local replay")
    def test_prompt_run_streams_before_next_agent_and_saves_checkpoint(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {"OPENAI_API_KEY": "test"}):
            lab = Path(tmp) / "workspace.lab"
            agent = initial_settings(lab)["agents"][0]
            agent.update(provider="openai", model="test")
            payload = {"prompt": "Prove Q", "agents": [agent, {**agent, "name": "Review"}], "policy": "each"}
            events = []

            def provider(a, sheet, previous, on_text):
                self.assertEqual(sheet["body"], "Prove Q")
                if a["name"] == "Review":
                    self.assertEqual(previous[0]["kernel_reports"][0]["status"], "kernel-checked")
                on_text("Lean proposal\n")
                on_text(PROMPT)
                return "Lean proposal\n" + PROMPT, {}, "draft"

            with redirect_stdout(io.StringIO()), patch("mitty.runner.agent_response", provider):
                run_prompt(lab, payload, events.append)
            self.assertEqual([e["type"] for e in events][:6],
                             ["agent-start", "text", "text", "check", "check", "agent-end"])
            self.assertIn("theorem certificate", events[3]["source"])
            record = events[5]["records"][0]
            self.assertEqual(record["hypotheses"], {"h1": "P", "h2": "P → Q"})
            self.assertEqual(record["steps"][0]["apply"], ["h2", "h1"])
            self.assertEqual(events[-1], {"type": "done", "incomplete": False})
            with closing(sqlite3.connect(next(Path(tmp).glob(".mitty/*/runs/*.lab")))) as db:
                self.assertEqual(db.execute("SELECT count(*) FROM outputs").fetchone()[0], 2)

    def test_missing_credentials_leave_no_run(self):
        with tempfile.TemporaryDirectory() as tmp, patch.dict(os.environ, {}, clear=True):
            lab = Path(tmp) / "workspace.lab"
            payload = {**initial_settings(lab), "prompt": "Test"}
            with self.assertRaisesRegex(ValueError, "OPENAI_API_KEY"):
                run_prompt(lab, payload, lambda event: None)
            self.assertEqual(list(Path(tmp).iterdir()), [])
