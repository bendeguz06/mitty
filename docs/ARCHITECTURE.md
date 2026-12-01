# Mitty research architecture

## Repository audit

Local Mitty main at `ebb561bbd0e4ef9219eee357bd5bb76c0293eec8` contains the packaged sheet CLI, provider adapters, SQLite labs, propositional replay and the Analysis I/II pilot. The original working tree was clean, with a local ignored lab and built Lake packages. Kogaion main at `1aef944feed4cf1f056a7b468548df8db5decaaf` has a separate root. The implementation branch joins both histories and carries Kogaion's MIT license and research attribution. A GitHub fork relationship has not been established.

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
