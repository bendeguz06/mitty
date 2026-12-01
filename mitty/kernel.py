"""Build reusable modules in a fresh directory with a pinned Lean environment."""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from .lean import TOOLCHAIN

PROJECT = Path(__file__).resolve().parents[1] / "formalizations/analysis"
LOCK = Path(__file__).with_name("research-manifest.json")
ALLOW_AXIOMS = {"propext", "Quot.sound", "Classical.choice"}
IDENT = r"[A-Za-z_][A-Za-z0-9_']*"
QUALIFIED = rf"{IDENT}(?:\.{IDENT})*"


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False,
                                     separators=(",", ":")).encode()).hexdigest()


def environment():
    return {"toolchain": TOOLCHAIN, "manifest_sha256": hashlib.sha256(LOCK.read_bytes()).hexdigest(),
            "axioms_allowed": sorted(ALLOW_AXIOMS)}


def package_paths():
    packages = Path(os.environ.get("MITTY_PACKAGES", PROJECT / ".lake/packages")).resolve()
    paths = []
    for package in json.loads(LOCK.read_text())["packages"]:
        repo = packages / package["name"]
        if not (repo / ".git").exists():
            raise ValueError(f"Missing pinned package {package['name']}. Build formalizations/analysis first.")
        actual = subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip()
        if actual != package["rev"]:
            raise ValueError(f"Revision mismatch for {package['name']}")
        paths.append(repo / ".lake/build/lib/lean")
    return paths


def lean(directory, module, source, paths=(), compile_module=False):
    filename = directory / (module + ".lean")
    filename.write_text(source)
    # Set the search path explicitly. No ambient project or solver-generated oleans.
    env = {**os.environ, "LEAN_PATH": os.pathsep.join(map(str, [directory, *paths]))}
    cmd = ["lean", "+" + TOOLCHAIN, "-DautoImplicit=false"]
    if compile_module:
        cmd += ["-o", module + ".olean"]
    result = subprocess.run([*cmd, filename.name], cwd=directory, env=env, text=True,
                            capture_output=True, timeout=60)
    if result.returncode:
        raise ValueError((result.stdout + result.stderr).strip()[:4000] or "Lean rejected the module")
    return result.stdout


def proof_body(steps):
    """A small proof language. Each line becomes exactly one indented tactic."""
    if not isinstance(steps, list) or not 1 <= len(steps) <= 100:
        raise ValueError("Expected 1–100 proof steps")
    lines = []
    for step in steps:
        if not isinstance(step, str) or not step.isascii() or len(step) > 2048 or '\n' in step:
            raise ValueError("Invalid proof step")
        if step in {"rfl", "assumption", "decide", "sorry", "admit", "constructor"}:
            pass
        elif re.fullmatch(rf"intro(?: {IDENT})+", step):
            pass
        elif step.startswith(("exact ", "apply ")):
            tactic, term = step.split(" ", 1)
            tokens = term.replace("(", " ( ").replace(")", " ) ").split()
            rendered = []
            for token in tokens:
                if token in ("(", ")") or token.isdecimal():
                    rendered.append(token)
                elif re.fullmatch(QUALIFIED, token):
                    # Delimit names so candidate text cannot introduce term elaborators or tactics.
                    rendered.append(".".join("«" + part + "»" for part in token.split(".")))
                else:
                    raise ValueError("Expected a named term application")
            step = " ".join([tactic, *rendered])
        else:
            raise ValueError(f"Unsupported proof step: {step}")
        lines.append("  " + step)
    return "by\n" + "\n".join(lines)


def audit(directory, module, name, paths, theorem=True):
    # Separate process importing only the module just compiled. Read kernel declarations.
    kind = "thmInfo" if theorem else "defnInfo"
    source = f"""import Lean
import {module}
open Lean in
run_cmd
  let env ← getEnv
  let n := `{name}
  let some (.{kind} info) := env.checked.get.find? n | throwError "unexpected declaration kind"
  let (_, deps) := ((CollectAxioms.collect n).run env).run {{}}
  let report := Json.mkObj [
    ("direct", toJson (info.value.getUsedConstants.map Name.toString)),
    ("dependencies", toJson (deps.visited.toList.map Name.toString)),
    ("axioms", toJson (deps.axioms.map Name.toString))]
  IO.println report.compress
"""
    report = json.loads(lean(directory, "Inspect", source, paths))
    report = {k: sorted(set(v)) for k, v in report.items()}
    report["dependencies"].remove(name)
    forbidden = set(report["axioms"]) - ALLOW_AXIOMS
    if forbidden:
        raise ValueError("Unauthorized axioms: " + ", ".join(sorted(forbidden)))
    return report
