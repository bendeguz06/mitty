"""Offline end-to-end budget, evidence and publication tests."""
import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from mitty import budget, codex, identities, metrics, providers, publication, workflow

ROOT = Path(__file__).resolve().parents[1]
TEX = r"""\documentclass{article}
\title{Offline test fixture}
\author{Unrefereed}
\begin{document}
\maketitle
\begin{abstract}A regression fixture.\end{abstract}
For every integer $x$, $x+0=x$ by the definition of the additive identity.
\begin{thebibliography}{1}\bibitem{fixture}Synthetic test.\end{thebibliography}
\end{document}
"""
USAGE = {"input_tokens": 1000, "cached_input_tokens": 800, "output_tokens": 200,
         "reasoning_output_tokens": 80}
SCREEN = dict(verdict="PURSUE", report="screen-only clue", sources=["https://example.org/fixture"],
              identities=["(x+1)**2=x**2+2*x+1"], queries=["fixture"])
SOLVE = dict(verdict="PROOF", manuscript=TEX, lemmas=["private lemma"], report="solver-only clue",
             identities=["x+0=x"])
GOOD = [SCREEN, SOLVE, dict(verdict="MATCHES", report="full statement"),
        dict(verdict="NOVEL", report="fixture novelty", queries=["test"], sources=["https://example.org/"]),
        *[dict(verdict="CORRECT", report=f"independent {i}") for i in range(3)]]


@pytest.fixture
def lab(tmp_path, monkeypatch):
    shutil.copytree(ROOT / "plugin", tmp_path / "plugin")
    (tmp_path / "scripts").mkdir()
    for name in ("ledger.py", "statement_view.py"):
        shutil.copy(ROOT / "scripts" / name, tmp_path / "scripts")
    (tmp_path / "ledger.jsonl").touch()
    monkeypatch.setattr(codex, "check_login", lambda: None)
    calls, answers = [], GOOD.copy()

    def execute(prompt, **kwargs):
        calls.append(prompt)
        answer = answers.pop(0)
        if isinstance(answer, codex.Result):
            return answer
        return codex.Result(json.dumps(answer), USAGE, searched=kwargs["web"])

    monkeypatch.setattr(codex, "execute", execute)
    if not shutil.which("pdflatex"):
        monkeypatch.setattr(publication, "compile_tex", lambda tex: b"fixture")
    parser = argparse.ArgumentParser()
    workflow.configure(parser.add_subparsers(dest="command"))

    def run(*args):
        return workflow.run(parser.parse_args(args), tmp_path)

    return run, calls, answers, workflow.script(tmp_path, "ledger")


ATTACK = ("attack", "Show x+0=x.", "--slug", "toy", "--budget")


def test_budget_resume_publication_and_independent_reviews(lab, tmp_path, capsys):
    run, calls, _, ledger = lab
    with pytest.raises(budget.Paused, match="ceiling"):
        run(*ATTACK, "1")
    assert not calls
    with pytest.raises(budget.Paused, match="ceiling"):
        run("resume", "toy", "--budget", "5300")
    assert 2 <= len(calls) < 7
    assert ledger.load()["toy"]["status"] == "UNVERIFIED"
    assert run("resume", "toy", "--budget", "18000") == 0
    record = ledger.load()["toy"]
    assert record["status"] == "SOLVED_INFORMAL"
    assert len(record["dispatches"]) == len(calls) == 7
    assert len(set(calls[-3:])) == 3
    for prompt in calls[2:]:
        assert "clue" not in prompt and "private lemma" not in prompt and "independent 0" not in prompt
        assert "Offline test fixture" in prompt
    run("resume", "toy")
    run("paper", "toy")
    assert len(calls) == 7
    output = next((tmp_path / ".mitty/publications/toy").iterdir())
    assert (output / "writeup.pdf").is_file()
    assert (output / "verification-codex.md").read_text().count("CORRECT") == 3
    subprocess.run([sys.executable, "identities.py", "compute/identities.json"], cwd=output, check=True)
    run("cost")
    run("benchmark")
    report = capsys.readouterr().out
    assert "Recorded total 8400" in report and "fresh: 1/1" in report
    (tmp_path / "problems/toy/writeup.tex").write_text("changed")
    with pytest.raises(ValueError, match="changed"):
        run("paper", "toy")


