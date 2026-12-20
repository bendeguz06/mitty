# Mitty research architecture

## Repository audit

Commit `f1f5313` joins the independent Mitty history at `ebb561b` to Kogaion at `1aef944`. This repository carries Kogaion’s MIT license, attribution and historical evidence. The research CLI, verifier and physics environment are maintained on Mitty’s main branch.

| Component | Decision and ownership |
| --- | --- |
| `.agents/skills/mitty`, `.claude/skills/mitty` (a link), `AGENTS.md`, `CLAUDE.md` | One skill with its actions and role prompts for both Claude Code and Codex. |
| `mitty/workflow.py`, `mitty/pipeline.py`, `mitty/budget.py` | The unattended controller: queue, solving rounds, reviews, cache and token accounting. |
| `mitty/codex.py`, `mitty/claude.py`, `mitty/models.json` | One isolated worker turn on either subscription, and the model policy. |
| `ORCHESTRATOR.md`, `scripts/new_problem.py`, `scripts/ledger.py` | Keep intake, priority, histories and Markdown status. `SOLVED_INFORMAL` requires paper evidence (verification report, writeup, three CORRECT verifiers, novelty re-check); `SOLVED_FORMAL` requires authoritative proof evidence from `/formalize`. |
| `problems/`, `discovery/`, `ledger.jsonl` | The root ledger and discovery inputs track Mitty research. The imported Kogaion ledger, discovery inputs and handoff are in `archive/kogaion/`. Historical problem evidence retains its original paths. |
| `mitty/lab.py`, `mitty/runner.py`, `mitty/lean.py` | Keep the CLI for draft sheet formalization, review and small certificate traces. The research library accepts results through a separate frozen-target check. |
| `mitty/environment`, `lean/OpenProblems` | Use the shared Mathlib and PhysLean environment for research. Replay inherited Lean projects with their own lockfile. |
| Local research gate and library | Introduce versioned targets, explicit fidelity decisions, replayable Lean modules, axiom/dependency evidence and bounded premise lookup. |
| Presentation layer | Retire the server, static assets, site exporter, publishing jobs and obsolete plans. |

## Tracing an existing problem

The [Myers–Perry counterexample](../problems/myers-perry-single-spin-thermo-volumetric-inequality/) has a statement, solver attempts, verification reports and Lean exports. Its whole-problem proof earns one entry in [Mitty’s scoreboard](../README.md#results). The supporting lemmas are recorded in the research store.

## Research path

[ORCHESTRATOR.md](../ORCHESTRATOR.md) describes the loop: literature check, probe, the user's direction, solving rounds with a critic, and five reviews of one draft. A session in Claude Code or Codex runs it with fresh subagents that read the role files in `.agents/skills/mitty/roles/`. The controller runs it unattended with metered worker turns. The Lean path below runs only in the separate `formalize` pipeline, after a draft is solved. A formalizer submits its Lean proposition and explicit assumptions. A separate fidelity review covers the original domain, quantifiers, hypotheses and conclusion. Freezing requires successful Lean elaboration. The formalizer receives the frozen fingerprint and retrieved premises. The verifier constructs the theorem from that snapshot, checks it with the pinned kernel and audits axiom and constant dependencies. Intermediate lemmas go through the same procedure with their own target and originating problem. Indexing such a lemma leaves the parent open.

See [the roadmap](ROADMAP.md) for deferred phases and [the compatibility report](COMPATIBILITY.md) for library environments.

## Persistence and verifier boundary

The research CLI stores frozen versions, fidelity records, blocked proposals, solver context receipts, accepted module sources and kernel evidence in SQLite. A content fingerprint includes the original record, revision, environment lock and axiom policy. The verifier compiles an independent definition of the frozen proposition, then constructs the candidate as a theorem of that definition. A separate Lean process imports the compiled result and inspects its kernel declaration. The direct edge list comes from the proof expression. The transitive list traverses constants in both types and values. Only `propext`, `Classical.choice` and `Quot.sound` are allowed.

New solved ledger entries require a matching whole-problem declaration in the default store. Reading an entry with stale or unavailable evidence projects it as unverified. The original ledger bytes and historical status labels are preserved. See [the research guide](RESEARCH.md) for commands, evidence and limitations.
