"""Solving rounds, human direction, unattended runs and the Claude Code worker, all offline."""
import json
import os
import shutil
import subprocess
import sys

import pytest

from mitty import budget, claude, codex, workflow
from mitty.pipeline import FULL_LADDER, SIZES
from tests.test_worker_workflow import ATTACK, CRITIC, EXPLORE, GOOD, ROOT, SCREEN, SOLVE, TEX, lab  # noqa: F401

STUCK = dict(SOLVE, verdict="STALLED", manuscript="", lemmas=[], identities=[], report="blocked here")


def direction(prompt):
    return json.loads(prompt[prompt.index('\n{"original"'):])["direction"]


def rounds(tmp_path):
    return json.loads((tmp_path / "problems/toy/workers/rounds.json").read_text())


def test_rounds_escalate_and_use_new_ideas(lab, tmp_path):  # noqa: F811
    run, calls, answers, ledger = lab
    gap = dict(CRITIC, verdict="GAP", report="step 2 fails", directions=["critic idea"])
    answers[:] = [SCREEN, SOLVE, gap, STUCK, STUCK, *[STUCK] * 3]
    run(*ATTACK, "400000")
    assert len(calls) == 8 and ledger.load()["toy"]["status"] == "STALLED"
    assert [r.get("round") for r in rounds(tmp_path) if "solver" in r] == ["bare", *["small"] * 2, *["stark"] * 3]
    assert direction(calls[1]) == "first idea" and direction(calls[3]) == "critic idea"
    assert "step 2 fails" in calls[3] and "blocked here" in calls[-1]
    assert FULL_LADDER == 15 and list(SIZES) == ["bare", "small", "stark"]


def test_critic_picks_one_draft_for_review(lab):  # noqa: F811
    run, calls, answers, ledger = lab
    other = dict(SOLVE, manuscript=TEX.replace("regression fixture", "second draft"))
    answers[:] = [SCREEN, SOLVE, other, dict(CRITIC, draft="2"), *GOOD[3:]]
    run(*ATTACK, "400000", "--size", "small")
    assert ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"
    assert "second draft" in calls[4] and "critic-only clue" not in "".join(calls[4:])


def test_unknown_draft_from_critic_is_refused(lab):  # noqa: F811
    run, _, answers, ledger = lab
    answers[2] = dict(CRITIC, draft="7")
    with pytest.raises(budget.Paused, match="Unknown draft"):
        run(*ATTACK, "400000")
    assert ledger.load()["toy"]["status"] == "CANDIDATE"


def test_objection_feeds_the_next_round_and_survives_a_pause(lab):  # noqa: F811
    run, calls, answers, ledger = lab
    revised = dict(SOLVE, manuscript=TEX.replace("regression fixture", "revised draft"))
    objection = dict(verdict="GAP", report="division by zero")
    answers[:] = [*GOOD[:5], objection, revised, STUCK, CRITIC, *GOOD[3:]]
    with pytest.raises(budget.Paused, match="max-calls"):
        run(*ATTACK, "400000", "--max-calls", "6")
    assert ledger.load()["toy"]["status"] == "UNVERIFIED"
    run("resume", "toy", "--mode", "publication")  # earlier turns replay from the cache
    assert len(calls) == 14 and ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"
    assert "division by zero" in calls[6]
    assert all("division by zero" not in prompt for prompt in calls[8:])  # critic and reviewers stay independent


def test_human_direction_leads(lab, tmp_path):  # noqa: F811
    run, calls, answers, _ = lab
    answers[:] = [SCREEN, STUCK, STUCK, STUCK, STUCK, STUCK, STUCK]
    run(*ATTACK, "400000", "--direction", "Use AM-GM")
    assert (tmp_path / "problems/toy/direction.md").read_text() == "Use AM-GM\n"
    assert [direction(c) for c in calls[1:4]] == ["Use AM-GM", "Use AM-GM", "first idea"]
    assert [r["chosen_by"] for r in rounds(tmp_path)][:3] == ["human", "human", "orchestrator"]


