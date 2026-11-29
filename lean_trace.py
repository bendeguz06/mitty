"""Kernel replay for a small propositional proof-certificate format."""
import json
import re
import subprocess
from pathlib import Path

TOOLCHAIN = Path(__file__).with_name("lean-toolchain").read_text().strip()
PROMPT = """
When proposing logical steps, append one fenced mitty-trace JSON object per goal,
using this example format:
```mitty-trace
{"part":"1","goal":"Q","hypotheses":{"h1":"P","h2":"P → Q"},"steps":[{"rule":"modus ponens","claim":"Q","apply":["h2","h1"]}]}
```
Use uppercase single-letter propositional atoms, parentheses, →, ↔, ∨, ∧, ¬.
Each apply list is a proof function followed by arguments, drawn from hypotheses
(h plus digits), earlier steps (s1, s2, ...), or And.intro, And.left, And.right,
Or.inl, Or.inr, Iff.mp, Iff.mpr, False.elim. The last step must prove the goal.
Explain atom meanings in the draft. Leave unsupported steps as textual proposals.
"""
CONSTANTS = {"And.intro", "And.left", "And.right", "Or.inl", "Or.inr",
             "Iff.mp", "Iff.mpr", "False.elim"}


def proposition(value):
    if not isinstance(value, str) or len(value) > 512:
        raise ValueError("Invalid proposition")
    tokens = re.findall(r"[A-Z]|[()→↔∨∧¬]", value)
    # Only single-letter atoms and the listed connectives are supported.
    if not tokens or "".join(tokens) != "".join(value.split()):
        raise ValueError("Unsupported proposition syntax")
    return " ".join(tokens)


def replay(cert, policy):
    goal = proposition(cert["goal"])
    hypotheses = cert["hypotheses"]
    steps = cert["steps"]
    if not isinstance(hypotheses, dict) or len(hypotheses) > 64 or not isinstance(steps, list) or not 1 <= len(steps) <= 64:
        raise ValueError("Expected a bounded context and 1–64 steps")
    known = set(CONSTANTS)
    context = []
    for name, value in hypotheses.items():
        if not re.fullmatch(r"h[0-9]+", name):
            raise ValueError("Invalid hypothesis name")
        context.append(f"({name} : {proposition(value)})")
        known.add(name)
    lines = []
    report = []
    claims = [proposition(step["claim"]) for step in steps]
    atoms = sorted(set(re.findall("[A-Z]", " ".join([goal, *context, *claims]))))
    if atoms:
        context.insert(0, "(" + " ".join(atoms) + " : Prop)")
    for number, (step, claim) in enumerate(zip(steps, claims), 1):
        terms = step["apply"]
        if not isinstance(terms, list) or not 1 <= len(terms) <= 32 or any(t not in known for t in terms):
            raise ValueError(f"Unknown proof reference at step {number}")
        lines.append(f"  have s{number} : {claim} := {' '.join(terms)}")
        known.add(f"s{number}")
        report.append({"step": number, "rule": step["rule"], "claim": claim, "apply": terms})
        final = number == len(steps)
        if final or policy == "each":
            target = goal if final else claim
            source = f"theorem certificate {' '.join(context)} : {target} := by\n"
            source += "\n".join(lines) + f"\n  exact s{number}\n"
            proc = subprocess.run(["lean", "+" + TOOLCHAIN, "--stdin"], input=source,
                                  text=True, capture_output=True, timeout=15)
            if proc.returncode:
                return {"status": "rejected", "steps": report, "checkpoint": number,
                        "diagnostic": (proc.stdout + proc.stderr)[:1600]}
    return {"status": "kernel-checked", "steps": report}


def inspect_traces(body, policy):
    records = []
    for raw in re.findall(r"^```mitty-trace\s*\n(.*?)^```", body, re.M | re.S):
        try:
            cert = json.loads(raw)
            records.append({"part": cert["part"], **replay(cert, policy)})
        except (OSError, subprocess.TimeoutExpired) as exc:
            records.append({"status": "checker-unavailable", "reason": str(exc)})
        except (KeyError, TypeError, ValueError) as exc:
            records.append({"status": "invalid-trace", "reason": str(exc)})
    return records
