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
              identities=["(x+1)**2=x**2+2*x+1"], queries=["fixture"], directions=["first idea", "second idea"])
SOLVE = dict(verdict="PROOF", manuscript=TEX, lemmas=["private lemma"], report="solver-only clue",
             identities=["x+0=x"])
CRITIC = dict(verdict="SOUND", report="critic-only clue", draft="1", directions=[])
GOOD = [SCREEN, SOLVE, CRITIC, dict(verdict="MATCHES", report="full statement"),
        dict(verdict="NOVEL", report="fixture novelty", queries=["test"], sources=["https://example.org/"]),
        *[dict(verdict="CORRECT", report=f"independent {i}") for i in range(3)]]

EXPLORE = {**SOLVE, "sources": SCREEN["sources"], "queries": SCREEN["queries"]}


@pytest.fixture
def lab(tmp_path, monkeypatch):
    (tmp_path / "mitty").mkdir()
    # These scenarios were calibrated on the smoke-based fallback estimate. Drop the stage table so
    # their budget arithmetic is unchanged; tests/test_budget_estimates.py covers the table itself.
    policy = json.loads((ROOT / "mitty/models.json").read_text())
    policy.pop("estimates")
    (tmp_path / "mitty/models.json").write_text(json.dumps(policy))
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


ATTACK = ("attack", "--mode", "publication", "Show x+0=x.", "--slug", "toy", "--budget")


@pytest.mark.parametrize("flags", [[], ["--no-budget"], ["--budget", "300000", "--daily-budget", "600000"]])
def test_entropy_runner_requires_live_opt_in(monkeypatch, flags):
    from examples.algebra.entropy import run as runner

    checked = []
    monkeypatch.setattr(runner.verify, "emd", lambda: None)
    monkeypatch.setattr(runner.verify, "kerr", lambda: None)
    monkeypatch.setattr(publication, "compile_tex", lambda tex: None)
    monkeypatch.setattr(runner, "prepare", lambda root, ledger, key, tex: checked.append(key))
    monkeypatch.setattr(runner, "run_live", lambda *a: pytest.fail("unexpected live work"))
    assert runner.main(flags) == 0
    assert checked == ["kerr", "emd"]


def test_entropy_runner_keeps_known_result_offline(lab, tmp_path):
    from examples.algebra.entropy import run as runner

    _, calls, _, ledger = lab
    ledger.upsert(dict(slug="toy", status="KNOWN_RESULT", citation="https://example.org/"))
    args = argparse.Namespace(budget=None, daily_budget=None)
    assert runner.run_live(tmp_path, ledger, [("claim", {"id": "toy"}, "fp")], TEX, args) == 2
    assert not calls and ledger.load()["toy"]["status"] == "KNOWN_RESULT"


@pytest.mark.parametrize("verdict", ["MISMATCH", "wrong-fingerprint", "MATCHES"])
def test_entropy_runner_target_gate(lab, tmp_path, verdict):
    """Use an isolated toy statement, synthetic transport and the real Lean checker."""
    from examples.algebra.entropy import run as runner
    from mitty import research

    if not shutil.which("lean"):
        pytest.skip("requires Lean")
    _, calls, answers, ledger = lab
    slug = "toy"
    raw = "For any natural number x, x + 0 = x."
    target = dict(id=slug, problem=slug, revision=1, assumptions=[], original=raw,
                  statement="∀ x : Nat, x + 0 = x", imports=["Init"], literature=["Test fixture"])
    fp = research.proposed(target)
    ledger.upsert(dict(slug=slug, status="CANDIDATE"))
    args = argparse.Namespace(budget=300000, daily_budget=600000)
    answers[:] = GOOD[3:] + [dict(
        verdict="MISMATCH" if verdict == "MISMATCH" else "MATCHES",
        fingerprint="x" if verdict == "wrong-fingerprint" else fp,
        domains="Nat", quantifiers="all", assumptions="none", conclusion="x+0=x",
        report="toy test", queries=["fixture"], sources=["https://example.org/fixture"])]
    accepted = verdict == "MATCHES"
    if accepted:
        answers.append(dict(verdict="PROOF", steps=["intro x", "rfl"], premises=[], report="toy"))
    result = runner.run_live(tmp_path, ledger, [(raw, target, fp)], TEX, args)
    assert result == (0 if accepted else 2)
    assert len(calls) == (7 if accepted else 6)
    assert TEX not in calls[5] and "independent 0" not in calls[5]
    assert ledger.load()[slug]["status"] == ("SOLVED_FORMAL" if accepted else "SOLVED_INFORMAL")
    assert (tmp_path/"problems/toy/lean/workers/verified.json").exists() == accepted
    if accepted:
        assert runner.run_live(tmp_path, ledger, [(raw, target, fp)], TEX, args) == 0
        assert len(calls) == 7


