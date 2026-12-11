# How Mitty runs on codex-experimental

The Python controller owns scheduling and the append-only ledger. Run it from this checkout. No model needs to read this document to do its job.

## 0. Research integrity

1. Every proof starts unverified. Treat independent model reviews as fallible.
2. Preserve the exact original problem, including its domain and quantifiers. Label narrower results PARTIAL.
3. Check prior work before solving and search again for the actual theorem, method and lemmas.
4. Preserve attempts and evidence. Only a current, whole-problem Lean declaration warrants SOLVED_FORMAL.
5. Leave unresolved claims UNVERIFIED. Never submit or publish automatically.

## Scheduling and accounting

Local mode is the default. The controller ranks unstarted OPEN and CANDIDATE problems by N × T plus bonuses for prepared reductions and sourced numerical conjectures, skipping human blockers.
A hunt shares one account across its selections and stops on a result, an unresolved review or a pause.
The database in `.mitty/codex.sqlite3` stores jobs, calls, full structured responses and costs.
A checkout lock serializes writers. Every call is reserved durably before launch.
Spend equals reported input plus output. Cached input and reasoning are subsets.
The estimate includes the 10,156-token smoke observation, prompt and schema bytes divided by three, 1,000 for overhead and generation,
plus 1,500 for search. It uses an observed higher cost for the same stage and model when available.
The second solve keeps an additional 50,780 tokens in reserve for verification. The reserve does not guarantee completion.

Economical mode combines search and a proof attempt into one metered turn. Solvers can continue by explicit thread ID. Only a solver can receive prior solver history. Reviewers use fresh ephemeral sessions. All workers use read-only temporary directories with shell and delegation disabled.
The active model policy is in `plugin/models.json`. The default model comes from Codex with user configuration ignored.
Validated answers are cached by problem, stage, instructions, evidence, schema, effort and search mode.
Changing the model does not invalidate existing evidence. Web results expire after 30 days for pending jobs.
Previously cited negative decisions can also skip screening under the ledger's source-key rules.

## Research decisions

- Screening uses live search and can reject, defer, or suggest pursuing a claim. A search verdict without a completed search event cannot advance.
- The solver sees the original claim, screening evidence, exact polynomial checks and bounded local notes. A second attempt requires progress or a failed computation. Its context contains the previous obstruction and lemmas.
- The manuscript doubles as the proof. Local checks use a bounded integer polynomial parser. The controller never executes generated Python. It compiles the article twice in a temporary directory with shell escape disabled.
- A fidelity reviewer checks scope. A separate live search checks novelty. Three new reviewers each see the original statement and the same manuscript. No reviewer sees another review or the solving conversation.
- Each successful paper records hashes for the source, manuscript, five review artifacts and combined report, linked to distinct dispatch IDs. Evidence drift invalidates the result in the ledger. A verified package stays local.
- Formalization uses the existing frozen target, retrieval receipt and kernel audit. See [the Lean workflow](docs/RESEARCH.md).

The [previous workflow](archive/paper-first/ORCHESTRATOR.md) explains historical records.
