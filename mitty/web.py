"""Loopback web interface for the local Mitty lab."""
import hashlib
import json
import os
import sqlite3
import uuid
from contextlib import closing
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .lab import SCHEMA
from .providers import PROVIDERS
from .runner import run

MODELS = {"openai": "gpt-4.1", "anthropic": "claude-sonnet-4-6", "deepseek": "deepseek-flash"}
STATIC = Path(__file__).with_name("static")
ASSETS = {"/": ("index.html", "text/html"), "/style.css": ("style.css", "text/css"),
          "/app.js": ("app.js", "text/javascript"), "/views.js": ("views.js", "text/javascript")}
MAX_BYTES = 256 * 1024


def initial_settings(lab):
    agents = []
    if lab.is_file():
        with closing(sqlite3.connect(lab.as_uri() + "?mode=ro", uri=True)) as db:
            db.row_factory = sqlite3.Row
            agents = [dict(row) for row in db.execute("SELECT name,role,provider,model FROM agents ORDER BY id")]
    providers = {name: {"model": MODELS[name], "env": env, "ready": bool(os.environ.get(env))}
                 for name, (env, _) in PROVIDERS.items()}
    if not agents:
        provider = next((name for name, data in providers.items() if data["ready"]), "openai")
        agents.append(dict(name="Formalizer", role="formalizer", provider=provider, model=MODELS[provider]))
    return {"agents": agents, "policy": "checkpoint", "providers": providers,
            "scope": hashlib.sha256(str(lab).encode()).hexdigest()}


def run_prompt(lab, data, emit):
    prompt, agents, policy = data.get("prompt"), data.get("agents"), data.get("policy")
    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Enter a problem or instruction.")
    if policy not in ("checkpoint", "each"):
        raise ValueError("Choose a Lean checking policy.")
    if not isinstance(agents, list) or not agents:
        raise ValueError("Add an agent in Lab settings.")
    names, rows, missing = set(), [], set()
    for agent in agents:
        if not isinstance(agent, dict):
            raise ValueError("Invalid agent settings.")
        fields = [agent.get(key) for key in ("name", "provider", "model", "role")]
        if any(not isinstance(value, str) or not value.strip() for value in fields):
            raise ValueError("Fill in each agent's name, provider, model, and role.")
        name, provider, model, role = (value.strip() for value in fields)
        if name in names or provider not in PROVIDERS:
            raise ValueError("Use unique agent names and a supported provider.")
        names.add(name)
        key = PROVIDERS[provider][0]
        if not os.environ.get(key):
            missing.add(key)
        rows.append((name, provider, model, role))
    if missing:
        raise ValueError("Set " + ", ".join(sorted(missing)) +
                         " before starting the server, or select configured agents in Lab settings.")
    # Snapshot the prompt and selected roster. Existing CLI sheets and runs stay addressable.
    directory = lab.parent / ".mitty" / lab.name / "runs"
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / (uuid.uuid4().hex + ".lab")
    with closing(sqlite3.connect(path)) as db:
        db.row_factory = sqlite3.Row
        db.executescript(SCHEMA)
        with db:
            db.execute("INSERT INTO sheet VALUES (?,?)", ("Prompt", prompt.strip()))
            db.executemany("INSERT INTO agents(name,provider,model,role) VALUES (?,?,?,?)", rows)
        code = run(db, policy, emit)
        emit({"type": "done", "incomplete": bool(code)})


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, content_type, content):
        self.send_response(status)
        self.send_header("Content-Type", content_type + "; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; frame-ancestors 'none'; object-src 'none'")
        self.end_headers()
        self.wfile.write(content)

    def json_reply(self, status, data):
        self.reply(status, "application/json", json.dumps(data).encode())

    def local_request(self):
        hosts = {f"{host}:{self.server.server_port}" for host in ("localhost", "127.0.0.1")}
        host = self.headers.get("Host")
        return host in hosts and self.headers.get("Origin", "http://" + host) == "http://" + host

    def do_GET(self):
        if not self.local_request():
            return self.send_error(HTTPStatus.FORBIDDEN)
        if self.path == "/api/settings":
            try:
                return self.json_reply(200, initial_settings(self.server.lab))
            except sqlite3.Error:
                return self.json_reply(400, {"error": "Could not read the selected lab database."})
        if self.path not in ASSETS:
            return self.send_error(404)
        name, mime = ASSETS[self.path]
        self.reply(200, mime, (STATIC / name).read_bytes())

    def do_POST(self):
        if not self.local_request():
            return self.send_error(403)
        if self.path != "/api/run":
            return self.send_error(404)
        if self.headers.get_content_type() != "application/json":
            return self.send_error(415)
        started = disconnected = False

        def emit(event):
            nonlocal started, disconnected
            if disconnected:
                return
            try:
                if not started:
                    self.send_response(200)
                    self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
                    self.send_header("Cache-Control", "no-store")
                    self.end_headers()
                    started = True
                self.wfile.write(json.dumps(event).encode() + b"\n")
                self.wfile.flush()
            except (BrokenPipeError, ConnectionResetError):
                disconnected = True

        try:
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= MAX_BYTES:
                return self.json_reply(413, {"error": "Submit a prompt and settings under 256 KiB."})
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict):
                raise ValueError("Expected a JSON object.")
            run_prompt(self.server.lab, data, emit)
        except ValueError as exc:
            if started:
                emit({"type": "error", "message": str(exc)})
            else:
                self.json_reply(400, {"error": str(exc)})
        except (sqlite3.Error, OSError):
            message = "The lab could not complete or save this run."
            if started:
                emit({"type": "error", "message": message})
            else:
                self.json_reply(500, {"error": message})


def serve(lab, port):
    with ThreadingHTTPServer(("127.0.0.1", port), Handler) as server:
        server.lab = lab.resolve()
        print(f"Mitty is ready at http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
