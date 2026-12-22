"""Issue #6: calibrated estimates, publication minimum, reviewer independence and small fixes."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

from mitty import algebra, budget, codex, evidence, local, tiers, workflow
from mitty.kernel import digest
from tests.test_worker_workflow import ATTACK, ROOT, lab  # noqa: F401  (lab is a fixture)

TABLE = tiers.estimates(tiers.load(ROOT))
# A cited ~1,500-character statement: fidelity also searches, so this is the costlier case.
REFERENCE = "Source: https://arxiv.org/abs/0000.00000\n" + "x" * 1460


def test_documented_budgets_cover_a_publication_run():
    minimum = budget.minimum_publication(REFERENCE, TABLE)
    examples = [line for line in (ROOT / "docs/RUNNING.md").read_text().splitlines()
                if "--mode publication" in line and line.lstrip().startswith("mitty ")]
    assert examples
    for line in examples:
        for flag in ("--budget", "--problem-budget", "--daily-budget"):
            for value in re.findall(flag + r" (\d+)", line):
                assert int(value) >= minimum, line


def test_minimum_counts_the_eight_turns_of_a_bare_round():
    legacy = budget.minimum_publication("x" * 1500)
    assert 97_000 < legacy < 99_000  # close to the figure in issue #6 under the smoke-based fallback
    calibrated = budget.minimum_publication("x" * 1500, TABLE)
    assert calibrated >= sum(TABLE[k] for k in ("screen", "recheck")) + TABLE["solve"] + 5 * TABLE["review"]
    assert budget.minimum_publication(REFERENCE, TABLE) > calibrated  # cited fidelity searches


def test_estimate_reads_the_table_with_fallback():
    prompt, schema = "p" * 300, {"type": "object"}
    size = (len(prompt) + len(json.dumps(schema)) + 2) // 3
    table = {"solve": 30_000, "review": 20_000, "screen": 40_000, "web": 40_000}
    assert budget.estimate(prompt, schema, False, "solve-2", table) == 30_000 + size
    assert budget.estimate(prompt, schema, False, "review-3", table) == 20_000 + size
    assert budget.estimate(prompt, schema, True, "fidelity", table) == 40_000 + size  # web floor
    legacy = budget.STARTUP + 1000 + size
    assert budget.estimate(prompt, schema, False, "fidelity", table) == legacy  # stage missing
    assert budget.estimate(prompt, schema, True, "lean", {}) == legacy + 1500
    assert budget.estimate(prompt, schema, False) == legacy  # legacy callers such as runner.py
    assert TABLE["solve"] == 30_000 and TABLE["review"] == 20_000 and TABLE["screen"] == 40_000


def fake_turns(monkeypatch, usage=None):
    seen = []

    def execute(prompt, **kwargs):
        seen.append(kwargs)
        return codex.Result(json.dumps({"verdict": "CORRECT", "report": "ok"}),
                            usage or {"input_tokens": 100, "output_tokens": 10, "cached_input_tokens": 0,
                                      "reasoning_output_tokens": 0})

    monkeypatch.setattr(codex, "execute", execute)
    monkeypatch.setattr(codex, "check_login", lambda: None)
    return seen


def ask(controller, stage, model=None, prompt="prompt"):
    from mitty import tasks
    _, schema, validate = tasks.contract(stage, {})
    return controller.ask(stage, prompt, schema, validate, model=model)


def test_observed_maximum_overrides_the_table(tmp_path, monkeypatch):
    fake_turns(monkeypatch, {"input_tokens": 60_000, "output_tokens": 1_000, "cached_input_tokens": 0,
                             "reasoning_output_tokens": 0})
    db = budget.open_store(tmp_path / "codex.sqlite3")
    controller = budget.Budget(db, "toy", 10**6, invocation=budget.Invocation(8, daily=10**6))
    controller.estimates = TABLE
    ask(controller, "review-1")
    first = db.execute("SELECT estimate FROM calls ORDER BY rowid").fetchone()[0]
    assert TABLE["review"] < first < 61_000
    controller.invocation.suspended = False
    ask(controller, "review-1", prompt="another")
    second = db.execute("SELECT estimate FROM calls ORDER BY rowid DESC").fetchone()[0]
    assert second == 61_000


def test_review_cache_key_changes_with_model_only_for_reviews(tmp_path, monkeypatch):
    seen = fake_turns(monkeypatch)
    db = budget.open_store(tmp_path / "codex.sqlite3")
    controller = budget.Budget(db, "toy", 10**6, invocation=budget.Invocation(8, daily=10**6))
    ask(controller, "review-1")
    ask(controller, "review-1")
    assert len(seen) == 1  # cached
    ask(controller, "review-1", model="other-model")
    assert len(seen) == 2 and seen[-1]["model"] == "other-model"
    keys = [r[0] for r in db.execute("SELECT key FROM calls ORDER BY rowid")]
    from mitty import tasks
    _, schema, _ = tasks.contract("review-1", {})
    assert keys[0] == digest(["prompt", schema, False, "high"])  # legacy key without a model
    assert keys[1] != keys[0]
    models = [r[0] for r in db.execute("SELECT model FROM calls ORDER BY rowid")]
    assert models == ["codex-default", "other-model"]


def test_override_reaches_cli_ledger_and_report(lab, tmp_path, monkeypatch):  # noqa: F811
    run, calls, answers, ledger = lab
    path = tmp_path / "mitty/models.json"
    policy = json.loads(path.read_text())
    policy["overrides"] = {"review-2": {"model": "alt-model", "reasoning_effort": "xhigh"}}
    path.write_text(json.dumps(policy))
    fake, options = codex.execute, []

    def observe(prompt, **kwargs):
        options.append(kwargs)
        return fake(prompt, **kwargs)

    monkeypatch.setattr(codex, "execute", observe)
    assert run(*ATTACK, "200000") == 0
    record = ledger.load()["toy"]
    assert record["status"] == "SOLVED_INFORMAL"
    review = options[-2]
    assert review["model"] == "alt-model" and review["effort"] == "xhigh"
    command = codex.build_command(tmp_path, **{k: review[k] for k in
                                               ("schema", "model", "effort", "web", "persistent", "thread")})
    assert command[command.index("--model") + 1] == "alt-model"
    assert 'model_reasoning_effort="xhigh"' in command
    assert all(o["model"] is None and o["effort"] in ("high", "medium") for o in options[:-2] + options[-1:])
    dispatch = {d["pass"]: d for d in record["dispatches"]}
    assert dispatch["review-2"]["model_used"] == "alt-model"
    assert dispatch["review-2"]["reasoning_effort"] == "xhigh"
    assert dispatch["review-1"]["model_used"] == "codex-default"
    report = (tmp_path / "problems/toy/verification-workers.md").read_text()
    assert "## review-2 — CORRECT\n\nModel `alt-model`, reasoning effort `xhigh`." in report
    evidence.check_paper(tmp_path / "problems/toy", record)


def test_shipped_policy_has_an_independent_reviewer():
    policy = tiers.load(ROOT)
    settings = {stage: tiers.settings(policy, stage, "verifier")
                for stage in ("review-1", "review-2", "review-3")}
    assert len(set(settings.values())) > 1


@pytest.mark.parametrize("override", [
    {"screen": {"model": "x"}},
    {"review-1": {"reasoning_effort": "medium"}},
    {"review-1": {"temperature": 1}},
    {"review-1": {"backend": "deepseek"}},
    {"review-1": {"model": "--sandbox=danger-full-access"}},
])
def test_overrides_cannot_lower_effort_or_inject_flags(tmp_path, override):
    policy = json.loads((ROOT / "mitty/models.json").read_text())
    policy["overrides"] = override
    (tmp_path / "mitty").mkdir()
    (tmp_path / "mitty/models.json").write_text(json.dumps(policy))
    with pytest.raises(ValueError):
        tiers.load(tmp_path)


def test_dry_run_reports_minimum_and_warns(lab, capsys):  # noqa: F811
    run, calls, _, ledger = lab
    run(*ATTACK, "40000", "--dry-run")
    out = capsys.readouterr()
    assert "publication minimum" in out.out
    assert "Warning: --budget 40000 is below the publication minimum" in out.err
    assert "--daily-budget" not in out.err  # no default daily ceiling
    run(*ATTACK, "400000", "--problem-budget", "1000", "--dry-run")
    out = capsys.readouterr()
    assert "--budget" not in out.err and "Warning: --problem-budget 1000" in out.err
    assert not calls and "toy" not in ledger.load()


def test_version_mismatch_warns(monkeypatch, capsys):
    replies = {"login": "Logged in using ChatGPT", "--version": "codex-cli 0.1.0"}
    monkeypatch.setattr(subprocess, "run", lambda args, **kw: subprocess.CompletedProcess(
        args, 0, replies[args[1]], ""))
    codex.check_login()
    assert "0.1.0 differs from the tested " + codex.TESTED_VERSION in capsys.readouterr().err
    replies["--version"] = "codex-cli " + codex.TESTED_VERSION
    codex.check_login()
    assert not capsys.readouterr().err


def test_default_priority_ignores_prepared_demos(tmp_path):
    (tmp_path / "examples/algebra").mkdir(parents=True)
    (tmp_path / "examples/algebra/demo.json").write_text("{}")
    demo = {"slug": "demo", "N": 1, "T": 1}
    sourced = {"slug": "sourced", "N": 1, "T": 1,
               "scout_record": {"source": "arXiv", "statement": "a numerical inequality"}}
    assert local.priority(tmp_path, demo) == 1
    assert local.priority(tmp_path, sourced) == 1
    assert local.priority(tmp_path, demo, prefer_prepared=True) == 2
    records = {r["slug"]: dict(r, status="OPEN") for r in (demo, sourced)}
    db = budget.open_store(tmp_path / "codex.sqlite3")
    assert workflow.queue(tmp_path, db, records, "", 2) == ["demo", "sourced"]
    assert workflow.queue(tmp_path, db, records, "", 2, prefer_prepared=True) == ["demo", "sourced"]


def test_priority_is_cubic_in_notability(tmp_path):
    famous = {"slug": "famous", "N": 4, "T": 0.05}
    footnote = {"slug": "footnote", "N": 1, "T": 0.9}
    assert local.priority(tmp_path, famous) == 3.2
    assert local.priority(tmp_path, footnote) == 0.9
    records = {r["slug"]: dict(r, status="OPEN") for r in (famous, footnote)}
    db = budget.open_store(tmp_path / "codex.sqlite3")
    assert workflow.queue(tmp_path, db, records, "", 2) == ["famous", "footnote"]


def test_missing_sympy_is_reported_clearly(monkeypatch):
    monkeypatch.setitem(sys.modules, "sympy", None)
    with pytest.raises(algebra.MissingSymPy, match="SymPy is not installed"):
        algebra.analyze_all([{"lhs": "x**2"}])


def test_algebra_subprocess_runs_from_the_checkout(tmp_path, monkeypatch):
    seen = {}

    def fake_run(args, **kwargs):
        seen.update(kwargs)
        return subprocess.CompletedProcess(args, 0, "[]", "")

    monkeypatch.setattr(local.subprocess, "run", fake_run)
    db = budget.open_store(tmp_path / "codex.sqlite3")
    assert local.experiments(db, tmp_path, [{"lhs": "x**2"}]) == []
    assert seen["cwd"] == tmp_path
    assert str(Path(algebra.__file__).resolve().parents[1]) in seen["env"]["PYTHONPATH"].split(":")


def test_uncapped_usage_is_recorded_without_pausing_on_estimates(tmp_path, monkeypatch):
    seen = fake_turns(monkeypatch, {"input_tokens": 310_000, "output_tokens": 10,
                                    "cached_input_tokens": 0, "reasoning_output_tokens": 0})
    db = budget.open_store(tmp_path / "codex.sqlite3")
    controller = budget.Budget(db, "toy", invocation=budget.Invocation(2))
    ask(controller, "review-1")
    ask(controller, "review-2")
    assert budget.account_usage(db, controller.account) == (620_020, 0)
    with pytest.raises(budget.Paused, match="max-calls"):
        ask(controller, "review-3")
    assert len(seen) == 2


def test_no_budget_is_temporary_and_preserves_unknown_turns(tmp_path, monkeypatch):
    fake_turns(monkeypatch)
    db = budget.open_store(tmp_path / "codex.sqlite3")
    first = budget.Budget(db, "toy", 10_000, invocation=budget.Invocation(1, daily=2, problem=3))
    db.execute("INSERT INTO calls(id,slug,stage,key,model,estimate,started) "
               "VALUES ('old','toy','review-1','key','model',123,?)", (budget.now().isoformat(),))
    ask(budget.Budget(db, "toy", invocation=budget.Invocation(1, no_budget=True)), "review-1")
    assert budget.account_usage(db, first.account) == (110, 1)
    assert db.execute("SELECT ceiling FROM daily").fetchone()[0] == 2
    assert db.execute("SELECT ceiling FROM problem_limits").fetchone()[0] == 3
    resumed = budget.Budget(db, "toy")
    assert resumed.limit == 10_000
    with pytest.raises(budget.Paused, match="Unmetered"):
        ask(resumed, "review-2")


def test_live_publication_without_token_flags(lab):  # noqa: F811
    run, calls, answers, ledger = lab
    run("attack", "--mode", "publication", "Show x+0=x.", "--slug", "toy")
    assert len(calls) == 8 and ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"
    with pytest.raises(ValueError, match="cannot be combined"):
        run("resume", "toy", "--mode", "publication", "--budget", "10", "--no-budget")