def test_uncertain_or_missing_search_cannot_promote(lab):
    run, calls, answers, ledger = lab
    answers[0] = codex.Result(json.dumps(SCREEN), USAGE)
    with pytest.raises(budget.Paused, match="web search"):
        run(*ATTACK, "50000")
    assert len(calls) == 1 and ledger.load()["toy"]["status"] == "CANDIDATE"
    answers[0] = dict(SCREEN, verdict="UNCERTAIN", sources=[])
    run("resume", "toy")
    assert len(calls) == 2 and ledger.load()["toy"]["status"] == "AMBIGUOUS"


def test_interruption_blocks_restart_and_reconciles(lab):
    run, calls, answers, ledger = lab
    answers.insert(0, codex.Result("", None, "missing telemetry"))
    with pytest.raises(budget.Paused):
        run(*ATTACK, "20000")
    with pytest.raises(budget.Paused, match="Unmetered"):
        run("resume", "toy")
    assert len(calls) == 1
    answers[0] = dict(SCREEN, verdict="KNOWN")
    run("resume", "toy", "--account-unknown", "500")
    assert ledger.load()["toy"]["status"] == "ALREADY_SOLVED"
    run("attack", "Other", "--slug", "other", "--budget", "10000", "--source-key", "erdos:1",
        "--dry-run")
    assert len(calls) == 2 and "other" not in ledger.load()


def test_gap_and_changed_proof_require_new_reviews(lab, tmp_path):
    run, calls, answers, ledger = lab
    answers[5] = dict(verdict="GAP", report="gap")
    assert run(*ATTACK, "50000") == 2
    assert ledger.load()["toy"]["status"] == "UNVERIFIED" and len(calls) == 6
    answers[:] = GOOD[2:]
    path = tmp_path / "problems/toy/codex/candidate.tex"
    path.write_text(TEX.replace("fixture", "revised"))
    run("verify", "toy")
    assert len(calls) == 11 and ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"


def test_hunt_shared_limit_and_prior(lab):
    run, calls, answers, ledger = lab
    for i in range(3):
        ledger.upsert(dict(slug=f"test-{i}", status="CANDIDATE", N=3-i, T=1, source_key=f"erdos:{i}",
                           scout_record={"statement": f"test problem {i}"}))
    ledger.upsert(dict(slug="old", status="ALREADY_SOLVED", citation="test", source_key="erdos:0"))
    answers[0] = dict(SCREEN, verdict="KNOWN")
    with pytest.raises(budget.Paused, match="ceiling"):
        run("hunt", "--budget", "4000")
    assert len(calls) == 1
    assert "test problem 1" in calls[0]
    assert ledger.load()["test-0"]["status"] == "ALREADY_SOLVED"


def test_telemetry_and_login(monkeypatch):
    stream = json.dumps({"type": "turn.completed", "usage": USAGE})
    assert codex.parse_events(stream, "done").usage == USAGE
    assert codex.parse_events(stream+"\n"+stream, "done").usage is None
    assert codex.usage_counts({"input_tokens": True, "output_tokens": -1}) is None
    monkeypatch.setenv("OPENAI_API_KEY", "must-not-be-used")
    assert "OPENAI_API_KEY" not in codex.environment()
    monkeypatch.setattr(subprocess, "run", lambda *a, **kw: subprocess.CompletedProcess([], 0, "API key", ""))
    with pytest.raises(ValueError, match="ChatGPT"):
        codex.check_login()
    with pytest.raises(ValueError, match="OpenAI"):
        providers.agent_response({"provider": "deepseek"}, {}, [])


