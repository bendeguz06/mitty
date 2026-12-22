# Mitty commons — sharing work between labs

Date: 2026-12-10. Status: draft, for review by the repo owner.

Update 2026-12-22: candidates, coverage marks and claims are now shared on the `catalogue` branch of this repository (see `docs/CATALOGUE.md`), at the owner's request. Claims and releases are written automatically by live runs. Signed feeds, shared verdicts, frozen targets and lemmas remain a draft.

## Goal

Several people run Mitty labs from separate checkouts. Each lab currently pays again for
work another lab has already finished. The commons lets labs reuse that work, with **token
savings as the first design goal**. Every shared item should replace a model dispatch with a
file read or a kernel check.

| repeated work today | model cost | what the commons shares instead |
|---|---|---|
| Scouting the same sources | standard dispatches per source | candidate records keyed by `source_key`, plus coverage marks |
| Lit-checks that end negative (`ALREADY_SOLVED`, `KNOWN_RESULT`, `AMBIGUOUS`, `PARKED`) | triage plus heavy novelty pass | negative verdicts with a citation |
| Formalizing the same statement | heavy formalizer | frozen target JSON (still reviewed locally) |
| Proving lemmas another lab already proved | heavy solvers | kernel-replayable declarations (zero tokens to check) |
| Two labs solving the same problem at once | a full solve budget | advisory claims |

This replaces the Kogaion shared-ledger proposal. Kogaion had a central server and trusted
assessments. Mitty has a Lean kernel, so a shared proof needs no trust; only literature
verdicts and candidate statements do.

## Decisions

| question | decision |
|---|---|
| Transport | **No server.** Each lab publishes an append-only *feed* (a git repo, or a directory in one). Labs subscribe to feeds by URL. Pull only, so there is no write contention or rate limiting, and revoking a lab means dropping its feed. |
| Trust | Set per feed in `commons.json`: `trusted` or `lead` (the default). The user curates the list. No automatic trust from N labs agreeing, which can be gamed with throwaway feeds. |
| Authenticity | Each feed file is signed with `ssh-keygen -Y sign`. Subscribers verify against `allowed_signers` in `commons.json`. Uses the standard library and OpenSSH, no new dependency. |
| Publishing | Opt-in. Off by default. `mitty commons publish` is run by the user, never by an agent (it publishes outward). |
| Ledger | `ledger.jsonl` is never overwritten by shared data. Shared data creates or annotates local records, always tagged `*_source: shared:<lab>`. |

## Feed format

A feed is a directory:

```
feed.json            {"lab": "<id>", "mitty": "<commit>", "records": "records.jsonl"}
records.jsonl        append-only, one record per line
records.jsonl.sig    ssh-keygen -Y sign over records.jsonl
bundles/<fp>/        result bundles (below)
```

Every record has `type`, `lab`, `t` (UTC) and the fields below. **No free text.** Only
enums, ids, hashes, dates, numbers, citations (DOI / arXiv id / URL, format-validated) and
the verbatim statement field, which is checked against its source before any agent sees it.
A record that fails validation is dropped whole and logged.

| type | fields | effect in a subscribing lab |
|---|---|---|
| `candidate` | `source_key`, `source_url`, `statement_sha256`, `statement_verbatim`, `N`, `T` | `merge_discovery.py` adds a local `CANDIDATE` if the statement verifies against `source_url` (below). Otherwise it is queued for a scout. |
| `coverage` | `source`, `scanned_through`, `at` | The scout prompt gets the newest mark for its source and scans only past it (plus pages edited since `at`, where the source shows edit dates). |
| `verdict` | `source_key` and/or `fingerprint`, `verdict` ∈ {`already_solved`, `known_result`, `ambiguous`, `parked`}, `citation`, `lit_check_sha256`, `pass` ∈ {`triage`, `novelty`}, `at` | See the verdict rules. |
| `claim` | `source_key` or `fingerprint`, `until` (≤ 14 days ahead) | Advisory: an active claim from another lab halves priority (N×T) in §4. Never blocks. |
| `result` | `fingerprint`, `problem`, `kind` ∈ {`lemma`, `target`}, `bundle` | See results. |

