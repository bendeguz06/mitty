"""The backend-neutral tier table and the Claude Code frontmatter must agree."""
import re
from pathlib import Path

import pytest

from mitty import tiers

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / "plugin" / "agents"


def frontmatter_model(path):
    match = re.search(r"^---\n.*?^model:\s*(\S+)\s*$.*?^---$", path.read_text(), re.S | re.M)
    assert match, f"{path.name} has no model: line"
    return match.group(1)


def test_every_role_has_a_tier_and_matches_claude_frontmatter():
    policy = tiers.load(ROOT)
    files = {path.stem: path for path in AGENTS.glob("*.md")}
    assert set(files) == set(policy["roles"])
    claude = policy["backends"]["claude-code"]
    for role, tier in policy["roles"].items():
        assert frontmatter_model(files[role]) == claude[tier]["model"], role


def test_judgement_roles_stay_heavy():
    roles = tiers.load(ROOT)["roles"]
    for role in ("solver", "verifier", "formalizer", "lit-checker"):
        assert roles[role] == "heavy"


def test_dispatch_table_and_overrides():
    policy = tiers.load(ROOT)
    text = tiers.dispatch_table(policy, "codex", tiers.parse_overrides(["heavy=big"]))
    assert "- heavy: model=big, reasoning_effort=high" in text
    assert "verifier=heavy" in text and "Light tasks" in text
    for bad in (["heavy"], ["tiny=x"], ["light="]):
        with pytest.raises(ValueError):
            tiers.parse_overrides(bad)
