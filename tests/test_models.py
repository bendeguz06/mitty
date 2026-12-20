"""Live workers run on Codex or Claude Code subscriptions and keep research judgment effort."""
import json
from pathlib import Path

import pytest

from mitty import tiers
from mitty.pipeline import ROLES

ROOT = Path(__file__).resolve().parents[1]


def test_only_screening_uses_a_lower_tier():
    policy = tiers.load(ROOT)
    assert set(policy["backends"]) == {"codex", "claude"}
    assert policy["passes"] == {"screen": "standard"}
    for role in {*ROLES.values(), "verifier"}:
        assert policy["roles"][role] == "heavy"
    for table in policy["backends"].values():
        assert table["heavy"]["reasoning_effort"] == "high"


def test_backend_model_and_override_resolution():
    policy = tiers.load(ROOT)
    policy["overrides"] = {"review-3": {"backend": "claude"}}
    assert tiers.settings(policy, "review-1", "verifier") == ("codex", None, "high")
    assert tiers.settings(policy, "review-1", "verifier", "codex", "gpt-x") == ("codex", "gpt-x", "high")
    # A --model meant for Codex never reaches the reviewer on Claude.
    assert tiers.settings(policy, "review-3", "verifier", "codex", "gpt-x") == ("claude", "opus", "high")
    assert tiers.settings(policy, "screen", "lit-checker", "claude") == ("claude", "sonnet", "medium")


def test_external_backends_rejected(tmp_path):
    policy = tiers.load(ROOT)
    policy["backends"]["other"] = {}
    (tmp_path / "mitty").mkdir()
    (tmp_path / "mitty/models.json").write_text(json.dumps(policy))
    with pytest.raises(ValueError, match="Only the codex and claude"):
        tiers.load(tmp_path)
