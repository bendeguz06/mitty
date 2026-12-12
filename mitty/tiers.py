"""OpenAI reasoning effort, per-pass reviewer overrides and turn estimates."""
import json
import re
from pathlib import Path

JUDGMENT = ("high", "xhigh", "max")
MODEL = re.compile(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,79}")


def load(root):
    policy = json.loads((Path(root) / "plugin" / "models.json").read_text(encoding="utf-8"))
    if set(policy["backends"]) != {"codex"}:
        raise ValueError("Only Codex is enabled")
    if policy["passes"] != {"screen": "standard"} or set(policy["roles"].values()) != {"heavy"}:
        raise ValueError("Only screening may use a lower reasoning tier")
    table = policy["backends"]["codex"]
    if table["heavy"]["reasoning_effort"] != "high" or table["standard"]["reasoning_effort"] != "medium":
        raise ValueError("Expected high judgment effort and medium screening effort")
    for stage, override in policy.setdefault("overrides", {}).items():
        if stage == "screen" or not isinstance(override, dict) or not override \
                or not set(override) <= {"model", "reasoning_effort"}:
            raise ValueError(f"Override for {stage} may set only model and reasoning_effort")
        if "reasoning_effort" in override and override["reasoning_effort"] not in JUDGMENT:
            raise ValueError("A pass override may only keep or raise judgment effort")
        if "model" in override and not (isinstance(override["model"], str) and MODEL.fullmatch(override["model"])):
            raise ValueError(f"Invalid model name for {stage}")
    estimates(policy)
    return policy


def estimates(policy):
    """The per-stage baseline table without its comment keys."""
    table = {k: v for k, v in policy.get("estimates", {}).items() if not k.startswith("_")}
    if not all(type(v) is int and v > 0 for v in table.values()):
        raise ValueError("Estimates must be positive token counts")
    return table


def settings(policy, stage, role):
    """Return (model or None, reasoning effort) for one pass."""
    tier = policy["passes"].get(stage, policy["roles"][role])
    override = policy.get("overrides", {}).get(stage, {})
    effort = override.get("reasoning_effort", policy["backends"]["codex"][tier]["reasoning_effort"])
    return override.get("model"), effort
