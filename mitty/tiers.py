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


def dispatch_table(policy, backend, overrides=None):
    """Return markdown instructions telling an orchestrator which model each dispatch uses."""
    table = {tier: dict(spec) for tier, spec in policy["backends"][backend].items()}
    for tier, model in (overrides or {}).items():
        table[tier]["model"] = model
    def spec(tier):
        return ", ".join(f"{key}={value}" for key, value in table[tier].items())
    lines = [f"- {tier}: {spec(tier)}" for tier in TIERS]
    roles = ", ".join(f"{role}={tier}" for role, tier in policy["roles"].items())
    return "\n".join([
        "Model tiers (plugin/models.json, ORCHESTRATOR.md section 7):",
        *lines,
        f"Default tier per role: {roles}.",
        "Never below heavy: " + "; ".join(policy["never_below_heavy"]) + ".",
        "Light tasks (dispatch the closest role at the light tier; do not spend the "
        "orchestrator's own context on them): " + "; ".join(policy["light_tasks"]) + ".",
        "Raise a tier whenever a task is harder than its role's default. Lower one only "
        "for the light tasks listed, never for the never-below-heavy list.",
    ])


def parse_overrides(items):
    overrides = {}
    for item in items or ():
        tier, sep, model = item.partition("=")
        if not sep or tier not in TIERS or not model.strip():
            raise ValueError(f"--tier expects heavy=MODEL, standard=MODEL or light=MODEL, not {item!r}.")
        overrides[tier] = model.strip()
    return overrides
