"""Run agents in order and persist their outputs and Lean traces."""
import json
import time
import uuid

from .budget import estimate
from .lean import inspect_traces
from .providers import agent_response, PROVIDERS, sheet_prompt


def run(db, policy="checkpoint", emit=None, profile="auto", ceiling=None):
    db.execute("CREATE TABLE IF NOT EXISTS traces(run TEXT, agent INTEGER, policy TEXT, records TEXT, PRIMARY KEY(run,agent))")
    agents = db.execute("SELECT * FROM agents ORDER BY id").fetchall()
    if not agents:
        raise ValueError("Add at least one agent before running the lab.")
    sheet = dict(db.execute("SELECT * FROM sheet").fetchone())
    sheet["profile"] = profile
    previous = []
    run_id = uuid.uuid4().hex
    print(f"Run {run_id}", flush=True)
    if any(a["provider"] not in PROVIDERS for a in agents):
        raise ValueError("This sheet contains an unsupported provider")
    spent = 0
    for agent in agents:
        if ceiling is not None:
            need = estimate(sheet_prompt(agent, sheet, previous), None, False)
            print(f"Sheet usage {spent}/{ceiling}, estimated next turn {need}", flush=True)
            if spent + need > ceiling:
                print("Stopping before the next agent to preserve the token allowance.")
                return 1
        start = time.monotonic()
        chunks = []

        def publish(kind, **values):
            if emit:
                emit({"type": kind, "agent": agent["name"], "role": agent["role"], **values})

        def on_text(text):
            chunks.append(text)
            publish("text", text=text)

        publish("agent-start", run=run_id)
        try:
            body, usage, status = agent_response(agent, sheet, previous, on_text if emit else None)
        except (ValueError, OSError, KeyError, IndexError, TypeError) as exc:
            if chunks:
                body, usage, status = "".join(chunks), {}, "partial"
            else:
                body, usage, status = str(exc), {}, "failed"
        def checkpoint(data):
            publish("check", **data)

        records = inspect_traces(body, policy, checkpoint if emit else None) if status == "draft" else []
        elapsed = time.monotonic() - start
        with db:
            db.execute("INSERT INTO traces VALUES (?,?,?,?)", (run_id, agent["id"], policy, json.dumps(records)))
            db.execute("INSERT INTO outputs VALUES (?, ?, ?, ?, ?, ?)",
                       (run_id, agent["id"], status, body, elapsed, json.dumps(usage)))
        publish("agent-end", body=body, status=status, records=records, seconds=elapsed)
        previous.append({"agent": agent["name"], "role": agent["role"], "status": status, "output": body, "kernel_reports": records})
        print(f'\n{agent["name"]} [{status}]\n{body}', flush=True)
        print("Lean trace:", json.dumps(records, ensure_ascii=False) if records else "no submitted certificate")
        if status != "draft":
            return 1
        if ceiling is not None:
            spent += usage["input_tokens"] + usage["output_tokens"]
            print(f"Sheet usage {spent}/{ceiling}", flush=True)
    return 0