def test_budget_resume_publication_and_independent_reviews(lab, tmp_path, capsys):
    run, calls, _, ledger = lab
    with pytest.raises(budget.Paused, match="ceiling"):
        run(*ATTACK, "1")
    assert not calls
    with pytest.raises(budget.Paused, match="ceiling"):
        run("resume", "toy", "--mode", "publication", "--budget", "15400")
    assert 2 <= len(calls) < 8
    assert ledger.load()["toy"]["status"] == "UNVERIFIED"
    assert run("resume", "toy", "--mode", "publication", "--budget", "30000") == 0
    record = ledger.load()["toy"]
    assert record["status"] == "SOLVED_INFORMAL"
    assert len(record["dispatches"]) == len(calls) == 8
    assert len(set(calls[-3:])) == 3
    for prompt in calls[2:]:
        assert "clue" not in prompt and "private lemma" not in prompt and "independent 0" not in prompt
        assert "Offline test fixture" in prompt
    run("resume", "toy", "--mode", "publication")
    run("paper", "toy")
    assert len(calls) == 8
    output = next((tmp_path / ".mitty/publications/toy").iterdir())
    assert (output / "writeup.pdf").is_file()
    assert (output / "verification-workers.md").read_text().count("CORRECT") == 3
    subprocess.run([sys.executable, "identities.py", "compute/identities.json"], cwd=output, check=True)
    run("cost")
    run("benchmark")
    report = capsys.readouterr().out
    assert "Recorded total 9600" in report and "fresh: 1/1" in report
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
    run("resume", "toy", "--mode", "publication")
    assert len(calls) == 2 and ledger.load()["toy"]["status"] == "AMBIGUOUS"


def test_interruption_blocks_restart_and_reconciles(lab):
    run, calls, answers, ledger = lab
    answers.insert(0, codex.Result("", None, "missing telemetry"))
    with pytest.raises(budget.Paused):
        run(*ATTACK, "20000")
    with pytest.raises(budget.Paused, match="Unmetered"):
        run("resume", "toy", "--mode", "publication")
    assert len(calls) == 1
    answers[0] = dict(SCREEN, verdict="KNOWN")
    run("resume", "toy", "--mode", "publication", "--account-unknown", "500")
    assert ledger.load()["toy"]["status"] == "ALREADY_SOLVED"
    run("attack", "Other", "--slug", "other", "--budget", "10000", "--source-key", "erdos:1",
        "--dry-run")
    assert len(calls) == 2 and "other" not in ledger.load()


def test_gap_and_changed_proof_require_new_reviews(lab, tmp_path):
    run, calls, answers, ledger = lab
    answers[5] = dict(verdict="GAP", report="gap")
    with pytest.raises(budget.Paused, match="max-calls"):
        run(*ATTACK, "90000", "--max-calls", "6")
    assert ledger.load()["toy"]["status"] == "UNVERIFIED" and len(calls) == 6
    answers[:] = GOOD[3:]
    path = tmp_path / "problems/toy/workers/candidate.tex"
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
        run("hunt", "--mode", "publication", "--budget", "14000")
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
    with pytest.raises(ValueError, match="openai"):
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
    assert [sum(stages.values()) for stages in rows.values()] == [759941, 969862]


def test_overshoot_blocks_next_worker(lab, tmp_path):
    run, calls, answers, ledger = lab
    answers[0] = codex.Result(json.dumps(SCREEN), dict(USAGE, input_tokens=17000), searched=True)
    with pytest.raises(budget.Paused, match="ceiling"):
        run(*ATTACK, "16000")
    assert len(calls) == 1
    assert ledger.load()["toy"]["status"] == "CANDIDATE"
    with pytest.raises(budget.Paused):
        run("resume", "toy", "--mode", "publication")
    assert len(calls) == 1


def test_identity_failure_prevents_promotion(lab):
    run, calls, answers, ledger = lab
    answers[1:] = [dict(SOLVE, identities=["x=y"])] * 6
    run(*ATTACK, "90000", "--daily-budget", "90000")
    assert len(calls) == 7  # no critic turn without a surviving draft
    assert "mismatch" in calls[-1]
    assert ledger.load()["toy"]["status"] == "STALLED"


def test_partial_and_invalidated_evidence(lab, tmp_path):
    run, calls, answers, ledger = lab
    answers[3] = dict(verdict="PARTIAL", report="integer case only")
    run(*ATTACK, "50000")
    assert ledger.load()["toy"]["status"] == "PARTIAL"
    file = tmp_path / "problems/toy/workers/review-1.json"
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
    assert len(calls) == 8


def test_no_implicit_spend_and_algebra_replay(lab, tmp_path):
    run, calls, _, ledger = lab
    run("attack", "x**2 - 2*x*y + y**2 >= 0", "--slug", "square", "--budget", "50000")
    assert ledger.load()["square"]["status"] == "CANDIDATE"
    path = tmp_path / ".mitty/local/square/report.json"
    report = json.loads(path.read_text())
    assert report["checks"][0]["result"] == "certified reduction"
    run("resume", "square", "--budget", "20000")
    run("hunt", "--budget", "20000")
    assert not calls and json.loads(path.read_text()) == report
    assert (tmp_path / ".mitty/local/programme.md").is_file()
    with pytest.raises(budget.Paused, match="ceiling"):
        run("resume", "square", "--mode", "economical", "--budget", "5205")
    assert not calls


