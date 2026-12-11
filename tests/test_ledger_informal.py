"""Paper-first pipeline: SOLVED_INFORMAL needs full paper evidence; TRIVIAL needs the probe sketch."""
import json, pathlib, subprocess, sys

import pytest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import ledger  # noqa: E402

LINT = ROOT / "scripts" / "lint_ledger.py"


@pytest.fixture
def lab(tmp_path, monkeypatch):
    monkeypatch.setattr(ledger, "ROOT", str(tmp_path))
    monkeypatch.setattr(ledger, "LEDGER", str(tmp_path / "ledger.jsonl"))
    monkeypatch.setattr(ledger, "STATUS", str(tmp_path / "STATUS.md"))
    d = tmp_path / "problems" / "toy"
    d.mkdir(parents=True)
    (d / "statement.md").write_text("s")
    ledger.upsert({"slug": "toy", "status": "OPEN"})
    return tmp_path


def verifiers(n, verdict="CORRECT"):
    for _ in range(n):
        ledger.upsert({"slug": "toy", "agent": "verifier", "model_used": "opus", "verdict": verdict})


def recheck():
    ledger.upsert({"slug": "toy", "agent": "lit-checker", "pass": "recheck", "model_used": "opus", "verdict": "NOVEL"})


def files(lab):
    (lab / "problems/toy/verification.md").write_text("v")
    (lab / "problems/toy/writeup.tex").write_text("w")


SOLVED = {"slug": "toy", "status": "SOLVED_INFORMAL", "result_summary": "r", "verification_level": "3 verifiers"}


def test_informal_needs_files(lab):
    verifiers(3); recheck()
    with pytest.raises(ValueError, match="writeup.tex"):
        ledger.upsert(dict(SOLVED))


def test_informal_needs_three_correct_verifiers(lab):
    files(lab); recheck(); verifiers(2); verifiers(1, "GAP")
    ledger.upsert({"slug": "toy", "agent": "verifier", "model_used": "sonnet", "verdict": "CORRECT", "shadow": True})
    with pytest.raises(ValueError, match="have 2"):
        ledger.upsert(dict(SOLVED))


def test_informal_needs_novelty_recheck(lab):
    files(lab); verifiers(3)
    with pytest.raises(ValueError, match="recheck"):
        ledger.upsert(dict(SOLVED))


def test_informal_accepted_with_full_evidence(lab):
    files(lab); verifiers(3); recheck()
    ledger.upsert(dict(SOLVED))
    assert ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"
    ledger.status()
    assert "mitty formalize" in (lab / "STATUS.md").read_text()
    (lab / "ORCHESTRATOR.md").write_text("x")
    assert subprocess.run([sys.executable, str(LINT), str(lab)], capture_output=True).returncode == 0


def test_trivial_needs_probe(lab):
    ledger.upsert({"slug": "toy", "status": "TRIVIAL", "note": "probe: TRIVIAL"})
    (lab / "ORCHESTRATOR.md").write_text("x")
    r = subprocess.run([sys.executable, str(LINT), str(lab)], capture_output=True, text=True)
    assert r.returncode == 1 and "probe.md" in r.stdout
    (lab / "problems/toy/probe.md").write_text("VERDICT: TRIVIAL")
    assert subprocess.run([sys.executable, str(LINT), str(lab)], capture_output=True).returncode == 0


def test_residual_result_needs_settles_original(lab):
    files(lab); verifiers(3); recheck()
    ledger.upsert({"slug": "toy", "residual": "the n >= 4 case"})
    with pytest.raises(ValueError, match="settles_original"):
        ledger.upsert(dict(SOLVED))
    ledger.upsert(dict(SOLVED, settles_original=True))
    assert ledger.load()["toy"]["status"] == "SOLVED_INFORMAL"


def test_lint_residual_section_and_parent(lab):
    (lab / "ORCHESTRATOR.md").write_text("x")
    ledger.upsert({"slug": "toy", "residual": "the n >= 4 case", "parent": "ghost"})
    r = subprocess.run([sys.executable, str(LINT), str(lab)], capture_output=True, text=True)
    assert "## Residual" in r.stdout and "ghost" in r.stdout
    (lab / "problems/toy/statement.md").write_text("s\n\n## Residual (as of 2026-12-11)\nn >= 4\n")
    ledger.upsert({"slug": "toy", "parent": "toy"})
    assert subprocess.run([sys.executable, str(LINT), str(lab)], capture_output=True).returncode == 0


def test_probe_calibration(lab):
    assert "no prober dispatches" in ledger.probe_calibration()
    ledger.upsert({"slug": "toy", "agent": "prober", "pass": "probe", "model_used": "opus", "verdict": "TRIVIAL T=0.9"})
    ledger.upsert({"slug": "toy", "status": "STALLED"})
    out = ledger.probe_calibration()
    assert "| TRIVIAL |" in out and "stalled 0.90" in out and "toy: now STALLED" in out
