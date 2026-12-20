"""Models and reasoning effort per worker backend, per-pass reviewer overrides and turn estimates."""
import json
import re
from pathlib import Path

JUDGMENT = ("high", "xhigh", "max")
MODEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,79}")


def load(root):
    policy = json.loads((Path(root) / "mitty" / "models.json").read_text(encoding="utf-8"))
    table = policy["backends"]
    if not table or not set(table) <= {"codex", "claude"}:
        raise ValueError("Only the codex and claude backends are enabled")
    if policy["passes"] != {"screen": "standard"} or set(policy["roles"].values()) != {"heavy"}:
        raise ValueError("Only screening may use a lower reasoning tier")
    for tiers in table.values():
        if tiers["heavy"]["reasoning_effort"] != "high" or tiers["standard"]["reasoning_effort"] != "medium":
            raise ValueError("Expected high judgment effort and medium screening effort")
    for stage, override in policy.setdefault("overrides", {}).items():
        if stage == "screen" or not isinstance(override, dict) or not override \
                or not set(override) <= {"backend", "model", "reasoning_effort"}:
            raise ValueError(f"Override for {stage} may set only backend, model and reasoning_effort")
        if override.get("backend", next(iter(table))) not in table:
            raise ValueError(f"Unknown backend for {stage}")
        if "reasoning_effort" in override and override["reasoning_effort"] not in JUDGMENT:
            raise ValueError("A pass override may only keep or raise judgment effort")
    models = [entry["model"] for entry in [*policy["overrides"].values(),
                                           *(tier for tiers in table.values() for tier in tiers.values())]
              if "model" in entry]
    if not all(isinstance(model, str) and MODEL.fullmatch(model) for model in models):
        raise ValueError("Invalid model name")
    estimates(policy)
    return policy


def estimates(policy):
    """The per-stage baseline table without its comment keys."""
    table = {k: v for k, v in policy.get("estimates", {}).items() if not k.startswith("_")}
    if not all(type(v) is int and v > 0 for v in table.values()):
        raise ValueError("Estimates must be positive token counts")
    return table


def settings(policy, stage, role, backend="codex", model=None):
    """Return (backend, model or None, reasoning effort) for one pass.

    `model` is the user's --model for `backend`. It never reaches a pass moved to the other backend."""
    override = policy.get("overrides", {}).get(stage, {})
    used = override.get("backend", backend)
    tier = policy["backends"][used][policy["passes"].get(stage, policy["roles"][role])]
    model = override.get("model") or (model if used == backend else None) or tier.get("model")
    return used, model, override.get("reasoning_effort", tier["reasoning_effort"])
