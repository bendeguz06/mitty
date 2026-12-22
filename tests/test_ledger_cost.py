import sys, pathlib
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import ledger


@pytest.fixture
def led(tmp_path, monkeypatch):
    monkeypatch.setattr(ledger, "LEDGER", str(tmp_path / "ledger.jsonl"))
    monkeypatch.setattr(ledger, "STATUS", str(tmp_path / "STATUS.md"))
    ledger.upsert({"slug": "p", "status": "OPEN", "N": 3, "T": 0.5})
    return tmp_path


def test_dispatches_accumulate_without_overwriting(led):
    ledger.upsert({"slug": "p", "agent": "scout", "model_used": "sonnet", "tokens_in": 100, "tokens_out": 20})
    ledger.upsert({"slug": "p", "agent": "solver", "model_used": "opus", "tokens": 1000, "escalated": True})
    r = ledger.load()["p"]
    assert r["status"] == "OPEN" and "agent" not in r and len(r["dispatches"]) == 2
    table = ledger.cost("p")
    assert "| solver |  | opus | 1 | 1000 | 1 | 0 |" in table and "| **total** | | | 2 | 1120 | 1 | 0 |" in table
    ledger.status()
    status = (led / "STATUS.md").read_text()
    assert "| p | OPEN | 3 | 0.5 | 13.5 | 1120 |" in status and "Token use by role/model" in status


def test_dispatch_needs_agent_and_model(led):
    with pytest.raises(ValueError):
        ledger.upsert({"slug": "p", "tokens": 5})


def test_shadow_agreement_and_promotion(led):
    ledger.upsert({"slug": "p", "agent": "lit-checker", "pass": "triage", "model_used": "opus", "verdict": "SOLVED"})
    ledger.upsert({"slug": "p", "agent": "lit-checker", "pass": "triage", "model_used": "haiku", "verdict": "OPEN", "shadow": True})
    ledger.upsert({"slug": "p", "agent": "lit-checker", "pass": "triage", "model_used": "sonnet", "verdict": "SOLVED", "shadow": True})
    out = ledger.shadow()
    assert "| lit-checker | triage | haiku | 1 | 0% | 1 | no |" in out
    assert "| lit-checker | triage | sonnet | 1 | 100% | 0 | yes |" in out
    assert "p: OPEN vs SOLVED" in out
