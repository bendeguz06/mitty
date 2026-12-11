# Mitty for Codex

Mitty runs a local mathematics and physics research queue using OpenAI Codex with your ChatGPT login. Python schedules the work, checks costs, tests polynomial identities and builds the manuscript. Codex searches the literature, proposes proofs and reviews them in separate sessions.

## Start here

Run from the checkout root on Linux, macOS or WSL with Python 3.10+, Codex CLI and pdflatex. This branch was developed against Codex CLI 0.177.1. The scientific toolchain and Lean are optional for paper research. See [installation](INSTALL.md) for the full setup.

```sh
codex login status
python3 -m mitty status
python3 -m mitty hunt --dry-run --budget 20000
python3 -m mitty benchmark
```

These commands make no model calls. If needed, run `codex login` and choose ChatGPT.
Use `python3 -m mitty` in place of `mitty` below, or install the CLI with `python3 -m pip install -e .` in your virtual environment.

On a fresh clone, restore historical proof evidence before writing the ledger. Skip this if the local research store already exists.

```sh
python3 scripts/restore_research_store.py backups/research-store-2026-12-10.sql.xz
```

## Run research

```sh
mitty hunt --limit 2 --budget 20000
mitty attack - --slug my-problem --budget 10000 < statement.md
mitty cost my-problem
mitty resume my-problem --budget 15000
mitty verify my-problem
mitty paper my-problem
```

- `hunt` ranks the existing local queue, including unmaterialized scout records. Filter with `--match TEXT`. Each new hunt starts a separate shared budget. Resume an existing job by slug.
- `attack` also accepts a quoted statement. Include the exact claim and source. An optional `--source-key erdos:123` enables cited negative verdict reuse. Omit `--slug` for a stable identifier.
- `--budget` sets an **absolute account ceiling**. Raising 10,000 to 15,000 adds 5,000. A new research account requires an explicit limit. Resuming without the flag keeps the existing limit. Use `--model NAME` to select an available OpenAI model for new calls.
- Codex reports usage after each turn. A single turn can overshoot. Tokens are a research metric and cannot predict subscription usage exactly. The controller starts no further calls once the estimate exceeds the allowance. No API key fallback is enabled.
- On missing telemetry, inspect `mitty cost`. Reconcile the interrupted job with `mitty resume SLUG --account-unknown TOKENS` using the actual charge or a conservative allowance. This resumes work immediately if the remaining ceiling permits it. Back up `.mitty/codex.sqlite3` with the checkout to retain accounting and cached work.
- `verify` checks `problems/SLUG/codex/candidate.tex` or an existing `writeup.tex`. After an objection, revise the candidate before retrying. Changed inputs receive new reviews. A differing writeup is preserved.
- `paper` compiles an already verified manuscript and collects evidence under `.mitty/publications/SLUG/`. Check proofs, citations, authorship and venue requirements yourself. Nothing is submitted externally.
- For optional Lean verification, [freeze a reviewed target](docs/RESEARCH.md) and run `mitty formalize SLUG --budget TOTAL`. Supply `--candidate FILE` to verify local proof steps without a Codex turn.

The standalone legacy sheet command `mitty run --budget TOTAL` uses the same ChatGPT-only transport. Its allowance applies to one sheet run, separately from the persistent research queue.

## What counts as a result

A complete claim needs a fidelity match, a fresh novelty search and three independent correct reviews. Narrower results are PARTIAL. The Lean kernel alone can authorize SOLVED_FORMAL for the current whole-problem target. See [the workflow](ORCHESTRATOR.md) and [the ledger](ledger.jsonl).

The **100× target** for the CCLP paper stages is at most 5,205 tokens against 520,577 recorded tokens. This excludes exploratory computation and earlier Lean target review. The historical Kerr–Newman result mixed formal and paper work. `mitty benchmark` reports each baseline separately, plus observed spending per result on new submissions and existing work. A cached rerun or simulated test does not establish a speedup.

## Try the verifier without a model

These examples run locally without a model session.

### A physics proof

Does an ideal one-dimensional spring exert a restoring force proportional to displacement? The reviewed target quantifies over Physlib's harmonic oscillator model, which supplies positive mass and stiffness. The pinned Physlib release calls its modules `PhysLean`.

