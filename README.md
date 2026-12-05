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

The scoreboard comes from [Mitty’s ledger](ledger.jsonl). See the [current queue](STATUS.md) and the checkpoints for [2026-12-04](CHECKPOINT-2026-12-04.md) and [2026-12-05](CHECKPOINT-2026-12-05.md). On a fresh checkout, [restore the research store](CHECKPOINT-2026-12-05.md#2-research-store) before regenerating the report. Kogaion’s [original ledger](archive/kogaion/ledger.jsonl) is archived with its upstream attribution and [MIT license](LICENSE).
<!-- scoreboard:start -->
| status | problem | result | verification |
|---|---|---|---|
| SOLVED_FORMAL | [`kerr-newman-hod-orbital-period-bound`](problems/kerr-newman-hod-orbital-period-bound/) | Hod's lower bound T >= 4πM on light-speed orbital periods, conjectured for Kerr–Newman by Peng (arXiv:2503.21218, numerical evidence only), holds for every Kerr–Newman black hole and every positive root of Peng's period  | Lean 4 kernel |
| SOLVED_FORMAL | [`kerr-newman-lyapunov-entropy-bound`](problems/kerr-newman-lyapunov-entropy-bound/) | The Giataganas–Kehagias–Riotto bound λ² <= π/(4S) for the outer photon ring (arXiv:2403.10605, numerical evidence only) holds for every Kerr–Newman black hole, and so does the sharp bound λ² <= 4π/(27S), saturated only b | Lean 4 kernel |
| SOLVED_FORMAL | [`myers-perry-single-spin-thermo-volumetric-inequality`](problems/myers-perry-single-spin-thermo-volumetric-inequality/) | The single-spin Myers–Perry thermo-volumetric bound in arXiv:2609.14108v1 fails at D=6, r₊=1, a=10, where 101⁵ < 2626³ | Lean 4 kernel |
| PARTIAL | [`horak-rosa-extended-petersen-class-1`](problems/horak-rosa-extended-petersen-class-1/) | Horak-Rosa (as restated in arXiv:2411.10046, problem hahn1): every extended Petersen graph XP(4k+1,S), S any k-subset of {1..2k}, is Class 1 - verified for all k = 2..11 (every S; explicit (2k+1)-edge-colouring certifica | independent verifiers |
| PARTIAL | [`kamatchi-arumugam-distance-antimagic`](problems/kamatchi-arumugam-distance-antimagic/) | Kamatchi-Arumugam distance antimagic conjecture (graph distance antimagic iff no two vertices share an open neighbourhood) verified for every twin-free graph of order <= 10 (10,014,882 at n=10, counts = OEIS A004110) and | independent verifiers |
<!-- scoreboard:end -->
