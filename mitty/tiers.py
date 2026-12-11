"""OpenAI reasoning effort for research judgments and screening."""
import json
from pathlib import Path


def load(root):
    policy = json.loads((Path(root) / "plugin" / "models.json").read_text(encoding="utf-8"))
    if set(policy["backends"]) != {"codex"}:
        raise ValueError("Only Codex is enabled")
    if policy["passes"] != {"screen": "standard"} or set(policy["roles"].values()) != {"heavy"}:
        raise ValueError("Only screening may use a lower reasoning tier")
    table = policy["backends"]["codex"]
    if table["heavy"]["reasoning_effort"] != "high" or table["standard"]["reasoning_effort"] != "medium":
        raise ValueError("Expected high judgment effort and medium screening effort")
    return policy
