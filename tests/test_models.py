"""The live policy only uses Codex and preserves research judgment effort."""
import json
from pathlib import Path

import pytest

from mitty import tiers
from mitty.pipeline import ROLES

ROOT = Path(__file__).resolve().parents[1]


def test_only_screening_uses_a_lower_tier():
    policy = tiers.load(ROOT)
    assert set(policy["backends"]) == {"codex"}
    assert policy["passes"] == {"screen": "standard"}
    for role in {*ROLES.values(), "verifier"}:
        assert policy["roles"][role] == "heavy"
    assert policy["backends"]["codex"]["heavy"]["reasoning_effort"] == "high"


def test_external_backends_rejected(tmp_path):
    policy = tiers.load(ROOT)
    policy["backends"]["other"] = {}
    (tmp_path / "plugin").mkdir()
    (tmp_path / "plugin/models.json").write_text(json.dumps(policy))
    with pytest.raises(ValueError, match="Only Codex"):
        tiers.load(tmp_path)
