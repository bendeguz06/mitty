# Mitty

Mitty is a research project on logic-first AI agents for symbolic reasoning. It builds on [Kogaion](https://github.com/TRBF/kogaion) for problem discovery, literature review and adversarial checking. Mitty adds a Lean workflow for mathematical and physical claims. A reviewer checks the translation of the original question, a solver proposes a proof, and Lean checks it against the reviewed statement.

## Follow a problem through the system

| Stage | Where it happens | What it produces |
| --- | --- | --- |
| Discover or submit | `mitty codex hunt` or `attack` or the Claude Code skills, `ORCHESTRATOR.md`, `plugin/` | A problem directory with the statement, literature and attempts |
| Review and freeze | `mitty research fingerprint` and `freeze` | A reviewed Lean target tied to its assumptions, imports and environment |
| Retrieve and verify | `mitty research context` and `verify` | Ranked local or library premises, a kernel-checked theorem and its axiom and dependency records |
| Reuse and report | `mitty research export`, `problems/`, `ledger.jsonl` | Replayable Lean source, per-problem evidence and a research history |

Run Codex from the checkout with its usual CLI login. Supply the original statement as an argument or on standard input.

```sh
codex login status
python3 -m mitty codex attack - < conjecture.txt
python3 -m mitty codex hunt resume
```

Both Codex and Claude Code use the roles in `plugin/agents/` and the research workflow in `ORCHESTRATOR.md`. For Claude Code, start `claude` and use `/attack` or `/hunt`. The deterministic examples below run without a model account. See [CLI options, output and cancellation](docs/RUNNING.md#codex-cli).

## Run the first proof

Install Python 3.10+ and [elan](https://github.com/leanprover/elan), then run from the repository root. The inherited Kogaion scientific tools require Python 3.12+.

```sh
elan toolchain install "$(cat lean-toolchain)"
python3 scripts/demo_reuse.py .mitty/demo
python3 -m mitty research --store .mitty/demo/research.sqlite3 show empty-payload
```

The first worker proves a cancellation lemma. The second retrieves it and uses it to prove a statement about packet lengths. The demo writes the proof dependencies to `.mitty/demo/evidence.json` and exports Lean source under `.mitty/demo/lean/`.

## Verify a physics result

This example asks whether an ideal one-dimensional spring exerts a restoring force proportional to displacement. The reviewed target quantifies over the oscillator model, which supplies positive mass and stiffness. The selected Physlib release calls its modules `PhysLean`.

```sh
(cd mitty/environment && lake exe cache get && lake build PhysLean.ClassicalMechanics.HarmonicOscillator.Basic)
python3 -m mitty research doctor
fp=$(python3 -m mitty research freeze examples/physics/spring-force.target.json examples/physics/spring-force.review.json)
python3 -m mitty research context spring-force "$fp" --query 'HarmonicOscillator force_eq_linear' --limit 1 > .mitty/spring-context.json
```

Use `jq` to submit the theorem returned by that search as a one-step proof. The verifier checks the proof, records its actual dependencies and exports the declaration for replay.

```sh
jq '{fingerprint, offer, premises: [], steps: ["exact " + .premises[0].name]}' .mitty/spring-context.json > .mitty/spring-candidate.json
python3 -m mitty research verify spring-force .mitty/spring-candidate.json
python3 -m mitty research export "$fp" .mitty/spring-lean
```

The expected direct dependency is `ClassicalMechanics.HarmonicOscillator.force_eq_linear`. You can supply a different reviewed target and import the modules it needs. See [running a research session](docs/RESEARCH.md) and [upgrading Lean and the libraries together](docs/COMPATIBILITY.md).

## Run a problem sheet with a model

The sheet CLI stores one sheet, its agents and their outputs in a local SQLite lab. Choose a fresh lab path. The Codex provider uses your CLI login and configured model. Supply `--model NAME` to override it for one agent. Markdown, text and LaTeX work directly. Text-based PDFs require Poppler's `pdftotext`.

```sh
python3 -m mitty --lab exercises.lab init examples/sheet.md
python3 -m mitty --lab exercises.lab add-agent Ada --role formalizer --provider codex
python3 -m mitty --lab exercises.lab show
python3 -m mitty --lab exercises.lab run --profile physlib
```

The existing HTTP providers also accept named models, for example `--provider openai --model "$OPENAI_MODEL"` with `OPENAI_API_KEY` set.

The sheet profile guides the agent's drafts. Choose `auto` for per-goal guidance, `mathlib` for mathematical reasoning or `physlib` for physical models and assumptions. Research verification uses the imports in the reviewed target. Use `results RUN_ID` to read a sheet run and `trace RUN_ID` to inspect its propositional proof checks.

## Mitty research scoreboard

The scoreboard comes from [Mitty’s ledger](ledger.jsonl). See the [current queue](STATUS.md) and the [proof and six supporting lemmas](CHECKPOINT-2026-12-04.md). On a fresh checkout, [restore the checkpoint store](CHECKPOINT-2026-12-04.md#5-how-to-resume) before regenerating the report. Kogaion’s [original ledger](archive/kogaion/ledger.jsonl) is archived with its upstream attribution and [MIT license](LICENSE).
<!-- scoreboard:start -->
| status | problem | result | verification |
|---|---|---|---|
| SOLVED_FORMAL | [`myers-perry-single-spin-thermo-volumetric-inequality`](problems/myers-perry-single-spin-thermo-volumetric-inequality/) | The single-spin Myers–Perry thermo-volumetric bound in arXiv:2609.14108v1 fails at D=6, r₊=1, a=10, where 101⁵ < 2626³ | Lean 4 kernel |
<!-- scoreboard:end -->
