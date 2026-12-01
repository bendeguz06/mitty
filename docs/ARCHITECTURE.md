# Mitty research architecture

## Repository audit

Local Mitty main at `ebb561bbd0e4ef9219eee357bd5bb76c0293eec8` contains the packaged sheet CLI, provider adapters, SQLite labs, propositional replay and the Analysis I/II pilot. The original working tree was clean, with a local ignored lab and built Lake packages. Kogaion main at `1aef944feed4cf1f056a7b468548df8db5decaaf` has a separate root. The implementation branch joins both histories and carries Kogaion's MIT license and research attribution. The configured user's Git remote returned the same Mitty HEAD over SSH. An authenticated Git read of `bendeguz06/kogaion` returned repository not found. The GitHub fork relationship has not been established.

| Component | Decision and ownership |
| --- | --- |
| `plugin/agents`, `plugin/skills`, `.claude` | Keep Claude Code for discovery, literature, formalization, fidelity review, solver attempts and independent review. |
| `ORCHESTRATOR.md`, `scripts/new_problem.py`, `scripts/ledger.py` | Keep intake, priority, histories and Markdown status. Require a current frozen target at solver handoff and authoritative proof evidence for new solved claims. |
| `problems/`, `discovery/`, `ledger.jsonl` | Keep all prior evidence and its original labels. Existing labels predate this gate. |
| `mitty/lab.py`, `mitty/runner.py`, `mitty/lean.py` | Keep the CLI for draft sheet formalization, review and small certificate traces. The research library accepts results through a separate frozen-target check. |
| `formalizations/analysis`, `lean/OpenProblems` | Retain both pinned projects. Use the pilot's installed Lean version in the MVP. |
| Local research gate and library | Introduce versioned targets, explicit fidelity decisions, replayable Lean modules, axiom/dependency evidence and bounded premise lookup. |
| Presentation layer | Retire the server, static assets, site exporter, publishing jobs and obsolete plans. |

## Tracing an existing problem

For `lattice-sensitivity-zd-colorings`, the scout record and literature evidence identify the precise conjecture. The problem folder holds the statement, attempts, computation, Lean source and verification reports. The append-only ledger projects them into STATUS.md. Read the historical declaration and its evidence in that folder. This audit does not certify any inherited label under the new policy.

## Research path

Claude Code takes a problem through intake and literature review. A formalizer submits its Lean proposition and explicit assumptions. A separate fidelity review covers the original domain, quantifiers, hypotheses and conclusion. Freezing requires successful Lean elaboration. The solver receives the frozen fingerprint and retrieved premises. The verifier constructs the theorem from that snapshot, checks it with the pinned kernel and audits axiom and constant dependencies. Intermediate lemmas go through the same procedure with their own target and originating problem. Indexing such a lemma leaves the parent open.

See [the roadmap](ROADMAP.md) for deferred phases and [the compatibility report](COMPATIBILITY.md) for library environments.

## Persistence and verifier boundary

The research CLI stores frozen versions, fidelity records, blocked proposals, solver context receipts, accepted module sources and kernel evidence in SQLite. A content fingerprint includes the original record, revision, environment lock and axiom policy. The verifier compiles an independent definition of the frozen proposition, then constructs the candidate as a theorem of that definition. A separate Lean process imports the compiled result and inspects its kernel declaration. The direct edge list comes from the proof expression. The transitive list traverses constants in both types and values. Only `propext`, `Classical.choice` and `Quot.sound` are allowed.

New solved ledger entries require a matching whole-problem declaration in the default store. Reading an entry with stale or unavailable evidence projects it as unverified. The original ledger bytes and historical status labels are preserved. See [the research guide](RESEARCH.md) for commands, evidence and limitations.
