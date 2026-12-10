"""Scratch: elaborate every *.target.json in the given directory through research.build_target
and kernel.audit (the same path as `research freeze`, minus review/database). Not evidence.
Usage (repo root): .venv/bin/python <this> <lean dir>"""
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, ".")
from mitty import research, kernel
for f in sorted(Path(sys.argv[1]).glob("*.target.json")):
    rec = json.loads(f.read_text())
    fp = research.proposed(rec)
    with tempfile.TemporaryDirectory() as tmp:
        try:
            mod = research.build_target(Path(tmp), fp, rec)
            rep = kernel.audit(Path(tmp), mod, mod + ".goal", research.paths_for(rec["imports"]), theorem=False)
            print(f.name, fp[:12], "ELABORATES axioms=", rep["axioms"])
        except Exception as e:
            print(f.name, fp[:12], "FAILED", str(e)[:400])