```sh
(cd mitty/environment && lake exe cache get && lake build PhysLean.ClassicalMechanics.HarmonicOscillator.Basic)
python3 -m mitty research doctor
fp=$(python3 -m mitty research freeze examples/physics/spring-force.target.json examples/physics/spring-force.review.json)
python3 -m mitty research context spring-force "$fp" --query 'HarmonicOscillator force_eq_linear' --limit 1 > .mitty/spring-context.json
```

Use `jq` to submit the retrieved theorem as a one-step proof. The verifier checks the proof, records its actual dependencies and exports the declaration for replay.

```sh
jq '{fingerprint, offer, premises: [], steps: ["exact " + .premises[0].name]}' .mitty/spring-context.json > .mitty/spring-candidate.json
python3 -m mitty research verify spring-force .mitty/spring-candidate.json
python3 -m mitty research export "$fp" .mitty/spring-lean
```

The expected direct dependency is `ClassicalMechanics.HarmonicOscillator.force_eq_linear`.

### Lemma reuse between workers

```sh
python3 scripts/demo_reuse.py .mitty/demo
python3 -m mitty research --store .mitty/demo/research.sqlite3 show empty-payload
```

The first worker proves a cancellation lemma. The second retrieves it and uses it to prove a statement about packet lengths. Dependencies are written to `.mitty/demo/evidence.json`, and the Lean source is exported under `.mitty/demo/lean/`.

Mitty builds on [Kogaion](https://github.com/TRBF/kogaion) for problem discovery, literature review and adversarial checking. It adds the Lean freeze-and-verify workflow and the Physlib environment.

## Research scoreboard

The scoreboard comes from [Mitty’s ledger](ledger.jsonl). See the [current queue](STATUS.md) and the checkpoints for [2026-12-04](CHECKPOINT-2026-12-04.md) and [2026-12-05](CHECKPOINT-2026-12-05.md). On a fresh checkout, restore the research store as described above before regenerating the report. Kogaion’s [original ledger](archive/kogaion/ledger.jsonl) is archived with its upstream attribution and [MIT license](LICENSE).
<!-- scoreboard:start -->
| status | problem | result | verification |
|---|---|---|---|
| SOLVED_FORMAL | [`kerr-newman-hod-orbital-period-bound`](problems/kerr-newman-hod-orbital-period-bound/) | Hod's lower bound T >= 4πM on light-speed orbital periods, conjectured for Kerr–Newman by Peng (arXiv:2503.21218, numerical evidence only), holds for every Kerr–Newman black hole and every positive root of Peng's period  | Lean 4 kernel |
| SOLVED_FORMAL | [`kerr-newman-lyapunov-entropy-bound`](problems/kerr-newman-lyapunov-entropy-bound/) | The Giataganas–Kehagias–Riotto bound λ² <= π/(4S) for the outer photon ring (arXiv:2403.10605, numerical evidence only) holds for every Kerr–Newman black hole, and so does the sharp bound λ² <= 4π/(27S), saturated only b | Lean 4 kernel |
| SOLVED_FORMAL | [`kerr-newman-polar-view-size-inequalities`](problems/kerr-newman-polar-view-size-inequalities/) | Feng-Lu's polar-view size inequalities X,Y,Z>=1 (arXiv:1911.12368, numerical evidence only; 'the general proof appears to be formidable') hold for every Kerr-Newman black hole, including Kerr | Lean 4 kernel |
| SOLVED_FORMAL | [`myers-perry-single-spin-thermo-volumetric-inequality`](problems/myers-perry-single-spin-thermo-volumetric-inequality/) | The single-spin Myers–Perry thermo-volumetric bound in arXiv:2609.14108v1 fails at D=6, r₊=1, a=10, where 101⁵ < 2626³ | Lean 4 kernel |
| PARTIAL | [`horak-rosa-extended-petersen-class-1`](problems/horak-rosa-extended-petersen-class-1/) | Horak-Rosa (as restated in arXiv:2411.10046, problem hahn1): every extended Petersen graph XP(4k+1,S), S any k-subset of {1..2k}, is Class 1 - verified for all k = 2..11 (every S; explicit (2k+1)-edge-colouring certifica | independent verifiers |
<!-- scoreboard:end -->