def test_real_subprocess_contract(tmp_path, monkeypatch):
    binary = tmp_path / "codex"
    binary.write_text("""#!/usr/bin/env python3
import sys, os, json
from pathlib import Path
args = sys.argv
if 'login' in args:
    print('Logged in using ChatGPT')
    sys.exit()
assert 'OPENAI_API_KEY' not in os.environ
assert '--ignore-user-config' in args and 'read-only' in args and '--ephemeral' in args
assert 'model_provider="openai"' in args and 'forced_login_method="chatgpt"' in args
assert sys.stdin.read() == 'test prompt'
assert not Path('ledger.jsonl').exists()
Path(args[args.index('--output-last-message')+1]).write_text('answer')
print(json.dumps({'type':'item.completed','item':{'type':'web_search'}}))
print(json.dumps({'type':'turn.completed','usage':{'input_tokens':5,'output_tokens':2}}))
""")
    binary.chmod(0o755)
    monkeypatch.setenv("PATH", str(tmp_path) + os.pathsep + os.environ["PATH"])
    codex.check_login()
    reply = codex.execute("test prompt", web=True)
    assert reply.searched and reply.text == "answer" and reply.usage["input_tokens"] == 5


def test_bounded_polynomials_and_historical_comparison():
    assert list(identities.check(["(a-b)**2=a**2-2*a*b+b**2", "x=y"]).values()) == ["identity", "mismatch"]
    for s in ("__import__('os')", "x**9999", "x.y", "a[0]"):
        with pytest.raises(ValueError):
            identities.polynomial(s)
    rows = metrics.baseline(workflow.script(ROOT, "ledger"))
    assert [sum(stages.values()) for stages in rows.values()] == [681709, 969862]


def test_overshoot_blocks_next_worker(lab, tmp_path):
    run, calls, answers, ledger = lab
    answers[0] = codex.Result(json.dumps(SCREEN), dict(USAGE, input_tokens=7000), searched=True)
    with pytest.raises(budget.Paused, match="ceiling"):
        run(*ATTACK, "6000")
    assert len(calls) == 1
    assert ledger.load()["toy"]["status"] == "CANDIDATE"
    with pytest.raises(budget.Paused):
        run("resume", "toy")
    assert len(calls) == 1


def test_identity_failure_prevents_promotion(lab):
    run, calls, answers, ledger = lab
    answers[1:3] = [dict(SOLVE, identities=["x=y"])] * 2
    run(*ATTACK, "50000")
    assert len(calls) == 3
    assert "mismatch" in calls[-1]
    assert ledger.load()["toy"]["status"] == "STALLED"


def test_partial_and_invalidated_evidence(lab, tmp_path):
    run, calls, answers, ledger = lab
    answers[2] = dict(verdict="PARTIAL", report="integer case only")
    run(*ATTACK, "50000")
    assert ledger.load()["toy"]["status"] == "PARTIAL"
    file = tmp_path / "problems/toy/codex/review-1.json"
    file.write_text("{}")
    assert ledger.load()["toy"]["status"] == "UNVERIFIED"
    with pytest.raises(ValueError):
        run("paper", "toy")


@pytest.mark.skipif(not shutil.which("lean"), reason="requires Lean")
def test_formalize_checked_target_without_new_model_call(lab, tmp_path):
    import sqlite3
    from contextlib import closing
    from mitty import premises, research
    from tests.test_research import record, review

    run, calls, answers, ledger = lab
    run(*ATTACK, "50000")
    with closing(sqlite3.connect(tmp_path / ".mitty/research.sqlite3")) as db:
        research.initialize(db)
        goal = record(statement="∀ (x : Int), x + 0 = x", original="Show x+0=x.")
        fp = research.freeze(db, goal, review(goal))
        offer = premises.context(db, "toy", fp)
    proof = tmp_path / "proof.json"
    proof.write_text(json.dumps(dict(fingerprint=fp, offer=offer["offer"], premises=[],
                                     steps=["intro x", "exact Int.add_zero x"])))
    run("formalize", "toy", "--candidate", str(proof))
    assert ledger.load()["toy"]["status"] == "SOLVED_FORMAL"
    assert len(calls) == 7
