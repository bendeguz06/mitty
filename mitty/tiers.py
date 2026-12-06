"""Backend-neutral model tiers for lab roles (plugin/models.json)."""
import json
from pathlib import Path

TIERS = ("heavy", "standard", "light")


def load(root):
    policy = json.loads((Path(root) / "plugin" / "models.json").read_text(encoding="utf-8"))
    for role, tier in policy["roles"].items():
        if tier not in TIERS:
            raise ValueError(f"plugin/models.json: role {role} has unknown tier {tier}.")
    for backend, table in policy["backends"].items():
        if set(table) != set(TIERS):
            raise ValueError(f"plugin/models.json: backend {backend} must map exactly {', '.join(TIERS)}.")
    return policy

