# Running a verified research session

From the root of this branch, use Python 3.10+ and elan with `lean` on PATH. The research commands and demo use Python's standard library. The inherited Kogaion compute environment additionally expects Python 3.12+.

```sh
elan toolchain install leanprover/lean4:v4.24.0
python3 scripts/demo_reuse.py .mitty/demo
```

This runs two deterministic workers in separate processes, using Lean's standard library and a shared SQLite file. Each worker invokes the same public CLI as the orchestrator. A studies injectivity of a corrected square reading. It proves cancellation of two shared additive corrections, then stops with its target unsolved. B studies packet lengths. It requests ranked premises with only its own target, tries the returned names, and uses the cancellation lemma to show the second payload has zero length. The packet-specific closing steps are scripted. This exercises retrieval and kernel checking without calling a language model or assessing research novelty.

Read `.mitty/demo/evidence.json` or the [checked example](../examples/reuse/verified/evidence.json). Compare the offered premises, direct proof constants and transitive dependencies in B's evidence. Generated Lean files, including the separate frozen proposition modules, are under `.mitty/demo/lean/`. Both workers are individually runnable with `--session A` and `--session B`. The second worker can run after the first process has exited.

## Claude Code workflow

Start `claude` in this checkout. Use `/attack` for one problem or `/hunt` for discovery. Preserve the original statement and literature report under `problems/<slug>/`. The formalizer prepares a target JSON file. See the [packet target](../examples/reuse/empty-payload.target.json) for all fields. The parent target uses the same `id` and `problem`. Give intermediate targets their own ID and the parent's `problem` value.

1. Choose imports before review. For mathematics use a relevant Mathlib module, such as `Mathlib.Data.Nat.Basic`. `Init` is sufficient for the offline demo. Each explicit assumption is a Lean proposition prepended as an implication. Use binders inside the statement for hypotheses depending on quantified variables.
2. Compute the proposed fingerprint. A separate reviewer compares the original text, domain, quantifiers, hypotheses and conclusion, and records an approval tied to that exact fingerprint. See the [review example](../examples/reuse/empty-payload.review.json). Record unresolved interpretations as blocked. The kernel checks elaboration and axioms independently of this semantic review.
3. Freeze the record, obtain a context for its exact fingerprint, and pass that context to a solver. A failed freeze of the proposed next revision blocks context and verification until a valid review and freeze succeed. Submit corrections at the next revision. Earlier accepted declarations retain their mathematical identity in the library.
4. The solver returns a JSON candidate with the frozen fingerprint, context receipt in `offer`, an array of local premise IDs in `premises`, and Lean steps in `steps`. For pinned Mathlib hits, reference the name directly in a step. The target already contains the import. Keep the attempt and any failure diagnostics in the problem directory.
5. Verify the candidate. The result records the full axiom audit, direct proof constants, transitive dependencies, offered premises and used premises. Use `export` to save the exact reusable modules alongside research records. Only the target's own proof marks it verified. For a new `SOLVED_FORMAL` ledger update, include the slug and `frozen_fingerprint` from the default store with the existing writeup, verification report and summary. An intermediate proof cannot promote its parent.

```sh
python3 -m mitty research fingerprint target.json
python3 -m mitty research freeze target.json review.json
python3 -m mitty research context SLUG FINGERPRINT --query "add cancel" --limit 8
python3 -m mitty research verify SLUG candidate.json
python3 -m mitty research show SLUG
python3 -m mitty research export FINGERPRINT problems/SLUG/lean
```

The default store is `.mitty/research.sqlite3` relative to the checkout. Use `research --store PATH` for a separate experiment. Back up this database to preserve all reviews, versions and retrieval receipts. The first accepted proof for each frozen record is authoritative. Identical retries reuse it. A transaction rechecks the active revision before publication. State written by a verifier and its local database are trusted local artifacts.

## Pinned Mathlib

From `formalizations/analysis`, run `lake exe cache get Mathlib.Data.Nat.Basic` to prepare that module, or build the imports needed by your target. From the repository root the CLI finds that project's package directory automatically. Set `MITTY_PACKAGES` to an existing matching Lake packages directory to reuse a build. It checks each Git revision against the bundled copy of the pilot manifest before using its compiled files. Use trusted compiler binaries, built packages and reviewed imports. Solver submissions only supply a bounded proof script. The MVP does not isolate hostile local processes with write access to the machine.

Retrieval ranks local records by statement and shared tokens. It also searches theorem names in the imported Mathlib environment, checks their axiom closures and returns their types and import information. The limit is 1–16 results. A search result alone cannot mark a target solved. The current proof format supports introductions, named term applications using `exact` and `apply`, constructors, assumption, reflexivity and decidable goals. Arbitrary tactic programs, embeddings, external publication, physics environments and alternative solver backends remain deferred.

## MVP verification record

The combined baseline suite passed 19 tests before interface removal. The retained and new suite passed 22 tests and four subtests with the pinned Mathlib packages available. The ledger linter reported zero errors. Claude Code validated the local marketplace and plugin manifests; the two-session proof demonstration used deterministic CLI workers. No live model session was measured.

The verified packet proof directly references the cancellation lemma and transitively depends on `Nat.add_right_cancel`. Lean reported `propext` as its sole axiom. Both exported theorem modules and their frozen target modules replayed from source in a fresh process. Regression cases cover invalid Lean, unresolved goals, missing premises, stale fingerprints, changed assumptions, unresolved fidelity, direct admissions, imported admissions and a transitive unauthorized axiom. A separate test checks ledger promotion and invalidation after a revision.
