# Mitty for Codex

Mitty explores mathematics and physics problems locally. **`attack`, `hunt` and `resume` use zero Codex calls by default**, even if you pass a token budget. Select a live mode explicitly to use your ChatGPT login. No API key fallback is enabled.

## Start locally

Run from the checkout root on Linux, macOS or WSL. Use `source .venv/bin/activate` after [setup](INSTALL.md), or use `python3 -m mitty` in place of `mitty`. The controller needs Python 3.10+ and the algebra worker needs SymPy. Full setup uses Python 3.12+. Live modes need Codex CLI (tested interface 0.177.1) and ChatGPT login. Manuscript builds use pdflatex. Lean is optional.

```sh
mitty status
mitty hunt --mode local --limit 3
mitty benchmark
```

Open `.mitty/local/programme.md` for the shortlist and `.mitty/local/SLUG/report.md` for each calculation. Local checks are conditional on the encoded expressions and assumptions. They do not certify the transcription, novelty or full theorem.

On a fresh clone, restore historical proof evidence before writing the ledger. Skip this if the research store already exists.

```sh
python3 scripts/restore_research_store.py backups/research-store-2026-12-10.sql.xz
```

## Start an interactive Codex session

From a terminal in the checkout, use the branch that carries the Mitty skill.

```sh
git switch codex-experimental
source .venv/bin/activate
mitty session resume
```

This opens **one interactive Codex session** with web search enabled. It uses your ChatGPT allowance directly. Mitty's worker budgets do not meter this conversation. To preview the request without calling Codex, add `--dry-run`.

| Goal | Terminal | Inside an existing Codex session |
|---|---|---|
| Continue the handoff | `mitty session resume` | `$mitty resume` |
| Explore the queue | `mitty session hunt entropy` | `$mitty hunt entropy` |
| Investigate a source | `mitty session attack arXiv:2507.17812` | `$mitty attack arXiv:2507.17812` |
| Prepare a local paper | `mitty session publish SLUG` | `$mitty publish SLUG` |

