"""Build local manuscript bundles without running solver-provided scripts."""
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
from pathlib import Path


def compile_tex(source):
    if not shutil.which("pdflatex"):
        raise ValueError("Install pdflatex and retry. The manuscript is saved.")
    with tempfile.TemporaryDirectory(prefix="mitty-paper-") as tmp:
        directory = Path(tmp)
        (directory / "writeup.tex").write_text(source)
        env = {"PATH": os.environ["PATH"], "HOME": tmp, "openin_any": "p", "openout_any": "p",
               "TEXMFOUTPUT": tmp, "TEXMFVAR": tmp, "SOURCE_DATE_EPOCH": str(int(time.time()) // 86400 * 86400)}
        for _ in range(2):
            result = subprocess.run(["pdflatex", "-no-shell-escape", "-halt-on-error",
                                     "-interaction=nonstopmode", "writeup.tex"],
                                    cwd=tmp, env=env, capture_output=True, timeout=40)
            log = result.stdout.decode(errors="replace")
            if result.returncode:
                raise ValueError("LaTeX compilation failed: " + log[-800:])
        if re.search("undefined (references|citations)|Citation .* undefined|Reference .* undefined", log):
            raise ValueError("Undefined citation or cross-reference in manuscript")
        return (directory / "writeup.pdf").read_bytes()


def package(problem, status, source=None, pdf=None):
    source = source or (problem / "writeup.tex").read_text()
    pdf = pdf or compile_tex(source)
    base = problem.parents[1] / ".mitty" / "publications" / problem.name
    base.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=base) as tmp:
        target = Path(tmp)
        (target / "writeup.tex").write_text(source)
        (target / "writeup.pdf").write_bytes(pdf)
        for pattern in ("statement.md", "verification*.md", "lit_check.md", "novelty_check.md",
                        "verification*/*.py", "attempts/*.md", "compute/**/*.py", "compute/**/*.md",
                        "compute/**/*.json", "compute/**/*.out",
                        "workers/*.json", "lean/workers/*.json"):
            for path in problem.glob(pattern):
                if (path.is_file() and path.stat().st_size <= 5_000_000 and not path.is_symlink()
                        and path.resolve().is_relative_to(problem.resolve())):
                    dest = target / path.relative_to(problem)
                    dest.parent.mkdir(exist_ok=True, parents=True)
                    shutil.copyfile(path, dest)
        replay = ""
        if (target / "compute/identities.json").exists():
            shutil.copyfile(Path(__file__).with_name("identities.py"), target / "identities.py")
            replay = "Replay the exact identities with `python3 identities.py compute/identities.json`.\n"
        if (target / "workers/local.json").is_file():
            report = json.loads((target / "workers/local.json").read_text())
            replay_dir = target / "replay"
            replay_dir.mkdir()
            (replay_dir / "__init__.py").touch()
            for name in ("algebra.py", "identities.py"):
                shutil.copyfile(Path(__file__).with_name(name), replay_dir / name)
            (replay_dir / "goals.json").write_text(json.dumps([item["goal"] for item in report["checks"]]))
            replay += ("Replay the conditional algebra with SymPy 1.14.0 on Linux or macOS using "
                       "`python3 -m replay.algebra < replay/goals.json`. Compare with workers/local.json. "
                       "Check all encodings and domain assumptions against the source.\n")
        (target / "REPRODUCE.md").write_text(
            f"# {problem.name}\n\nLedger status at packaging time is {status}. "
            "This is a local research draft. Check all proofs and citations before submission.\n\n"
            "Run `pdflatex -no-shell-escape -halt-on-error writeup.tex` twice. "
            "See statement.md and the verification reports for scope and assumptions. "
            "Where present, compute/report.md describes the original experiments and any external inputs.\n"
            + replay)
        manifest = {str(p.relative_to(target)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(target.rglob("*")) if p.is_file()}
        data = json.dumps(manifest, indent=2)
        (target / "sha256.json").write_text(data)
        output = base / hashlib.sha256(data.encode()).hexdigest()[:16]
        if not output.exists():
            target.rename(output)
        elif any(not (output / key).is_file() or hashlib.sha256((output / key).read_bytes()).hexdigest() != value
                 for key, value in manifest.items()):
            raise ValueError(f"Existing publication package has been modified: {output}")
    print(f"Publication package: {output}")
    return output