def test_economical_and_review_handoff(lab, tmp_path):
    run, calls, answers, ledger = lab
    answers[:] = [EXPLORE, *GOOD[3:]]
    run("attack", "x+0=x", "--slug", "toy", "--mode", "economical", "--budget", "40000")
    assert ledger.load()["toy"]["status"] == "UNVERIFIED"
    assert len(calls) == 1 and (tmp_path / "problems/toy/workers/candidate.tex").is_file()
    run("resume", "toy")
    run("resume", "toy", "--mode", "economical")
    assert len(calls) == 1
    run("resume", "toy", "--mode", "publication")
    assert ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"
    assert len(calls) == 6
    bundle = next((tmp_path / ".mitty/publications/toy").iterdir())
    output = subprocess.check_output([sys.executable, "-m", "replay.algebra"], cwd=bundle,
                                     input=(bundle / "replay/goals.json").read_bytes())
    assert json.loads(output) == json.loads((bundle / "workers/local.json").read_text())["checks"]


def test_persistent_session_is_solver_only(lab, monkeypatch):
    run, calls, answers, ledger = lab
    thread = "01234567-0123-4567-8901-012345678901"
    answers.remove(CRITIC)  # an economical run has no critic
    answers[0] = codex.Result(json.dumps({**EXPLORE, "verdict": "PROGRESS", "manuscript": ""}),
                              USAGE, searched=True, thread=thread)
    original = codex.execute
    options = []

    def observe(prompt, **kwargs):
        options.append(kwargs)
        return original(prompt, **kwargs)

    monkeypatch.setattr(codex, "execute", observe)
    run("attack", "Show x+0=x.", "--slug", "toy")
    run("resume", "toy", "--mode", "economical", "--budget", "30000")
    assert len(calls) == 1
    run("resume", "toy", "--mode", "economical")
    assert options[1]["thread"] == thread and len(calls) == 2
    run("verify", "toy")
    assert all(not o["thread"] and not o["persistent"] for o in options[2:])
    assert ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"


def test_call_daily_and_problem_guards(lab):
    run, calls, answers, _ = lab
    with pytest.raises(budget.Paused, match="max-calls"):
        run(*ATTACK, "40000", "--max-calls", "1")
    assert len(calls) == 1
    with pytest.raises(budget.Paused, match="daily ceiling"):
        run("resume", "toy", "--mode", "publication", "--daily-budget", "12000")
    with pytest.raises(budget.Paused, match="problem ceiling"):
        run("resume", "toy", "--mode", "publication", "--daily-budget", "50000", "--problem-budget", "12000")
    assert len(calls) == 1


def test_suspension_even_when_larger_budget_remains(lab):
    run, calls, answers, _ = lab
    answers[0] = codex.Result(json.dumps(SCREEN), dict(USAGE, input_tokens=19000), searched=True)
    with pytest.raises(budget.Paused, match="exceeded the prior estimate"):
        run(*ATTACK, "50000")
    assert len(calls) == 1


def test_symbolic_methods_and_exact_witnesses():
    from mitty.algebra import analyze
    for expression, domain, method in [
            ("x*(1-x)", "unit", "unit-box Bernstein"),
            ("x**3+y**3+z**3-3*x*y*z", "nonnegative", "weighted AM-GM"),
            ("x**2+y**2+z**2-x*y-y*z-z*x", "real", "weighted sum of squares")]:
        assert analyze({"lhs": expression, "domain": domain})["certificate"]["method"] == method
    assert analyze({"lhs": "x**2-y**2", "equalities": ["x-y"], "relation": "="})["reduced"] == "0"
    assert analyze({"lhs": "x**2", "derivative": "x", "rhs": "2*x", "relation": "="})["reduced"] == "0"
    assert analyze({"lhs": "x**2-y**2", "scale": "y"})["normalization"]["degree"] == 2
    assert analyze({"lhs": "1", "denominator": "x"})["value"] == "-1"
    assert analyze({"lhs": "x", "equalities": ["2*x+1"], "domain": "unit"})["result"] != "certified reduction"
    assert analyze({"lhs": "x", "equalities": ["x","x-1"]})["result"] == "inconsistent equalities"
    with pytest.raises(ValueError):
        analyze({"lhs": "__import__('os').getcwd()"})


def test_real_programme_reductions(tmp_path):
    from mitty import local
    from mitty.algebra import analyze_all
    records = workflow.script(ROOT, "ledger").load()
    count = 0
    for path in (ROOT / "examples/algebra").glob("*.json"):
        problem = ROOT / "problems" / path.stem
        rec = records[path.stem]
        text = workflow.script(ROOT, "statement_view").original(workflow.statement(problem, rec))
        spec = local.read_goals(ROOT, problem, text, rec)
        results = analyze_all(spec["goals"])
        assert all(r["result"] == "certified reduction" for r in results)
        count += len(results)
        if path.stem.startswith("kerr-de-sitter"):
            coeffs = results[-1]["certificate"]["coefficients"]
            assert len(coeffs) == 23 and all((i,j) != (3,0) and c > 0 for i,j,c in coeffs)
        assert not local.read_goals(ROOT, problem, "different statement", rec)["goals"]
    assert count == 7
