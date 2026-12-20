#!/usr/bin/env python3
"""One tiny live worker turn through Mitty's exact transport. It spends a little of your subscription.

    python3 scripts/worker_smoke.py                       # Codex, default model, medium effort
    python3 scripts/worker_smoke.py --backend claude      # Claude Code
    python3 scripts/worker_smoke.py --effort xhigh        # check a reviewer override from mitty/models.json
    python3 scripts/worker_smoke.py --model MODEL --web   # also exercise live search

Nothing is written to the ledger or the research database.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from mitty.providers import BACKENDS, default_backend  # noqa: E402

SCHEMA = {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"],
          "additionalProperties": False}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--backend", choices=tuple(BACKENDS), default=default_backend())
    parser.add_argument("--model", help="model override, as in mitty/models.json overrides")
    parser.add_argument("--effort", default="medium", help="reasoning effort (default medium)")
    parser.add_argument("--web", action="store_true", help="enable live web search for this turn")
    args = parser.parse_args(argv)
    backend = BACKENDS[args.backend]
    backend.check_login()
    reply = backend.execute('Reply with {"answer":"OK"}. Do not search unless asked.', schema=SCHEMA,
                            model=args.model, effort=args.effort, web=args.web, timeout=120)
    if reply.error or not reply.usage:
        print("Smoke turn failed: " + (reply.error or "no usage reported"), file=sys.stderr)
        return 1
    total = reply.usage["input_tokens"] + reply.usage["output_tokens"]
    print(json.dumps({"answer": json.loads(reply.text), "usage": reply.usage, "total": total,
                      "searched": reply.searched}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