def test_auto_detaches_after_visible_checks(lab, tmp_path, monkeypatch, capsys):  # noqa: F811
    run, calls, _, ledger = lab
    started = {}

    class Started:
        pid = 1234

        def __init__(self, command, **options):
            started.update(command=command, **options)
            self.stdin = open(tmp_path / "stdin", "wb")

    monkeypatch.setattr(workflow.subprocess, "Popen", Started)
    run("attack", "Show x+0=x.", "--slug", "toy", "--auto", "--direction", "--odd text", "--budget", "400000")
    command = started["command"]
    assert "--mode=publication" in command and "--direction=--odd text" in command and "--budget=400000" in command
    assert "--auto" not in command and command[-1] == "-" and started["start_new_session"]
    assert (tmp_path / "stdin").read_text() == "Show x+0=x."
    assert "process 1234" in capsys.readouterr().out and not calls and not ledger.load()
    started.clear()
    with pytest.raises(ValueError, match="Unknown problem"):
        run("resume", "missing", "--auto")
    assert not started


def result(**changes):
    models = {"opus": dict(inputTokens=10, cacheCreationInputTokens=20, cacheReadInputTokens=30, outputTokens=5,
                           thinkingTokens=2, webSearchRequests=0),
              "haiku": dict(inputTokens=100, cacheCreationInputTokens=0, cacheReadInputTokens=0, outputTokens=7,
                            thinkingTokens=0, webSearchRequests=1)}
    return json.dumps({"type": "result", "subtype": "success", "is_error": False, "result": "done",
                       "modelUsage": models, **changes})


def test_claude_usage_counts_every_model():
    reply = claude.parse_events('{"type":"system"}\n' + result())
    assert reply.usage == {"input_tokens": 160, "cached_input_tokens": 30, "output_tokens": 12,
                           "reasoning_output_tokens": 2}
    assert reply.searched and reply.text == "done" and not reply.error and reply.thread is None
    failed = claude.parse_events(result(is_error=True, result="limit reached"))
    assert failed.error == "limit reached" and failed.usage
    assert claude.parse_events(result() + "\n" + result()).usage is None
    assert claude.parse_events(result(modelUsage={})).usage is None
    assert claude.parse_events("", "Claude exit 1").error == "Claude exit 1"


def test_claude_subprocess_contract(tmp_path, monkeypatch):
    binary = tmp_path / "claude"
    binary.write_text(f"""#!{sys.executable}
import json, os, sys
from pathlib import Path
args = sys.argv
if 'auth' in args:
    print(json.dumps({{'loggedIn': True, 'authMethod': os.environ.get('FAKE_AUTH', 'claude.ai')}}))
    sys.exit()
assert not any(k.startswith(('ANTHROPIC_', 'CLAUDECODE')) for k in os.environ)
assert os.environ['CLAUDE_CONFIG_DIR'] == 'kept'
assert {{'--safe-mode', '--restricted', '--strict-mcp-config', '--no-session-persistence'}} <= set(args)
assert args[args.index('--tools') + 1] == 'WebSearch,WebFetch' and args[args.index('--model') + 1] == 'opus'
assert sys.stdin.read() == 'test prompt' and not Path('ledger.jsonl').exists()
print({result()!r})
""")
    binary.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    for key, value in (("ANTHROPIC_API_KEY", "must-not-be-used"), ("CLAUDECODE", "1"), ("CLAUDE_CONFIG_DIR", "kept")):
        monkeypatch.setenv(key, value)
    claude.check_login()
    assert claude.execute("test prompt", model="opus", web=True).text == "done"
    assert claude.build_command()[claude.build_command().index("--tools") + 1] == ""
    monkeypatch.setenv("FAKE_AUTH", "api_key")
    with pytest.raises(ValueError, match="subscription"):
        claude.check_login()


