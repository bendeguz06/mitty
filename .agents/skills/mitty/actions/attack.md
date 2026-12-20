# attack: one problem, with the user's direction

`py` below is `.venv/bin/python`. Files go in `problems/<slug>/`.

## 1. Intake

Reuse a matching slug if the problem is already in the ledger. Otherwise get the exact statement. For a URL or arXiv id, send a `scout` to copy it verbatim with its citation and known partial results. For plain text, use the user's words. Ask only if a quantifier or definition is truly ambiguous, and record your reading under "Interpretation".

Register it and run the free local checks with `mitty attack - --slug <slug> --mode local [--source-key erdos:123]` and the statement on stdin. Read the report it prints.

## 2. Is it still open?

Run `py scripts/ledger.py reuse <slug>`. If it adopts an earlier verdict, tell the user and stop.

Otherwise send a `lit-checker`, first as a standard-tier triage that can only reject, then on the heavy tier for novelty if the problem survives. Save both in `lit_check.md`. Solved or unclear problems stop here with a citation and a plain explanation.

Then send a `prober` with the statement and the literature report. It writes `probe.md`. Apply its verdict with the table in `ORCHESTRATOR.md` section 3.

## 3. Ask the user for a direction

Stop here. This is the user's decision. Show, in a few lines of plain language:

- what is already known and what exactly is still open
- two to four directions from the probe, best first, each with the idea, honest odds, the main risk and the cheapest test
- which one you would take, and why

Let them pick, combine, reject or write their own. Use the question tool if you have one, otherwise ask and end your turn. Append their answer to `direction.md` in their own words with the date. Workers read that file too.

## 4. Solving round

| Size | Solvers | Critic |
| --- | --- | --- |
| `bare` | 1 on the user's direction | 1 |
| `small` | 2: the user's direction and the strongest rival | 1 |
| `stark` | 3: the user's direction and the two strongest rivals | 1 |

1. If a direction has a cheap test, send a `computer` first. A verified counterexample ends the round.
2. Send the solvers in parallel. Each gets the statement, literature report, `probe.md`, one direction and, after the first round, the earlier critic report. They do not see each other. Attempts go to `attempts/<size>-<n>.md`.
3. Send one `critic` with the statement and all attempts of the round. It writes `attempts/<size>-critic.md`.
4. Add the round to `attempts/rounds.md`: size, directions, who chose them, verdict, obstacle.

If the critic says SOUND, go to step 5. If it says GAP, **ask the user again**: say what blocked the round in one or two sentences, offer the critic's next directions, and recommend either the next size up, another direction or stopping. After a failed `stark` round, recommend stopping unless there is a concrete new idea.

## 5. Draft and five reviews

Save the strongest attempt as `writeup.tex` and compile it. Then run the five reviews of `ORCHESTRATOR.md` section 6, each in a fresh subagent on the heavy tier. To have the other tool review the draft, copy it to `workers/candidate.tex`, which the command reads first, and run `mitty verify <slug> --backend codex` or `--backend claude`. It spends that subscription, so ask first.

Any concrete objection goes to the solvers of the next round, never to the other reviewers. Treat it like a GAP and return to step 4.

## 6. Record

Update the ledger with the status, `result_summary` and `verification_level`. Tell the user what was proved, what the reviewers checked, and that a Lean proof is available as a separate step with `formalize <slug>`. Do not start it.

## Unattended

With `auto`, run one command and report how to follow it:

```sh
mitty attack - --slug <slug> --auto --backend <claude or codex, the tool you are in> --size <size> < statement.md
mitty resume <slug> --auto --backend <...> --size <size>     # for a registered problem
```

If the user asked to use both subscriptions, list both, for example `--backend claude,codex`. The second takes over when the first reaches its usage limit. Never add one they did not ask for.

It screens the literature, chooses its own directions, escalates `bare`, `small`, `stark`, and reviews the draft with five fresh workers. It uses up to 15 model turns, roughly 420,000 tokens on current estimates. Pass `--budget` if the user named a limit. It follows `direction.md` if the user wrote one. `mitty status <slug>` shows progress, and `problems/<slug>/workers/rounds.json` shows each direction, who chose it and what blocked it.
