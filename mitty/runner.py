"""Run agents in order and persist their outputs and Lean traces."""
import json
import time
import uuid
from urllib.error import URLError

from .lean import inspect_traces
from .providers import agent_response


def run(db, policy="checkpoint", emit=None, profile="auto"):
    db.execute("CREATE TABLE IF NOT EXISTS traces(run TEXT, agent INTEGER, policy TEXT, records TEXT, PRIMARY KEY(run,agent))")
    agents = db.execute("SELECT * FROM agents ORDER BY id").fetchall()
    if not agents:
        raise ValueError("Add at least one agent before running the lab.")
    sheet = dict(db.execute("SELECT * FROM sheet").fetchone())
    sheet["profile"] = profile
    previous = []
    run_id = uuid.uuid4().hex
    print(f"Run {run_id}", flush=True)
    success = True
    for agent in agents:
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
        except (ValueError, OSError, URLError, KeyError, IndexError, TypeError) as exc:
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
        success = success and status == "draft"
    return 0 if success else 1
