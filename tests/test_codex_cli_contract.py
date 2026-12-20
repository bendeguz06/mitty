"""Check codex.build_command against the installed Codex CLI. Skipped where Codex is absent (CI)."""
import re
import shutil
import subprocess

import pytest

from mitty import codex

pytestmark = pytest.mark.skipif(not shutil.which("codex"), reason="requires the Codex CLI on PATH")
THREAD = "01234567-0123-4567-8901-012345678901"


def output(*args):
    proc = subprocess.run(["codex", *args], env=codex.environment(), capture_output=True, text=True,
                          timeout=30)
    assert proc.returncode == 0, proc.stderr
    return proc.stdout


def flags(text):
    """Every short and long option declared by an option line of clap help."""
    found = set()
    for line in text.splitlines():
        if re.match(r"\s+-[A-Za-z-]", line):
            spec = re.split(r"\s{2,}", line.strip())[0]
            found.update(re.findall(r"(?<![\w-])(--?[A-Za-z][\w-]*)", spec))
    return found


def used(command):
    return {token for token in command if token.startswith("-") and token != "-"}


@pytest.fixture(scope="module")
def commands(tmp_path_factory):
    tmp = tmp_path_factory.mktemp("cli")
    fresh = codex.build_command(tmp, schema={"type": "object"}, model="example-model", effort="high", web=True)
    resumed = codex.build_command(tmp, schema={"type": "object"}, effort="high", persistent=True, thread=THREAD)
    return fresh, resumed


def test_top_level_and_exec_flags_exist(commands):
    top, exec_help = flags(output("--help")), flags(output("exec", "--help"))
    for command in commands:
        split = command.index("exec")
        assert used(command[1:split]) <= top, used(command[1:split]) - top
        tail = command[split + 1:]
        before_resume = tail[:tail.index("resume")] if "resume" in tail else tail
        assert used(before_resume) <= exec_help, used(before_resume) - exec_help


def test_resume_takes_a_session_id_and_stdin_prompt(commands):
    text = output("exec", "resume", "--help")
    assert re.search(r"Usage: codex exec resume \[OPTIONS\] \[SESSION_ID\] \[PROMPT\]", text)
    assert re.search(r"If `-` is used, read from stdin", text)
    resumed = commands[1]
    assert resumed[-2:] == ["resume", THREAD]


def test_sandbox_and_approval_values_exist():
    assert "read-only" in output("exec", "--help")
    assert re.search(r"^\s+- never:", output("--help"), re.M)


def test_feature_switches_exist():
    stages = {}
    for line in output("features", "list").splitlines():
        parts = line.split()
        if len(parts) >= 3:
            stages[parts[0]] = " ".join(parts[1:-1])
    for feature in (*codex.DISABLED, *codex.ENABLED):
        assert feature in stages, f"unknown Codex feature {feature}"
        assert stages[feature] != "removed", f"Codex feature {feature} was removed"


def test_installed_version_is_the_tested_one():
    version = codex.installed_version()
    if version != codex.TESTED_VERSION:
        pytest.xfail(f"Codex {version} differs from tested {codex.TESTED_VERSION}; the contract checks above still apply")
