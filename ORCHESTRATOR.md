# The Mitty orchestrator

Mitty takes an open problem, finds out what is known, asks a human which way to attack, and has fresh AI agents write a draft that five independent reviews try to break. A draft that survives is the main product. Lean is a separate pipeline that starts from a solved draft.

Two drivers follow this document:

- **A session** in Claude Code or Codex, through the shared [`mitty` skill](.agents/skills/mitty/SKILL.md). It stops for your direction.
- **The controller**, `mitty attack`, `hunt` or `resume` with `--mode publication` or `--auto`. It never stops for direction. Sections 4 and 10 describe the differences.

## 0. Honesty rules

1. **A false "solved" is the worst outcome.** It is worse than solving nothing. Treat every claimed proof as wrong until it survives section 6.
2. **Statement drift is the first failure mode.** The statement proved must be the original one, not a special case, a weaker variant, a misread quantifier, another normalization or "for sufficiently large n". A narrower result is PARTIAL.
3. **"Already known" is the second failure mode.** Lists of open problems are often stale. Search before solving, and search again for the theorem, method and lemmas afterwards.
4. Never state a result more strongly than its evidence. Never delete or downgrade a record of failure.
5. If you are unsure, the status is `UNVERIFIED`.

Never submit, post or publish anything outside this checkout without explicit authorization.

## 1. The loop

| Step | Who | Result |
| --- | --- | --- |
| Intake | orchestrator, `scout` for links | `statement.md` with the verbatim statement and source |
| Still open? | `lit-checker`, twice | `lit_check.md`, `github_search.md` |
| Worth a round? | `prober` | `probe.md` with a verdict and two to four directions |
| **Direction** | **you** | `direction.md` |
| Solving round | `solver`s, `computer`, one `critic` | `attempts/`, `compute/` |
| Stuck? | **you**, then a larger round | `attempts/rounds.md` |
| Draft and five reviews | `verifier`s, `lit-checker` | `writeup.tex`, `verification*.md`, `novelty_check.md` |
| Record | orchestrator | `ledger.jsonl`, generated `STATUS.md` |
| Later, if you ask | `formalizer`, `verifier` | `lean/` (section 9) |

All files are in `problems/<slug>/`. The controller keeps its own reports in `problems/<slug>/workers/`. The ledger is append-only and is the memory of the lab.

## 2. Finding and ranking problems

Sources, roughly in order: erdosproblems.com, open questions in recent arXiv papers and surveys, Ben Green's list, the Kourovka and Dniester notebooks, Open Problem Garden, workshop lists, highly voted unanswered MathOverflow questions, and Wikipedia's lists. In physics, look for inequalities and conjectures that the paper supports only numerically.

Labs running in parallel share problems, claims and source coverage through the [catalogue](docs/CATALOGUE.md). Read it before scouting, sweep only sources it lists as missing or due, and claim a shared problem before working on it. If there is no catalogue yet, continue with the local ledger.

Exclude machine-generated conjectures nobody has studied, homework, and statements that cannot be pinned down.

- **Notability N (1–5):** 5 famous or prize of at least $500, 4 named and cited in surveys, 3 on a curated list with literature, 2 from one well-cited paper, 1 obscure.
- **Tractability T (0–1):** the honest chance that a strong effort with proof and computation settles it. Start from the probe's estimate. Finite obstructions, a plausible counterexample search, recent near misses and short clean statements raise it.
- **Priority is N³ × T.** Notability dominates: an N = 4 problem at T = 0.05 (priority 3.2) outranks an N = 1 footnote at T = 0.9 (0.9), and N = 5 at T = 0.03 (3.75) outranks N = 2 at T = 0.4 (3.2). Small preprint checks are still worth doing between harder problems, but they no longer fill the queue.

## 3. Literature check and probe

Run `scripts/ledger.py reuse <slug>` first. It adopts a recent cited negative verdict for the same `source_key`.

1. **Triage** on the standard tier. It may only reject, with a citation. It reads any `lit_check.md` already in `problems/<slug>/` in full and runs `scripts/github_search.py`. A public claim of the exact result, even unrefereed, stops the problem as `AMBIGUOUS`.
2. **Novelty** on the heavy tier, for problems that survive. It alone can set `OPEN`. It traces forward citations and runs `scripts/github_search.py`, because AI-assisted and formal results often appear there first.
3. **Probe** on the heavy tier. One verbal attempt without web or code, about 50,000 tokens at most.

| Probe verdict | What happens |
| --- | --- |
| `TRACTABLE`, `HARD` | Go to the direction step with the probe's estimate as T. |
| `ALREADY_SETTLED` | `KNOWN_RESULT` or `ALREADY_SOLVED`, with the citation. |
| `TRIVIAL` | If the question is open in the literature, save the argument as `attempts/probe-proof.md`, have a `computer` check every identity, and send it to section 6. Otherwise `TRIVIAL`, which is a skip label and never a result. |
| `ILL_POSED` | `AMBIGUOUS`, saying exactly what is unclear. |

If what remains open is narrower than the original, add it to `statement.md` under `## Residual (as of <date>)` and set `residual` in the ledger. Keep the original verbatim. A result on the residual is PARTIAL unless it settles the original together with the cited known results (`settles_original`). If the source probably meant a different statement, open that as a new problem with `scripts/new_problem.py <slug> --parent <this slug>`.

## 4. Direction: the human's part

The orchestrator asks for direction twice: once after the probe, and again whenever a round fails. It shows what is known, two to four directions with odds and risks, and its own recommendation. The answer goes to `direction.md` in the user's words. The newest entry leads.

