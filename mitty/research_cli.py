"""CLI for durable research targets, solver context, verification and replay."""
import argparse
import json
import sqlite3
import subprocess
from contextlib import closing
from pathlib import Path

from . import kernel, premises, research


def configure(commands):
    p = commands.add_parser("research", help="review targets and verify research proofs")
    p.add_argument("--store", type=Path, default=Path(".mitty/research.sqlite3"))
    sub = p.add_subparsers(dest="action", required=True)
    sub.add_parser("doctor", help="check pinned Lean, Mathlib and physics dependencies")
    sub.add_parser("fingerprint").add_argument("record", type=Path)
    freeze = sub.add_parser("freeze")
    freeze.add_argument("record", type=Path)
    freeze.add_argument("review", type=Path)
    for action in ("context", "show", "verify"):
        cmd = sub.add_parser(action)
        cmd.add_argument("target")
        if action == "context":
            cmd.add_argument("fingerprint")
            cmd.add_argument("--query", default="")
            cmd.add_argument("--limit", type=int, default=8)
        if action == "verify":
            cmd.add_argument("candidate", type=Path)
    export = sub.add_parser("export", help="export accepted Lean source and all local imports")
    export.add_argument("fingerprint")
    export.add_argument("directory", type=Path)


def read(path):
    return json.loads(path.read_text())


def run(args):
    if args.action == "doctor":
        kernel.package_paths(physics=True)
        compiler = subprocess.check_output(["lean", "+" + kernel.TOOLCHAIN, "--version"], text=True).strip()
        print(json.dumps({"compiler": compiler, "packages": kernel.pinned_packages()}, indent=2))
        return
    if args.action == "fingerprint":
        print(research.proposed(read(args.record)))
        return
    args.store.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(args.store, timeout=60)) as db:
        research.initialize(db)
        if args.action == "freeze":
            print(research.freeze(db, read(args.record), read(args.review)))
            return
        if args.action == "context":
            result = premises.context(db, args.target, args.fingerprint, args.query, args.limit)
        elif args.action == "verify":
            result = research.verify(db, args.target, read(args.candidate))
        elif args.action == "show":
            pending = db.execute("SELECT record,reason FROM blocked WHERE id=?", (args.target,)).fetchone()
            if pending:
                print(json.dumps({"target": json.loads(pending[0]), "status": "formalization blocked",
                                  "reason": pending[1]}, ensure_ascii=False, indent=2))
                return
            fp, record = research.current(db, args.target)
            row = db.execute("SELECT evidence FROM declarations WHERE fingerprint=?", (fp,)).fetchone()
            review = db.execute("SELECT review FROM targets WHERE fingerprint=?", (fp,)).fetchone()[0]
            result = {"formalization": "elaborated and frozen", "review": json.loads(review), "target": record, "fingerprint": fp, "status": "verified" if row else "unsolved",
                      "evidence": json.loads(row[0]) if row else None}
        else:
            directory = args.directory
            directory.mkdir(parents=True, exist_ok=True)
            written = set()

            def export(fp):
                if fp in written:
                    return
                d = research.declaration(db, fp)
                for parent in json.loads(d["premises"]):
                    export(parent)
                record = json.loads(db.execute("SELECT record FROM targets WHERE fingerprint=?", (fp,)).fetchone()[0])
                for module, source in [research.target_module(fp, record), (d["module"], d["source"])]:
                    path = directory / (module + ".lean")
                    if path.exists() and path.read_text() != source:
                        raise ValueError(f"Different source already exists at {path}")
                    path.write_text(source)
                written.add(fp)
            export(args.fingerprint)
            result = {"exported": sorted(written)}
    print(json.dumps(result, ensure_ascii=False, indent=2))
