# Mitty

**Run physics problems on Claude Code and get answers a proof checker has accepted.**

Give Mitty a conjecture from a physics paper: a plain statement, a URL or an arXiv id. Claude Code then runs it through a research lab. Subagents check whether the problem is still open, turn it into a precise Lean statement, attack it with computation and proof, try hard to break the result, and send the proof to the Lean kernel together with [Physlib](https://github.com/leanprover-community/physlib) and Mathlib. A result is marked solved only when the kernel accepts a proof of the reviewed statement.

```sh
claude
/attack "Hod's bound T >= 4*pi*M on light-speed circular orbits holds for every Kerr-Newman black hole (arXiv:2503.21218)"
```

That request is one of the results in the [scoreboard](#research-scoreboard). Peng had checked the Kerr–Newman case only numerically. Mitty proved it in Lean for every Kerr–Newman black hole and also proved the sharper bound T ≥ 2π(r+M). The same pipeline handles mathematics, but physics is what it is built for: physical assumptions such as positive mass or a sub-extremal horizon become explicit hypotheses, so no proof can quietly drop them.

## Quick start

1. Install Python 3.12+, [elan](https://github.com/leanprover/elan) and [Claude Code](https://claude.com/claude-code).
2. Install the Lean toolchain, then build the Python tools. Full steps, including Windows and macOS, are in [INSTALL.md](INSTALL.md). Inside Claude Code you can also run `/setup`.

   ```sh
   elan toolchain install "$(cat lean-toolchain)"
   ./setup.sh
   ./setup.sh --check
   ```
3. Start `claude` in the checkout and use one of the two entry points:

   | Command | What it does |
   | --- | --- |
   | `/attack <statement, URL or arXiv id>` | Runs the whole pipeline on one problem you supply |
   | `/hunt` | Runs the autonomous loop: finds open problems, ranks them and works through the queue |

Both entry points follow [`ORCHESTRATOR.md`](ORCHESTRATOR.md). The orchestrating session plans, dispatches and keeps the ledger. It never does the mathematics itself.

## Architecture

One Claude Code session acts as the orchestrator. Every piece of research work goes to a subagent on the cheapest model tier that can do it safely. Two stores hold the state: the ledger, which records what happened and what it cost, and the research store, which holds frozen Lean targets and kernel-checked proofs. Dashed parts are planned and not built yet ([commons spec](docs/superpowers/specs/2026-12-10-commons-design.md)).

```mermaid
flowchart TD
    U(["You"]) -->|"/attack or /hunt"| O

    subgraph CC["Claude Code session"]
        O["Orchestrator<br/>ORCHESTRATOR.md<br/>plans, dispatches, adjudicates"]
    end

    subgraph AG["Subagents (plugin/agents, tiers in plugin/models.json)"]
        SC["scout<br/>standard"]
        LC["lit-checker<br/>standard triage, then heavy novelty"]
        FO["formalizer + fidelity reviewer<br/>heavy"]
        CO["computer<br/>standard, heavy when it is evidence"]
        SO["solvers + critic<br/>heavy"]
        VE["3 adversarial verifiers<br/>heavy"]
    end

    O --> SC & LC & FO & CO & SO & VE

    SC --> PD[("problems/slug/<br/>statement, lit_check, attempts,<br/>compute, verification, writeup")]
    LC --> PD
    CO --> PD
    VE --> PD

    FO -->|"freeze reviewed target"| RS[("Research store<br/>.mitty/research.sqlite3")]
    RS -->|"ranked premises + receipt"| SO
    SO -->|"candidate proof"| K{{"Lean kernel<br/>Mathlib + Physlib"}}
    K -->|"accepted declaration,<br/>axiom audit, dependencies"| RS

    O -->|"status + per-dispatch tokens"| L[("ledger.jsonl")]
    RS -->|"SOLVED_FORMAL needs a<br/>matching declaration"| L
    L --> OUT["STATUS.md, scoreboard,<br/>ledger.py cost"]
    L -->|"reuse verdicts, known source keys"| O

    subgraph FUT["Planned: commons between labs"]
        F[("Signed feeds<br/>from other labs")]
    end
    F -.->|"negative verdicts, candidates,<br/>coverage, claims"| O
    F -.->|"proof bundles, replayed<br/>by the local kernel"| RS
```

The design keeps two rules fixed:

- **The kernel decides proofs, not a model.** A problem becomes `SOLVED_FORMAL` only when the research store holds a kernel-accepted proof of its own frozen target.
- **Cheaper means "may reject, never promote".** A cheaper model, or a reused verdict, can stop or deprioritize a problem. Marking it open, accepting a result or judging novelty always takes the heavy tier.

## The pipeline

Each problem gets a directory under `problems/<slug>/`. Every stage writes its evidence there, and the outcome of each stage is appended to [`ledger.jsonl`](ledger.jsonl).

```text
 intake ─► literature check ─► score ─► formalize & review ─► freeze ─► solve ─► verify ─► record
            (still open?)               (Lean target)         (fingerprint)        (4 checks)
```

| # | Stage | Who does it | What it produces |
| --- | --- | --- | --- |
| 1 | **Intake.** `/attack` takes your statement. `/hunt` sends `scout`s to arXiv, problem lists and survey papers, telling each one which `source_key`s (such as `erdos:123`) the ledger already has so they are skipped. | `scout` | `statement.md` with the verbatim statement, its source, its `source_key` and known partial results |
| 2 | **Literature check.** First `ledger.py reuse` looks for a recent cited negative verdict on the same `source_key`; if one exists, no agent runs. Otherwise a Sonnet triage pass can reject the problem, and only problems it would leave open go to the Opus novelty pass. The search covers arXiv, Scholar, zbMATH, forward citations and recent AI-assisted claims. A problem that is already solved stops here. | `lit-checker` | `lit_check.md` with every query logged and a verdict of OPEN, SOLVED, PARTIAL or AMBIGUOUS |
| 3 | **Score.** Notability × tractability decides what gets solving effort. | orchestrator | Priority in the ledger |
| 4 | **Formalize and review.** The formalizer writes a Lean target, choosing the Physlib or Mathlib imports and stating each physical assumption as a hypothesis. A separate reviewer compares it with the original text: domain, quantifiers, hypotheses and conclusion. | `formalizer`, reviewer | `lean/*.target.json` and `lean/*.review.json` |
| 5 | **Freeze.** The reviewed target gets a fingerprint tied to its statement, assumptions, imports and Lean environment. A failed review blocks every later stage. | `mitty research freeze` | A frozen target in the research store |
| 6 | **Retrieve context.** The librarian ranks premises from Physlib, Mathlib and lemmas the lab has already verified. | `mitty research context` | A context receipt that solvers must cite |
| 7 | **Solve.** One computer explores small cases, numerics and counterexamples. Up to three solvers use different strategies and never see each other's work. A fresh critic finds each attempt's weakest step, and its critique goes to new solvers. Useful lemmas are frozen and verified as their own targets. | `computer`, `solver` | `attempts/`, `compute/` with `report.md`, candidate proofs |
| 8 | **Verify.** All four checks are required: (1) a statement-fidelity check against the original source, (2) a novelty re-check of the method and key lemmas, (3) three adversarial `verifier`s who see only the statement and the proof, and (4) the Lean kernel checks the proof against the frozen target. | `verifier`, `lit-checker`, `mitty research verify` | `verification.md`, `novelty_check.md`, kernel evidence with an axiom audit and dependencies |
| 9 | **Record.** The final status goes into the ledger, a write-up is produced for PARTIAL and above, and the verified Lean source is exported for replay. | orchestrator, `mitty research export` | `writeup.tex`, `lean/` exports, [`STATUS.md`](STATUS.md), the scoreboard below |

### Statuses and honesty rules

A status is never higher than its evidence. `SOLVED_FORMAL` requires stage 8 in full, including a kernel-checked proof of the problem's own frozen target. A verified intermediate lemma cannot promote its parent. A special case or a weakened statement is `PARTIAL`. A result that turns out to be in the literature is `KNOWN_RESULT` or `ALREADY_SOLVED`. A problem that makes no progress after its budget becomes `STALLED`. The rules are in [ORCHESTRATOR.md §0](ORCHESTRATOR.md) and the budget in §9.

### Agents, models and token cost

The roles live in [`plugin/agents/`](plugin/agents/), and [`plugin/models.json`](plugin/models.json) maps them to model tiers:

| Tier | Claude model | Roles |
| --- | --- | --- |
| heavy | Opus | `solver`, `verifier`, `formalizer`, the lit-check novelty pass, plus every critic, fidelity review and §6.2 re-check |
| standard | Sonnet | `scout`, the lit-check triage pass, `computer` for exploration |
| light | Haiku | Mechanical chores only, such as re-running documented commands and moving files |

A run below heavy that fails or comes back incomplete is re-run once on Opus, and the retry is logged as an escalation. Each round uses one model per role. After every subagent returns, the orchestrator records which agent and model ran and how many tokens it used, so the cost of each problem and each role is visible ([ORCHESTRATOR §7](ORCHESTRATOR.md)).

The agents and the `/attack`, `/hunt` and `/setup` skills also ship as the `mitty` Claude Code plugin ([`.claude-plugin/`](.claude-plugin/)).

## Using the ledger

The ledger is append-only JSON lines. `scripts/ledger.py` reads it and never rewrites old lines.

```sh
py=.venv/bin/python

# Where things stand
$py scripts/ledger.py status                 # regenerate STATUS.md: counts, results, queue with token use
$py scripts/ledger.py list OPEN              # slug, status, N, T, title
$py scripts/ledger.py show kerr-newman-hod-orbital-period-bound

# Record events (the orchestrator does this; each call regenerates STATUS.md)
$py scripts/ledger.py upsert '{"slug":"erdos-64","status":"OPEN","N":4,"T":0.2,"note":"lit-check: open"}'
$py scripts/ledger.py upsert '{"slug":"erdos-64","agent":"lit-checker","pass":"triage","model_used":"sonnet","tokens":41200,"verdict":"OPEN"}'

# Spend less
$py scripts/ledger.py keys erdos:             # source keys already known, for a scout prompt (max 4 kB)
$py scripts/ledger.py reuse erdos-64          # adopt a recent cited negative verdict; exit 1 means run the lit-check
$py scripts/ledger.py cost                    # tokens by agent, pass and model, then by problem
$py scripts/ledger.py cost erdos-64
$py scripts/ledger.py shadow                  # agreement of cheaper-model trial runs with Opus verdicts

# Publish
$py scripts/ledger.py readme                  # rewrite the scoreboard below
```

A shadow run re-runs a role on a cheaper model for a problem that is already decided, and its verdict is never acted on. `ledger.py shadow` recommends moving a role down a tier only at 95% agreement or better, with no case where the cheaper model upgraded a negative verdict.

To add your own problem without starting the full `/attack` flow:

```sh
$py scripts/new_problem.py erdos-64 --title "Erdős #64" --source "https://www.erdosproblems.com/64" \
    --statement-file statement.txt --N 4 --T 0.2 --source-key erdos:64
```

## Try the verifier without a model

These examples run the stages 5–9 tooling directly, with no Claude session.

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

## Roadmap

- **Commons** ([spec](docs/superpowers/specs/2026-12-10-commons-design.md)). Labs share work through signed, pull-only feeds instead of repeating it. Phase 1, reusing verdicts within one lab by `source_key`, is done. Next are shared negative verdicts, candidates and source coverage, then proof bundles that another lab's kernel replays without trusting the sender, then advisory claims.
- **Theorem library and premise retrieval.** See [docs/ROADMAP.md](docs/ROADMAP.md).

## Further reading

- [docs/RESEARCH.md](docs/RESEARCH.md) explains the freeze, context and verify commands and the candidate proof format.
- [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md) explains how to upgrade Lean, Mathlib and Physlib together.
- [ORCHESTRATOR.md](ORCHESTRATOR.md) is the full research protocol the session follows.

Mitty builds on [Kogaion](https://github.com/TRBF/kogaion) for problem discovery, literature review and adversarial checking. It adds the Lean freeze-and-verify workflow and the Physlib environment.

## Research scoreboard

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
