"""Problem-sheet intake and persistent lab initialization."""
import sqlite3
import subprocess
from contextlib import closing

SCHEMA = """
CREATE TABLE sheet(name TEXT NOT NULL, body TEXT NOT NULL);
CREATE TABLE agents(id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE,
                    provider TEXT NOT NULL, model TEXT NOT NULL, role TEXT NOT NULL);
CREATE TABLE outputs(run TEXT NOT NULL, agent INTEGER NOT NULL REFERENCES agents(id),
                     status TEXT NOT NULL, body TEXT NOT NULL, seconds REAL NOT NULL,
                     usage TEXT NOT NULL, PRIMARY KEY(run, agent));
"""


def sheet_text(path):
    if path.suffix.lower() == ".pdf":
        result = subprocess.run(["pdftotext", "-layout", str(path.resolve()), "-"],
                                capture_output=True, check=True, timeout=60)
        body = result.stdout.decode("utf-8")
    elif path.suffix.lower() in {".txt", ".md", ".tex"}:
        body = path.read_text(encoding="utf-8")
    else:
        raise ValueError("Supply a UTF-8 .txt, .md, .tex, or text-based PDF sheet.")
    if not body.strip():
        raise ValueError("No text extracted. Supply a transcription for a scanned sheet.")
    return body


def create_lab(path, source):
    body = sheet_text(source)
    # Reserve a new file so initialization cannot replace an existing lab.
    with path.open("xb"):
        pass
    try:
        with closing(sqlite3.connect(path)) as db:
            db.executescript(SCHEMA)
            with db:
                db.execute("INSERT INTO sheet VALUES (?, ?)", (source.name, body))
    except Exception:
        path.unlink()
        raise
    print(f"Created {path} from {source.name}")
