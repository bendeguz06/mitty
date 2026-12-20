# Mitty — Lean-first autonomous research roadmap

> **Update, December 2026.** Mitty now solves on paper first. The main product is a reviewed draft, and Lean is a separate pipeline that starts from a solved draft. Phase 1 below describes the earlier Lean-first order. [ORCHESTRATOR.md](../ORCHESTRATOR.md) governs current work.

Mitty is a fork of [Kogaion](https://github.com/TRBF/kogaion) that investigates mathematical and physical conjectures in Lean 4. Formalize each target before proof search, verify each accepted result with the Lean kernel, and make verified lemmas available across research problems and agent sessions.

**First milestone.** Leave problem A unsolved after proving a useful intermediate lemma. Start a fresh session on an independent problem B. The solver must automatically retrieve A’s lemma, use it in a proof of B, and produce a verified declaration whose dependencies show that reuse.

**Implementation order.** Begin with the repository audit and the mandatory Lean workflow. Keep Claude Code as the initial execution environment. Build only the Mathlib search, local storage, and retrieval needed for the first milestone, with end-to-end tests. Defer upstream publication, advanced embeddings, distributed infrastructure, and large-scale conjecture generation until after the MVP. Agent-independent execution belongs in Phase 8, once the core pipeline is stable.

## Project identity and scope

This roadmap supersedes all previous Mitty architecture and implementation plans. Fork upstream Kogaion first and implement incrementally rather than rebuilding its infrastructure. Preserve upstream licensing, attribution, and Git history. Use Mitty as the project identity. The web interface is explicitly out of scope, including future phases; use CLI commands, agent workflows, Lean files and persistent research records. Remove obsolete web-interface plans from the existing Mitty roadmap.

## Research lifecycle

1. The scout discovers a problem. The literature checker records prior work and known formal results.
2. The formalizer writes a Lean proposition. A fidelity check compares its quantifiers, domains, assumptions, and conclusion with the original problem. Freeze the reviewed target before assigning it to a solver.
3. The orchestrator schedules isolated proof attempts. Solvers work with Lean goals and retrieved premises. Computational agents can look for examples and counterexamples.
4. The verifier checks the proof against the frozen target, audits transitive axioms and dependencies, and records the pinned environment. Apply the same checks to independently useful intermediate lemmas.
5. The librarian stores accepted declarations locally and indexes them for future problems. A verified lemma is immediately eligible for local reuse. Upstream contribution proceeds separately in Phase 4.5.

## Phase 0 — Repository audit

Create or verify the GitHub fork, clone it, configure upstream, and create an implementation branch. Inspect the orchestrator, agent definitions, skills, scripts, research ledger, problem directories, Lean project, and tests. Trace one problem from discovery through verification and persistence. Identify Claude Code dependencies, existing formalization and verification hooks, and components that can be retained.

**Acceptance criteria**

- Produce `docs/ARCHITECTURE.md`, place this plan in `docs/ROADMAP.md`, and document which components to retain, modify, replace, or introduce.
- Produce a compatibility report for Lean, Mathlib, Physlib, and Tau Ceti. Record tested revisions, conflicts, and any environments that need separate builds.

## Phase 1 — Mandatory Lean-first workflow

Move formalization ahead of solver dispatch. Each problem record must contain a unique ID, original statement, literature references, Lean statement, imports, explicit assumptions, formalization status, and a fingerprint of the frozen target. Record the fidelity review separately from elaboration. If the proposition cannot be formalized or its fidelity is unresolved, keep the problem blocked. An intentional statement correction requires a new reviewed revision.

Implement a deterministic proof gate. Elaborate and kernel-check the candidate in the pinned environment, check its target against the frozen proposition, reject unresolved goals, and inspect transitive axiom dependencies. A source scan for `sorry` alone misses an imported lemma that depends on `sorryAx`.

**Acceptance criteria**

- Only elaborated, fidelity-checked, frozen targets enter proof search. Changes to the target or its assumptions are detected.
- Only a kernel-accepted proof of that target can mark the problem solved. Invalid proofs, missing dependencies, `sorryAx` (including through `admit` or an imported lemma), and unauthorized axioms trigger rejection.
- Tests exercise successful verification and each rejection path. Compatible existing Kogaion workflows still run.

## Phase 2 — Formal knowledge integration

| Source | Integration work |
| --- | --- |
| [Mathlib](https://github.com/leanprover-community/mathlib4) | Make this the default mathematical library. Expose definitions, statements, tactics, typeclass instances, theorem search, and dependency information. Search for existing results before starting a new proof. |
| [Physlib](https://github.com/leanprover-community/physlib) | Provide a configurable physics environment. Index models, definitions, and verified derivations. Record empirical assumptions and the validity conditions of approximations alongside the mathematical conclusion. |
| [Tau Ceti](https://github.com/TauCetiProject/TauCeti) | Use the audit to choose direct imports, selective ingestion, an external retrieval index, or a separate pinned environment. A search hit needs a compatible, verified declaration before a proof can depend on it. |

**Acceptance criteria**

- Agents can discover relevant existing declarations. Every imported result records its source, revision, dependencies, environment, and verification status.
- Pinned versions reproduce imports. Conflicting environments are handled explicitly, and the index distinguishes imported declarations from Mitty-generated ones.

## Phase 3 — Lean-native proof agents

Give each solver the frozen target, local context, open goals, retrieved premises, previous attempts, Lean diagnostics, and compute and token budgets. At each step, inspect the goal, retrieve premises, propose and execute a tactic or term, then inspect the resulting goals and continue or backtrack.

Support direct proof, contradiction, induction, decomposition into lemmas, algebraic manipulation, automated tactic search, and counterexample investigation. Preserve parallel search and isolate each attempt’s edits. Record explored strategies and failure diagnostics so later workers can use them.

**Acceptance criteria**

- A solver can use Lean diagnostics to repair or backtrack from a failed step. Parallel workers can try different strategies against the same frozen target.
- A successful candidate passes Phase 1 verification. An unsuccessful attempt leaves a usable record of its goals, attempted steps, and outcome.

## Phase 4 — Persistent global theorem library

Store authoritative Lean declarations and proofs in versioned local modules. Give all research problems access to a shared index. For each result, record its stable ID, Lean name, formal proposition, normalized statement hash, module, dependencies, axioms, source, originating problem, environment fingerprint, and verification status.

Extract useful intermediate lemmas even when the parent problem is unsolved. Remove unnecessary assumptions where possible, verify the resulting declaration independently, check for duplication, and index it. Begin with exact and normalized statement matching. Add structural matching, definitional equality, and checks for formally established logical equivalence. Semantic similarity can nominate a pair for checking.

Represent definitions, axioms, lemmas, theorems, and open conjectures in a dependency graph. Track use and dependency edges, and record implication, generalization, or specialization edges when formally established. Keep open conjectures distinguishable from trusted declarations.

**Acceptance criteria**

- A verified lemma survives session termination, rebuilds in its pinned environment, and exposes its transitive dependencies.
- An independent problem can retrieve and use a lemma from an unsuccessful research attempt. The parent problem retains its unsolved status.
- Every entry in the trusted theorem library passes verification. Unproven candidates remain in the research records.

## Phase 4.5 — Upstream mathematical contributions

Use the local verified library as the staging area. Classify each new result by mathematical generality, novelty, dependencies, usefulness, and fit with the destination’s current contribution rules. Record the destination decision against the local theorem ID.

| Destination | Candidate and review route |
| --- | --- |
| Mathlib | Route broadly reusable mathematics to a qualified human reviewer. Require human approval before submission. |
| Tau Ceti | Match a result to an approved roadmap task and prepare it through the project’s worker and review process. If it suggests a new task, prepare a roadmap proposal for review. |
| Physlib | Route formal physics definitions or derivations with explicit model assumptions, approximation conditions, and mathematical references. Follow the project’s current AI contribution and review process. |
| Internal library | Retain experimental, project-specific, unclassified, or otherwise unsuitable results locally. Pending and rejected contributions remain available for research. |

**Preparation and attribution**

1. Search the destination revision for equivalent declarations. Generalize an overly specific statement where useful, minimize assumptions and imports, and adapt names, placement, and proof style to repository conventions.
2. Build in the destination’s Lean environment. Recheck the final statement and proof, then run its tests and linters. Record the revision, commands, and results so a reviewer can reproduce them.
3. Attach the originating problem, theorem IDs, original proof artifact, generating agent and model, verification environment, mathematical references, Git commit, and contributor roles. Disclose AI involvement and credit human review accurately.
4. Stage the patch and evidence locally. Check current maintainer policies, review capacity, and rate limits before submission. Keep human review at the publication boundary and avoid unsolicited bulk pull requests.
5. Track the pull request URL when available, review status, and eventual upstream declaration name. After merge, pin a revision containing the declaration, update dependency mappings, and rebuild downstream proofs. Replace a redundant local declaration where appropriate, preserving the original proof and attribution history.

**Acceptance criteria**

- A verified local lemma can be classified, prepared as a reproducible contribution, and traced from its research problem to the reviewed patch and submission record.
- A merge can be traced to an upstream declaration and pinned revision. A downstream proof uses that declaration successfully, and its original provenance remains accessible.
- Local research continues while publication is pending or after rejection. A fresh worker can still retrieve and use the verified local lemma. Track *verified locally*, *submitted*, and *merged upstream* separately so reported contributions reflect their actual status.

## Phase 5 — Mathematical premise retrieval

Index Mathlib, Physlib, compatible Tau Ceti results, and the internal library. Given an active proof goal, rank premises using keyword, symbol, constant, and type matching. Extend ranking with structural similarity, semantic embeddings, dependency traversal, and historical usefulness as evaluation warrants. Return a bounded set with import information.

**Acceptance criteria**

- Search works across knowledge sources, and newly verified local lemmas become searchable automatically.
- Record which premises were offered and which appear in accepted proofs. Evaluate retrieval effectiveness on repeatable problems with bounded agent context.

## Phase 6 — Autonomous conjecture generation

Generate candidates by generalization, specialization, weakening assumptions, strengthening conclusions, combining theorems, exploring analogous structures, and comparing physical models. Elaborate each candidate, screen for duplicates and trivialities, investigate counterexamples, and assign a priority. Apply the Phase 1 fidelity and freeze checks before proof search.

**Acceptance criteria**

- A generated conjecture can travel from its source declarations to a prioritized frozen target. Screened candidates retain a reason for their disposition.
- Research records distinguish verified theorems, unproven conjectures, disproven conjectures, blocked formalizations, and abandoned directions. A suspected counterexample remains an investigation until its refutation is verified.

## Phase 7 — Deterministic orchestration

Move correctness-critical state changes into executable code. Use the existing ledger and scheduling infrastructure where practical. The successful lifecycle is:

```text
DISCOVERED → LITERATURE_CHECKED → FORMALIZED → STATEMENT_VALIDATED
           → QUEUED → PROVING → PROOF_CANDIDATE → VERIFIED → INDEXED
```

Support `FORMALIZATION_BLOCKED`, `COUNTEREXAMPLE_FOUND`, `VERIFICATION_FAILED`, `BUDGET_EXHAUSTED`, and `UNSOLVED`. Manage priority queues, concurrent workers, resource and token budgets, timeouts, retries, checkpoints, persistence, dependency resolution, and verification gates.

**Acceptance criteria**

- The orchestrator enforces legal transitions and required evidence, including when an agent proposes a state change. Only the verifier can authorize promotion to verified status.
- A run can resume from a checkpoint. Concurrent attempts and retries preserve the frozen target and avoid duplicate trusted records.

## Phase 8 — Agent-independent execution (deferred)

Keep Claude Code working throughout earlier phases. Once the core pipeline is stable, extract the operations `formalize(conjecture, context)`, `prove(statement, premises, budget)`, `repair(proof, diagnostics)`, and `generate_conjectures(knowledge, budget)` behind a common interface. Candidate backends include Claude Code, OpenAI Codex, specialized Lean models, local open-weight models, and conventional automated theorem provers.

**Acceptance criteria**

- Claude Code and an alternative backend can submit candidates for the same frozen conjecture from isolated workspaces. The orchestrator enforces the same verification requirements for both.
- The persistent theorem library and its provenance remain usable across providers and sessions.

## Phase 9 — Evaluation and scalability

Test whether accumulated, verified knowledge improves later proof search. Compare original Kogaion, the Lean-first fork without retrieval, the fork with Mathlib retrieval, and the full system with cumulative theorem storage. Use the same problem set and comparable budgets. Record environment pins and which library snapshot each run could access.

**Acceptance criteria**

- A reproducible benchmark reports formalization success, statement fidelity, verified proof success, verified lemmas per day, unique reusable lemmas per day, tokens and compute cost per verified theorem, retrieval effectiveness, lemma reuse, and duplicate generation.
- Report the change in later proof-search performance across the four configurations. Distinguish improvements from retrieving existing Mathlib premises from improvements associated with accumulated local lemmas.

## Repository and delivery conventions

Map responsibilities onto the audited repository before introducing directories. Keep existing agent prompts and skills under the plugin, scheduling alongside the orchestrator, and research records in the problem directories and ledger. Keep open targets and verified generated Lean modules distinguishable. Store toolchain and Lake pins with the Lean project. Give verification, retrieval, indexes, metadata, and dependency tracking clear ownership. Keep benchmarks and correctness tests runnable at each milestone. Introduce the backend abstraction in Phase 8.

For the MVP handoff, provide the commands to run the two-problem demonstration, the frozen targets, the accepted Lean declarations, and the dependency evidence linking B to A’s lemma. Include a rejection test for a changed target and another for a transitive unauthorized axiom. Document architectural decisions and limitations, preserve functioning Kogaion infrastructure, and keep the fork executable after every milestone.

## Immediate implementation order

- Fork Kogaion and retain its upstream history.
- Commit this roadmap as `docs/ROADMAP.md` and document the audit.
- Implement the frozen target record and verifier gate, with positive and adversarial tests.
- Implement the minimal local lemma store and premise retrieval required for the two-problem MVP.
- Run the existing and new test suites before proceeding.

Do not report a fork, commit, proof, or test as successful without evidence.