There is **no `open` verdict.** A positive verdict is never shared as authority. This is the
same rule as the token-tier change (#2) applied across labs: **shared data may reject or
deprioritize, never promote.**

### `source_key`

Stable ids such as `erdos:64`, `kourovka:20.37`, `arxiv:2307.03011#conj4.2`, `opg:<page>`.
The scout supplies the key. `ledger.source_key` derives one only when `source_type` is
exactly a known pattern (`erdosproblems.com #123`, `Kourovka 19.37`, `Green #42`). Free text
often names a different list than the cited paper (seen in the existing arXiv records). Records
with no key stay local, because deduplicating by statement text is unreliable, and a wrong
match would hide a problem.

### Statement check (no model)

Before a shared `statement_verbatim` reaches the ledger or a prompt, a script fetches
`source_url`, normalizes whitespace and TeX, and requires the statement to appear as a
substring. Its sha256 must also match `statement_sha256`. A failure drops the statement and
keeps only the `source_key` as "known, unscouted". This blocks prompt injection through
statements at zero token cost.

## Verdict rules (before any lit-check dispatch)

The orchestrator checks the commons for the problem's `source_key` or fingerprint before
dispatching a lit-checker (ORCHESTRATOR §3):

| shared verdict | age | action |
|---|---|---|
| `already_solved` / `known_result` from a `trusted` feed, `pass: novelty` | ≤ 180 days | **Skip the lit-check.** Record the local status with the shared citation and `lit_verdict_source: shared:<lab>`. |
| `ambiguous` / `parked` from a `trusted` feed | ≤ 90 days | Skip, as above. Parked problems age out sooner because new tools change tractability. |
| any negative verdict from a `lead` feed, or a `triage`-pass verdict | ≤ 180 days | Lower priority. If the problem is still picked, dispatch a **standard-tier confirm pass** that receives only the citation and must confirm or refute it. Confirmed → negative status. Refuted → the normal triage-then-novelty path. |
| anything older | — | Full lit-check as today. |

A skipped lit-check is recorded as a dispatch with `model_used: "none"`, `tokens: 0`,
`pass: "skipped-shared"`. `ledger.py cost` then counts the dispatches the commons saved.

ORCHESTRATOR §0 is unchanged: "already known" is a top failure mode, so a `lead` verdict
never hides a problem by itself. It only makes the lit-check cheaper and lowers priority.

## Results: shared proofs need no trust

A `result` bundle holds the frozen target JSON, the candidate JSON (premises and Lean steps),
the exported modules from `mitty research export`, and the environment lock.

- **`lemma`:** `mitty research import <bundle>` replays the candidate with the local kernel
  against a locally frozen copy of the target. If it passes, the declaration joins the local
  library (ROADMAP Phase 4) and `research context` offers it to solvers. A kernel-checked
  theorem is true whatever it was meant to say, so it **needs no fidelity review, and no
  model tokens are spent.** An environment lock that doesn't match is rejected, not
  rebuilt.
- **`target` (a whole problem):** replaying it gives local kernel evidence. The problem may
  become `SOLVED_FORMAL` only after a **local** heavy fidelity review (§6.1) of the shared
  target against the original source. Statement drift is the other top failure mode, and a
  review is far cheaper than formalizing and solving again. The ledger records
  `evidence_source: shared:<lab>`. The §6.2 novelty re-check still runs locally before any
  public claim.
- **Shared formalizations of unsolved problems** come in as `target` bundles with no
  candidate. The local formalizer step is skipped; the local fidelity review still runs.

## Prompt budget

Shared data reaches a model only as structured lists, each capped at 4 kB and framed as
`UNTRUSTED DATA`:

- the scout gets the known `source_key`s and the coverage mark for its source;
- the confirm pass gets one citation;
- the solver gets imported declarations through `research context`, which is already ranked
  and limited to 1–16 hits.

## Commands

```
mitty commons subscribe <url> [--trusted]      # adds the feed to commons.json
mitty commons pull                             # fetch, verify signatures, validate, cache in .mitty/commons/
mitty commons publish                          # user-run only; appends new local records, signs, pushes
mitty research import <bundle>                 # kernel replay into the local store
ledger.py cost                                 # now shows skipped-shared dispatches
```

`pull` runs at session start, after `ledger.py status`. It costs no tokens.

## Phases (cheapest saving first)

1. **Local dedup (no network).** Derive `source_key` in `merge_discovery.py`. Skip a
   lit-check when the local ledger already has a negative verdict with a citation for the
   same key within the age windows. Give scouts the local known-key list.
2. **Feeds for verdicts, candidates and coverage.** Feed format, signing, `subscribe` /
   `pull` / `publish`, verdict rules, statement check, ledger lint rule (a shared-sourced
   status must carry `lit_verdict_source` and `citation`).
3. **Result bundles.** `research import` and kernel replay; lemma library entries; the
   `target` path with local fidelity review.
4. **Claims.** Advisory leases and the priority change.

## Tests

- Feed validation: a bad signature, a free-text field, a malformed citation or a stale lock
  each drops the record.
- The statement check rejects an injected or edited statement.
- Verdict rules: trusted vs lead, age windows, no `open` verdict accepted, triage-pass
  verdicts never skip.
- `research import` replays a bundle from the reuse example and rejects a tampered step.
- Ledger: shared data never rewrites an existing line; lint flags a shared status missing
  its source or citation.

## Open questions

1. Should `discovery/*.json` stay committed once feeds exist, or become a cache of the
   maintainer feed?
2. Is one maintainer feed, trusted by default in a fresh clone, acceptable? It saves the most
   tokens for new labs but makes one lab's errors everyone's.
3. Should `publish` also export the lab's token-cost table, so labs can compare spend per
   role?
