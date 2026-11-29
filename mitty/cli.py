"""Create and run a local Mitty problem-sheet lab."""
import argparse
import json
import sqlite3
import subprocess
import sys
from contextlib import closing
from pathlib import Path

from .lab import create_lab
from .providers import PROVIDERS
from .runner import run


def dispatch():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lab", type=Path, default=Path("mitty.lab"), help="local lab database")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("init").add_argument("sheet", type=Path)
    add = commands.add_parser("add-agent")
    add.add_argument("name")
    add.add_argument("--provider", required=True, choices=PROVIDERS)
    add.add_argument("--model", required=True)
    add.add_argument("--role", required=True, help="formalizer, reviewer, retriever, or a custom purpose")
    web = commands.add_parser("web", help="open the local prompt interface")
    web.add_argument("--port", type=int, default=8765)
    commands.add_parser("show")
    commands.add_parser("run").add_argument("--checks", choices=["checkpoint", "each"], default="checkpoint")
    commands.add_parser("trace").add_argument("run_id")
    results = commands.add_parser("results")
    results.add_argument("run_id")
    args = parser.parse_args()
    if args.command == "web":
        from .web import serve
        return serve(args.lab, args.port)
    if args.command == "init":
        return create_lab(args.lab, args.sheet)
    with closing(sqlite3.connect(args.lab.resolve().as_uri() + "?mode=rw", uri=True)) as db:
        db.row_factory = sqlite3.Row
        if args.command == "add-agent":
            fields = (args.name, args.provider, args.model, args.role)
            if any(not field.strip() for field in fields):
                raise ValueError("Agent settings must contain text.")
            with db:
                db.execute("INSERT INTO agents(name,provider,model,role) VALUES (?,?,?,?)", fields)
            print(f"Added {args.name} to {args.lab}")
        elif args.command == "run":
            return run(db, args.checks)
        elif args.command == "trace":
            if not db.execute("SELECT 1 FROM sqlite_master WHERE name='traces'").fetchone():
                raise ValueError("No traces recorded yet.")
            rows = db.execute("SELECT name,policy,records FROM traces JOIN agents ON agent=id WHERE run=? ORDER BY id", (args.run_id,)).fetchall()
            if not rows:
                raise ValueError("No trace for this run.")
            for name, policy, records in rows:
                print(name, policy, json.dumps(json.loads(records), indent=2, ensure_ascii=False))
        elif args.command == "results":
            rows = db.execute("SELECT name, status, body, seconds, usage FROM outputs JOIN agents "
                              "ON agent=id WHERE run=? ORDER BY id", (args.run_id,)).fetchall()
            if not rows:
                raise ValueError("No results for this run.")
            print(json.dumps([dict(row) for row in rows], ensure_ascii=False, indent=2))
        else:
            print("Sheet:", db.execute("SELECT name FROM sheet").fetchone()[0])
            for row in db.execute("SELECT name,provider,model,role FROM agents ORDER BY id"):
                print(" | ".join(row))
            for row in db.execute("SELECT DISTINCT run FROM outputs"):
                print("Run:", row[0])


def main():
    try:
        return dispatch()
    except (ValueError, OSError, sqlite3.Error, subprocess.SubprocessError) as error:
        print(f"mitty: {error}", file=sys.stderr)
        return 1