def test_claude_runs_the_pipeline_and_can_review_for_codex(lab, tmp_path, monkeypatch):  # noqa: F811
    run, calls, answers, ledger = lab
    policy = json.loads((tmp_path / "mitty/models.json").read_text())
    policy["overrides"] = {"review-3": {"backend": "claude"}}
    (tmp_path / "mitty/models.json").write_text(json.dumps(policy))
    logins, models = [], []
    monkeypatch.setattr(claude, "check_login", lambda: logins.append("claude"))

    def execute(prompt, **kwargs):
        assert kwargs["timeout"] >= 1800  # a high-effort proof needs more than a few minutes
        models.append(kwargs["model"])
        return codex.execute(prompt, **kwargs)

    monkeypatch.setattr(claude, "execute", execute)
    run(*ATTACK, "400000")
    assert ledger.load()["toy"]["status"] == "SOLVED_INFORMAL" and models == ["opus"] and logins == ["claude"]
    assert [d["model_used"] for d in ledger.load()["toy"]["dispatches"]] == ["codex-default"] * 7 + ["opus"]
    answers[:] = [{**EXPLORE, "verdict": "PROGRESS", "manuscript": ""}, STUCK]
    run("attack", "Show y+0=y.", "--slug", "other")
    run("resume", "other", "--mode", "economical", "--backend", "claude")
    assert models[1:] == ["opus"] and calls[-1].count("Show y+0=y.")


REFUSED = codex.Result("", codex.NOTHING, "You've hit your usage limit. Try again at 5:00 PM.", limited=True)


def test_only_a_failed_turn_counts_as_a_usage_limit():
    failed = json.dumps({"type": "turn.failed", "error": {"message": REFUSED.error}})
    warning = json.dumps({"type": "item.completed", "item": {"type": "error", "message": "old config"}})
    assert codex.parse_events(warning + "\n" + failed, "", "Codex exit 1: ") == REFUSED
    search = json.dumps({"type": "item.started", "item": {"type": "web_search"}})
    cut = codex.parse_events(search + "\n" + failed, "")
    assert cut.limited and cut.usage is None
    done = json.dumps({"type": "turn.completed", "usage": {"input_tokens": 9, "output_tokens": 1}})
    assert not codex.parse_events(done, "You've hit your usage limit").limited
    assert not codex.parse_events(json.dumps({"type": "turn.failed", "error": {"message": "bad schema"}}), "").limited

    text = "You've hit your session limit · resets 5:20pm (Europe/Budapest)"
    refused = claude.parse_events(result(is_error=True, api_error_status=429, result=text, modelUsage={}),
                                  "Claude exit 1: ")
    assert refused.limited and refused.error == text and refused.usage == codex.NOTHING
    assert claude.parse_events(result(is_error=True, result=text)).usage["input_tokens"] == 160
    assert not claude.parse_events(result(result=text)).limited
    assert not claude.parse_events(result(is_error=True, result="overloaded")).limited


@pytest.fixture
def two(lab, monkeypatch):  # noqa: F811
    """Two fake subscriptions that answer from the same script until they are in `out`."""
    run, calls, answers, ledger = lab
    script, turns, out, logins = codex.execute, [], {}, []

    def worker(name):
        def execute(prompt, **kwargs):
            turns.append(name)
            return out[name] if name in out else script(prompt, **kwargs)
        return execute

    for name, module in (("codex", codex), ("claude", claude)):
        monkeypatch.setattr(module, "execute", worker(name))
        monkeypatch.setattr(module, "check_login", lambda name=name: logins.append(name))
    return run, turns, out, logins, ledger


