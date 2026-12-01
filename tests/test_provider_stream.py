"""Exercise provider streaming offline."""
import io
import json
import unittest

from mitty.providers import read_stream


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
