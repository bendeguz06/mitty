#!/usr/bin/env python3
"""Restore the central research store (.mitty/research.sqlite3) from a committed SQL dump.

Usage (from the repo root):
  .venv/bin/python scripts/restore_research_store.py backups/research-store-YYYY-MM-DD.sql.{gz,xz} [--store PATH]

Refuses to overwrite an existing store. Move it aside first if you really mean to replace it.
"""
import argparse, gzip, lzma, sqlite3, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    p = argparse.ArgumentParser()
    p.add_argument("dump")
    p.add_argument("--store", default=str(ROOT / ".mitty" / "research.sqlite3"))
    a = p.parse_args()
    store = Path(a.store)
    if store.exists():
        sys.exit(f"refusing to overwrite existing store {store}")
    store.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(store)
    opener = lzma.open if a.dump.endswith(".xz") else gzip.open
    db.executescript(opener(a.dump).read().decode())
    db.commit()
    ok = db.execute("pragma integrity_check").fetchone()[0]
    counts = {n: db.execute(f'select count(*) from "{n}"').fetchone()[0]
              for (n,) in db.execute("select name from sqlite_master where type='table'")}
    print(f"restored {store}: integrity {ok}; rows {counts}")

if __name__ == "__main__":
    main()