def test_the_second_subscription_takes_over_and_back(two, monkeypatch):
    run, turns, out, logins, ledger = two
    with pytest.raises(budget.Paused, match="max-calls"):
        run(*ATTACK, "400000", "--backend", "codex,claude", "--max-calls", "2")
    assert turns == ["codex"] * 2 and logins == ["codex", "claude"]
    out["codex"] = REFUSED
    with pytest.raises(budget.Paused, match="max-calls"):  # the refused turn is not counted
        run("resume", "toy", "--mode", "publication", "--backend", "codex,claude", "--max-calls", "3")
    assert turns[2:] == ["codex"] + ["claude"] * 3
    out.update(claude=out.pop("codex"))
    run("resume", "toy", "--mode", "publication", "--backend", "claude,codex")
    assert turns[6:] == ["claude"] + ["codex"] * 3 and ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"
    models = [d["model_used"] for d in ledger.load()["toy"]["dispatches"]]
    assert models == ["codex-default"] * 2 + ["opus"] * 3 + ["codex-default"] * 3


def test_a_finished_review_is_not_repeated_on_the_other_backend(two):
    run, turns, out, _, ledger = two
    with pytest.raises(budget.Paused, match="max-calls"):
        run(*ATTACK, "400000", "--backend", "claude,codex", "--max-calls", "6")
    run("resume", "toy", "--mode", "publication", "--backend", "codex,claude")
    assert turns == ["claude"] * 6 + ["codex"] * 2 and ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"


@pytest.mark.parametrize("backend", ["codex", "codex,claude"])
def test_used_up_subscriptions_pause_and_resume_under_a_ceiling(two, backend, tmp_path):
    run, turns, out, _, ledger = two
    cut = codex.Result("", None, "You've hit your usage limit.", limited=True)  # broke off without counts
    out.update(codex=cut, claude=REFUSED)
    with pytest.raises(budget.Paused, match="(?s)Usage limit reached. codex: .*Finished turns are saved"):
        run(*ATTACK, "400000", "--backend", backend)
    assert turns == backend.split(",")  # the other subscription is used only when it is listed
    with budget.open_store(tmp_path / ".mitty/codex.sqlite3") as db:
        spent, unknown = budget.account_usage(db, db.execute("SELECT account FROM jobs").fetchone()[0])
    assert spent > 10_000 and not unknown
    out.clear()
    run("resume", "toy", "--mode", "publication", "--backend", backend)
    assert ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"


def test_backend_list_is_checked_and_reaches_the_background_run(two, tmp_path, monkeypatch):
    run, turns, _, logins, _ = two
    for wrong in ("gemini", "codex,codex", "codex,"):
        with pytest.raises(SystemExit):
            run(*ATTACK, "400000", "--backend", wrong)
    started = []

    class Started:
        pid = 1

        def __init__(self, command, **options):
            started.extend(command)
            self.stdin = open(tmp_path / "stdin", "wb")

    monkeypatch.setattr(workflow.subprocess, "Popen", Started)
    run("attack", "Show x+0=x.", "--slug", "toy", "--auto", "--backend", "claude,codex")
    assert "--backend=claude,codex" in started and logins == ["claude", "codex"] and not turns


@pytest.mark.skipif(not shutil.which("claude"), reason="requires Claude Code on PATH")
def test_installed_claude_accepts_every_flag():
    text = subprocess.run(["claude", "--help"], env=claude.environment(), capture_output=True, text=True,
                          timeout=30).stdout
    command = claude.build_command(schema={"type": "object"}, model="opus", effort="xhigh", web=True)
    missing = [flag for flag in command if flag.startswith("--") and flag not in text]
    assert not missing and "xhigh" in text


def test_both_tools_load_the_same_skill():
    shared, linked = ROOT / ".agents/skills/mitty", ROOT / ".claude/skills/mitty"
    assert linked.is_symlink() and linked.resolve() == shared.resolve()
    assert (ROOT / "CLAUDE.md").read_text().strip() == "@AGENTS.md"
    entry = (shared / "SKILL.md").read_text()
    assert all(f"actions/{path.name}" in entry for path in (shared / "actions").glob("*.md"))
    assert all(f"`{path.stem}`" in entry for path in (shared / "roles").glob("*.md"))