Type the dollar-sign forms in Codex, outside the shell. Use a fresh Codex session from this branch for [skill discovery](https://developers.openai.com/codex/skills). If the skill is unavailable, send `Mitty session request: resume. Follow AGENTS.md and CONTEXT.md.` as plain text.

### Session memory

[AGENTS.md](AGENTS.md) contains the stable workflow. [CONTEXT.md](CONTEXT.md) identifies the active investigation, evidence, uncertainties and next action. After substantive work, the researcher runs `mitty checkpoint` to save a report and the previous handoff in [history/](history/) and replace the active handoff. The command accepts a detailed report on stdin and limits the new handoff to 6,000 UTF-8 bytes.

A checkpoint depends on the researcher running the command. If the session closes abruptly, the previous handoff remains available. The launcher warns when no change was detected on normal exit. Checkpoints are local Git changes. Review and commit or stash them before switching away.

## Choose a mode for the standalone CLI

| Flag | What runs | Where it stops |
|---|---|---|
| `--mode local` (default) | Rank the queue, retrieve related work, test encoded algebra | Local report, zero Codex calls |
| `--mode economical` | Local work plus a combined literature search and proof attempt | At most one new Codex turn per invocation. A draft stays UNVERIFIED |
| `--mode publication` | Screening, solving, fidelity and novelty checks, three independent reviews and a PDF build | Verified local package, an objection, a blocker or a spending limit |

For a first run, start local. Read the report before choosing a live mode. Each command below is an example. Running all live examples will spend allowance.

### Attack one problem

```sh
mitty attack 'x**2 - 2*x*y + y**2 >= 0' --slug square-demo
mitty resume square-demo
```

`attack` registers a new candidate. Use `-` to read an exact statement and source from stdin. Omit `--slug` for a stable generated identifier. An optional `--source-key erdos:123` enables cited negative verdict reuse. Choose one of these alternatives for a new problem.

```sh
mitty attack - --slug my-problem --mode local < statement.md
mitty attack - --slug my-problem --mode economical --budget 50000 < statement.md
mitty attack - --slug my-problem --mode publication --budget 250000 --max-calls 2 < statement.md
```

### Hunt across the queue

`hunt` ranks existing OPEN and CANDIDATE problems, including scout records. It skips human blockers and existing live jobs. Filter by title or slug with `--match`. The ranking is N × T plus a small bonus for sourced numerical claims; `--prefer-prepared` also ranks problems with a [demo reduction](examples/algebra) first. A live hunt shares its budget across selected problems. Economical hunts stop after the first selected problem. Repeat a local hunt to refresh the shortlist.

```sh
mitty hunt --match entropy --limit 3
mitty hunt --mode economical --limit 1 --budget 50000
mitty hunt --mode publication --limit 2 --budget 500000 --problem-budget 250000 --max-calls 2
```

### Resume without repeating completed stages

`resume` takes the exact slug from `mitty status`. A plain resume runs local analysis only. An economical resume can continue a prior PROGRESS result in its saved solver thread. Publication mode picks up a saved candidate at verification. If only an economical sketch exists, publication starts its own screening and solving workflow.

```sh
mitty resume my-problem
mitty resume my-problem --mode economical --budget 50000
mitty cost my-problem
mitty resume my-problem --mode publication --budget 250000 --max-calls 1
```

### Control usage

- Run `codex login status` before live work. Sign in with `codex login` if necessary. Add `--dry-run` to preview selection and limits without registering work. In publication mode the preview prints the minimum ceiling for the statement, and Mitty warns when `--budget`, `--problem-budget` or the daily ceiling is below it. A cited statement of about 1,500 characters needs roughly 250,000.
- `--budget` sets the **absolute account ceiling**. Raising 50,000 to 60,000 adds 10,000. All token ceilings are optional. Existing jobs retain saved limits. Use `--no-budget` to ignore them for one invocation without changing stored limits. A new live hunt starts a separate account.
- `--max-calls` limits new turns per invocation. The default is eight for publication and one for economical. Cache hits cost no calls. `--problem-budget` sets a persistent per-slug ceiling. `--daily-budget` sets the research limit across accounts in this checkout for the current UTC day (uncapped by default). Every applicable limit must allow the next turn.
- **A single turn can overshoot any ceiling.** Mitty plans with conservative per-stage baselines from `plugin/models.json` (`estimates`: about 40,000 for search stages, 30,000 for solving, 20,000 for reviews) or a higher cost already observed for that stage and model. These are labelled placeholders, not bounds. When a ceiling applies, Mitty pauses after a turn exceeds its estimate. Uncapped jobs still record usage and respect the turn limit. Reported tokens do not map directly to subscription quota. Session reuse can still incur input tokens.
- Inspect `mitty cost` after an interruption. Missing usage stays visible and blocks further work under the affected ceiling. To reconcile missing usage, pass `--account-unknown TOKENS` to the affected live resume, verify or formalize command using the actual charge or a conservative allowance. This can resume live work immediately. Keep `.mitty/codex.sqlite3` to retain costs and cached evidence.

### Check and package a manuscript

- `mitty verify SLUG` explicitly starts live review of `problems/SLUG/codex/candidate.tex` or an existing `writeup.tex`. After an objection, revise the candidate before retrying. Changed inputs receive new reviews.
- `mitty paper SLUG` compiles a verified manuscript locally and collects evidence under `.mitty/publications/SLUG/`. Check proofs, citations, authorship and venue requirements yourself. Nothing is submitted externally.
- For optional Lean verification, [freeze a reviewed target](docs/RESEARCH.md) and run `mitty formalize SLUG`. Supply `--candidate FILE` to verify local proof steps without a Codex turn.

### Give the local engine a precise claim

Single-line polynomial equalities and `>=` claims use real variables by default. For explicit assumptions, use `mitty resume SLUG --algebra FILE` with a JSON list such as the following.

```json
[
  {"lhs": "x*(1-x)", "domain": "unit"},
  {"lhs": "a**2+b**2+c**2", "rhs": "a*b+b*c+c*a", "domain": "real"},
  {"lhs": "x**2-y**2", "relation": "=", "equalities": ["x-y"]}
]
```

Use integer coefficients, `+`, `-`, `*` and `**` with small integer exponents. Domains are `real`, `nonnegative` or `unit` (the closed unit box). Defaults are `rhs=0` and `relation=>=`. An optional `denominator` divides the whole difference and must be nonzero. `derivative` differentiates the left side by the named variable. `scale` reports a homogeneous normalization conditional on a positive scale variable. See [the demo reductions](examples/algebra). They are hand-prepared demos, not research results, and only rank first in a hunt with `--prefer-prepared`. Mitty never executes model-generated Python.

The legacy sheet command `mitty run` uses the same ChatGPT-only transport. Its optional `--budget TOTAL` allowance applies to one sheet run separately from the research queue.

## What counts as a result

A complete claim needs a fidelity match, a fresh novelty search and three independent correct reviews. Narrower results are PARTIAL. The Lean kernel alone can authorize SOLVED_FORMAL for the current whole-problem target. See [the workflow](ORCHESTRATOR.md) and [the ledger](ledger.jsonl).

The **100× target** for the CCLP paper stages is at most 5,205 tokens against 520,577 recorded tokens. This excludes exploratory computation and earlier Lean target review. The historical Kerr–Newman result mixed formal and paper work. `mitty benchmark` reports each baseline separately, plus observed spending per result on new submissions and existing work. One measured CLI turn already exceeded that target. Zero-token algebra checks, cached reruns and simulated tests do not establish a 100× improvement per verified result.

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
