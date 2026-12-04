"""Exercise both public CLI entry points with a local stand-in for codex exec."""
import json
import os
from pathlib import Path
import signal
import sqlite3
import subprocess
import sys
import time

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def fake_codex(tmp_path, monkeypatch):
    install = tmp_path / "bin"
    install.mkdir()
    binary = install / "codex"
    binary.write_text("""#!/usr/bin/env python3
import json, os, subprocess, sys, time
from pathlib import Path
args = sys.argv[1:]
prompt = sys.stdin.read()
with open(os.environ["CALLS"], "a") as log:
    print(json.dumps([args, os.getcwd(), prompt]), file=log)
mode = os.environ.get("MODE", "ok")
if mode == "wait":
    subprocess.Popen([sys.executable, "-c", "import pathlib,sys,time; time.sleep(3); pathlib.Path(sys.argv[1]).touch()", os.environ["ORPHAN"]])
    Path(os.environ["READY"]).touch()
    time.sleep(60)
if mode == "fail":
    print(json.dumps({"type": "turn.failed", "error": {"message": "fixture login failed"}}))
    sys.exit(19)
if "--output-last-message" in args:
    Path(args[args.index("--output-last-message")+1]).write_text("Final ∀", encoding="utf-8")
print(json.dumps({"type": "item.completed", "item": {"type": "reasoning", "text": "internal"}}))
if mode != "incomplete":
    print(json.dumps({"type": "turn.completed", "usage": {"output_tokens": 4}}))
""")
    binary.chmod(0o755)
    monkeypatch.setenv("PATH", str(install) + os.pathsep + os.environ["PATH"])
    monkeypatch.setenv("CALLS", str(tmp_path / "calls"))
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    return tmp_path


def cli(*args, **kwargs):
    return subprocess.run([sys.executable, "-m", "mitty", *args], cwd=ROOT,
                          text=True, capture_output=True, **kwargs)


def calls(tmp):
    return [json.loads(line) for line in (tmp / "calls").read_text().splitlines()]


def test_research_stdin_cwd_events_and_status(fake_codex, monkeypatch):
    statement = "For ∀ x\n$(touch INJECTED) and 'quoted' input."
    result = cli("codex", "attack", "-", "--repo", str(ROOT), "--json", "--model", "model-x",
                 "--no-setup", "--tier", "light=cheap-x", input=statement, check=True)
    args, cwd, prompt = calls(fake_codex)[0]
    assert cwd == str(ROOT) == args[args.index("--cd") + 1]
    assert args[-1] == "-" and args[args.index("--model") + 1] == "model-x"
    assert args[args.index("--sandbox") + 1] == "workspace-write"
    assert "sandbox_workspace_write.network_access=true" in args
    git_dir = subprocess.check_output(["git", "rev-parse", "--absolute-git-dir"], cwd=ROOT, text=True).strip()
    assert str(Path(git_dir).resolve()) in [args[i + 1] for i, a in enumerate(args) if a == "--add-dir"]
    assert "light: model=cheap-x, reasoning_effort=low" in prompt
    assert "heavy: model=" in prompt and "Never below heavy" in prompt
    assert "Dependencies are host-managed" in prompt and "research kernel:" in prompt
    assert "exec" in args and "never" in args and "--json" in args
    assert json.dumps(statement, ensure_ascii=False) in prompt and statement not in args
    assert "CLAUDE.md" in prompt and "plugin/skills/attack/SKILL.md" in prompt
    assert "plugin/agents/<role>.md" in prompt
    assert json.loads(result.stdout.splitlines()[-1])["type"] == "turn.completed"
    monkeypatch.setenv("MODE", "fail")
    assert cli("codex", "hunt", "resume", "--no-setup", "--offline").returncode == 19
    assert "sandbox_workspace_write.network_access=true" not in calls(fake_codex)[-1][0]
    assert "plugin/skills/hunt/SKILL.md" in calls(fake_codex)[-1][2]
    assert cli("codex", "attack").returncode == 1
    assert cli("codex", "setup", "--repo", str(fake_codex)).returncode == 1
    assert cli("codex", "hunt", "--timeout", "0").returncode == 1
    assert cli("codex", "hunt", "--tier", "huge=x", "--no-setup").returncode == 1
    assert len(calls(fake_codex)) == 2


@pytest.mark.parametrize("mode, expected", [("ok", "draft"), ("incomplete", "failed"), ("fail", "failed")])
def test_sheet_final_output_and_handoff(fake_codex, monkeypatch, mode, expected):
    monkeypatch.setenv("MODE", mode)
    lab = fake_codex / "sheet.lab"
    base = ["--lab", str(lab)]
    cli(*base, "init", str(ROOT / "examples/sheet.md"), check=True)
    cli(*base, "add-agent", "A", "--role", "formalizer", "--provider", "codex", check=True)
    cli(*base, "add-agent", "B", "--role", "reviewer", "--provider", "codex",
        "--model", "chosen", check=True)
    result = cli(*base, "run", "--profile", "mathlib")
    assert result.returncode == (0 if mode == "ok" else 1)
    with sqlite3.connect(lab) as db:
        rows = db.execute("SELECT status,body,usage FROM outputs ORDER BY agent").fetchall()
    assert [status for status, _, _ in rows] == [expected] * 2
    first, second = calls(fake_codex)
    args, cwd, prompt = first
    assert "--model" not in args and "read-only" in args and "--ephemeral" in args
    assert cwd != second[1] and not Path(cwd).exists()
    assert "Use Mathlib imports" in prompt
    assert json.loads(second[2].split("\n\n")[-1])["previous_agents"][0]["status"] == expected
    if mode == "ok":
        assert rows[0][1] == "Final ∀" and json.loads(rows[0][2]) == {"output_tokens": 4}
        assert "Final ∀" in second[2] and "internal" not in second[2]
        assert second[0][second[0].index("--model") + 1] == "chosen"
    if mode == "fail":
        assert "exit 19" in rows[0][1] and "login failed" in rows[0][1]


@pytest.mark.skipif(os.name != "posix", reason="POSIX signal and process-group semantics")
@pytest.mark.parametrize("action, expected", [("timeout", 124), (signal.SIGINT, 130),
                                             (signal.SIGTERM, 143)])
def test_cancellation_stops_worker_tree(fake_codex, monkeypatch, action, expected):
    ready, orphan = fake_codex / "ready", fake_codex / "orphan"
    monkeypatch.setenv("MODE", "wait")
    monkeypatch.setenv("READY", str(ready))
    monkeypatch.setenv("ORPHAN", str(orphan))
    limit = "1" if action == "timeout" else "10"
    with subprocess.Popen([sys.executable, "-m", "mitty", "codex", "hunt", "--no-setup", "--timeout", limit],
                          cwd=ROOT) as proc:
        deadline = time.monotonic() + 5
        while not ready.exists() and time.monotonic() < deadline:
            time.sleep(.02)
        assert ready.exists()
        if action != "timeout":
            proc.send_signal(action)
        assert proc.wait(timeout=4) == expected
    time.sleep(3.1)
    assert not orphan.exists()