- `attack` waits for the answer.
- `hunt` takes its best direction, records why, and follows `direction.md` from the next round if the user adds to it.
- The controller reads `direction.md` when a run starts. To redirect it, resume with `--direction "..."`. A new direction starts again at the first round size.

Direction decides where to look. It never lowers the bar in section 6.

## 5. Solving rounds

| Size | Solvers | Critic |
| --- | --- | --- |
| `bare` | 1 | 1 |
| `small` | 2, on different directions | 1 |
| `stark` | 3, on different directions | 1 |

Start with `bare` unless the user names a size. A failed round moves up one size. Solvers work on paper, in parallel, and never see each other's work. Cheap computation comes first: small cases, counterexample searches and numerical tests of a lemma before anyone proves it. Solvers of the next round get the critic's report and proved lemmas, not the old conversation.

Stop when `stark` fails, when two solvers hit the same obstacle and the critic has no new idea, or when the user says so. Record the best partial results and the obstacle, and set `STALLED`. Reopen only for a new idea, tool or paper.

## 6. Five reviews

Each reviewer is fresh, on the heavy tier, and sees only the original statement, its source and the draft. No reviewer sees the solving work or another review.

1. **Fidelity.** A `verifier` compares the theorem with the original word by word. Give it `scripts/statement_view.py <slug> --original`.
2. **Novelty.** A `lit-checker` searches for the theorem, the method and the key lemmas. Ledger pass name: `recheck`.
3. **Three adversarial reviews.** Each `verifier` is told that the proof is probably wrong and looks for the error. All three must fail to find a real gap.

A concrete objection sends the draft back to section 5. Computation that carries the proof must be rerun independently.

| Status | Needs |
| --- | --- |
| `SOLVED_INFORMAL` | Fidelity MATCHES, not known, three CORRECT, and `writeup.tex`. `ledger.py` refuses it without the evidence. |
| `PARTIAL` | The same evidence for a special case or weaker bound, labelled as such. |
| `SOLVED_FORMAL` | Section 9: the Lean kernel accepted the whole frozen target. |
| `UNVERIFIED` | A draft exists and has not passed every review. |
| `STALLED`, `KNOWN_RESULT`, `ALREADY_SOLVED`, `TRIVIAL`, `AMBIGUOUS` | A reason or citation. |

## 7. Models and the token ledger

| Tier | Claude Code | Codex | Used for |
| --- | --- | --- | --- |
| heavy | `opus` | default model, high effort | `solver`, `critic`, `verifier`, `prober`, `formalizer`, novelty, and any computation that is evidence |
| standard | `sonnet` | default model, medium effort | `scout`, triage, exploratory `computer` |
| light | `haiku` | default model, low effort | mechanical chores without mathematics |

A cheaper run may reject, never promote. If it fails or comes back incomplete, repeat it once on the heavy tier. Use one model per role within a round. Reviewers from the other tool are welcome, because they fail differently.

After each subagent returns, record it:

```sh
.venv/bin/python scripts/ledger.py upsert '{"slug":S,"agent":ROLE,"pass":PASS,"model_used":M,"tokens":N,"verdict":V}'
```

The pass is the role's step, such as `triage`, `novelty`, `probe`, `small-2`, `critic-small`, `fidelity`, `recheck` or `review-1`. Review verdicts start with CORRECT, GAP or WRONG. `ledger.py cost [slug]` shows the spend.

## 8. Budget

The round sizes are the budget. Verification is never cut short to save tokens. A problem that only extends a computation gets one round: record the range reached and stop.

## 9. Formalization, a separate pipeline

Only the user starts it, on a `SOLVED_INFORMAL` or `PARTIAL` draft, with the skill's `formalize` action or `mitty formalize <slug>`. Attack and hunt never do.

1. A `formalizer` drafts a Lean target from the original source statement, with every physical assumption as a hypothesis.
2. A separate `verifier` approves its fidelity, tied to the exact fingerprint.
3. The target is frozen. The formalizer translates the paper proof, with its own reviewed target for each useful lemma.
4. The kernel checks the proof against the frozen target and audits its axioms.

Success sets `SOLVED_FORMAL`. A failed attempt leaves the paper status alone. A real error found in the paper proof sends the draft back to section 6. See [the Lean workflow](docs/RESEARCH.md).

## 10. The unattended controller

The controller runs sections 3 to 6 with one metered worker turn per step on the Claude or Codex subscription you choose with `--backend`. One screening turn covers the literature check and proposes the directions.

- **Isolation.** Every worker runs in an empty temporary directory without shell, file access or delegation. Search is on only for literature and source checks. Only a Codex draft in economical mode continues an earlier thread. The controller never executes code a model wrote. It checks integer polynomial identities with its own parser and compiles LaTeX with shell escape disabled.
- **Evidence.** Each answer is cached by problem, step, prompt, schema, effort and search mode. Reviews are also keyed by model. Repeating a command replays finished steps for free. A solved paper stores hashes of the statement, draft and five reviews, and any later change turns the status back to `UNVERIFIED`.
- **Reviews.** The policy is in [`mitty/models.json`](mitty/models.json). `overrides` can set `backend`, `model` or a higher `reasoning_effort` for one step. For example, `"review-3": {"backend": "claude"}` gives a Codex run one Claude reviewer.
- **Spending.** A call is recorded in `.mitty/codex.sqlite3` before it starts, for both backends. A ceiling is checked before each turn against an estimate, so **a single turn can exceed it**. A lock allows one controller per checkout.

[docs/RUNNING.md](docs/RUNNING.md) lists the commands and limits. Records from before 2026-12-20 cite sections of [the previous protocol](archive/paper-first/ORCHESTRATOR.md).
