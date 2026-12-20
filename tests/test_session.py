"""Exercise interactive launch and persistent handoffs without a live model."""
import os
from pathlib import Path
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def checkout(tmp_path):
    (tmp_path / "mitty").mkdir()
    (tmp_path / "mitty/session.py").touch()
    (tmp_path / "AGENTS.md").write_text("project rules")
    (tmp_path / "CONTEXT.md").write_text("original handoff")
    return tmp_path


def invoke(root, *args, stdin="", env=None):
    return subprocess.run([sys.executable, "-m", "mitty", *args], cwd=root, text=True,
                          input=stdin, capture_output=True,
                          env={**os.environ, "CLAUDECODE": "", "CODEX_THREAD_ID": "", "PYTHONPATH": str(ROOT),
                               **(env or {})})


@pytest.mark.parametrize("action,target", [
    ("resume", []), ("hunt", ["entropy"]), ("attack", ["arXiv:2507.17812"]), ("publish", ["toy"])])
def test_preview_does_not_need_codex(checkout, action, target):
    result = invoke(checkout, "session", action, *target, "--dry-run", env={"PATH": ""})
    assert result.returncode == 0 and action in result.stdout
    assert all(value in result.stdout for value in target)
    assert not (checkout / "history").exists()


def test_no_nested_launch_or_empty_attack(checkout):
    nested = invoke(checkout, "session", env={"CODEX_THREAD_ID": "existing", "PATH": ""})
    assert nested.returncode and "$mitty" in nested.stderr
    nested = invoke(checkout, "session", env={"CLAUDECODE": "1", "PATH": ""})
    assert nested.returncode and "/mitty" in nested.stderr
    missing = invoke(checkout, "session", "attack", "--dry-run")
    assert missing.returncode and "problem" in missing.stderr


def test_interactive_launcher_passes_target_as_data(checkout):
    fake = checkout / "codex"
    fake.write_text("""#!/bin/sh
if [ "$1" = login ]; then echo "Logged in using ChatGPT"; exit 0; fi
test -z "$OPENAI_API_KEY" || exit 2
printf '%s\\n' "$@" >> launches
""")
    fake.chmod(0o755)
    target = "arXiv:2507.17812 $(touch unwanted)"
    result = invoke(checkout, "session", "attack", target,
                    env={"PATH": str(checkout), "OPENAI_API_KEY": "fake"})
    assert result.returncode == 0
    args = (checkout / "launches").read_text()
    assert args.count("--search") == 1 and args.count(target) == 1
    assert not (checkout / "unwanted").exists()
    assert "No new Mitty checkpoint" in result.stderr


def test_launcher_uses_claude_when_only_claude_is_installed(checkout):
    fake = checkout / "claude"
    fake.write_text("""#!/bin/sh
if [ "$1" = auth ]; then echo '{"loggedIn": true, "authMethod": "claude.ai"}'; exit 0; fi
printf '%s\\n' "$@" >> launches
""")
    fake.chmod(0o755)
    result = invoke(checkout, "session", "hunt", "entropy", env={"PATH": str(checkout)})
    assert result.returncode == 0, result.stderr
    assert "request: hunt" in (checkout / "launches").read_text()


def test_rotate_handoffs_without_growing_active_context(checkout):
    fields = ["checkpoint", "--focus", "Kerr", "--summary", "unverified", "--evidence", "report.md"]
    for i in (1, 2):
        result = invoke(checkout, *fields, "--next", f"action {i}", stdin=f"detailed research {i}")
        assert result.returncode == 0, result.stderr
    reports = sorted((checkout / "history").glob("*.md"))
    assert len(reports) == 2
    assert "original handoff" in reports[0].read_text()
    assert "detailed research 1" in reports[0].read_text()
    assert "action 1" in reports[1].read_text() and "detailed research 2" in reports[1].read_text()
    current = (checkout / "CONTEXT.md").read_text()
    assert "action 2" in current and "action 1" not in current and reports[1].name in current
    for value, report in [("x" * 6500, "result"), ("action", "")]:
        assert invoke(checkout, *fields, "--next", value, stdin=report).returncode
    assert (checkout / "CONTEXT.md").read_text() == current
    assert len(list((checkout / "history").glob("*.md"))) == 2
    assert (checkout / "AGENTS.md").read_text() == "project rules"
