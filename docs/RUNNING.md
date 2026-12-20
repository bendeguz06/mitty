# Command line and unattended runs

The [`mitty` skill](../.agents/skills/mitty/SKILL.md) is the usual way to work. This page covers the `mitty` command: free local checks, background workers, limits and packaging. Run it from the checkout root after `source .venv/bin/activate`, or use `python3 -m mitty`.

## Modes

| Flag | What runs | Where it stops |
| --- | --- | --- |
| `--mode local` (default) | Ranks the queue, finds related work, tests encoded algebra | A local report. No model, no cost |
| `--mode economical` | Local work plus one combined literature search and proof attempt | One model turn. A draft stays UNVERIFIED |
| `--mode publication` | The full loop: screening, solving rounds, critic, five reviews, PDF | A reviewed draft, a blocker or a limit |
| `--auto` | The same full loop in the background | The same. Follow `.mitty/auto.log` |

`attack`, `hunt` and `resume` use no model unless you choose a live mode.

## Choose whose subscription pays

`--backend codex` uses your ChatGPT login through Codex. `--backend claude` uses your Claude login through Claude Code. The default is Codex, or Claude if only Claude Code is installed. API keys are ignored on both sides, so a run cannot fall back to paid API use. Check your login with `codex login status` or `claude auth status`.

**Two subscriptions (optional).** `--backend claude,codex` starts on Claude. When Claude reports that its usage limit is reached, Codex takes the same turn and carries on, and the other way round if Codex runs out later. Mitty checks both logins before the first turn. It switches only at a usage limit, never for another error, and it never uses a subscription you did not list. If both are used up, the run pauses with the message from each tool, which usually says when it resets. Finished turns are saved, so `mitty resume` continues from there. `--model` applies to the first backend. `mitty cost` lists every turn, including refused ones, and the ledger records which model did each finished one.

To get a reviewer from the other tool, edit `overrides` in [`mitty/models.json`](../mitty/models.json), for example `"review-3": {"backend": "claude"}`. Such a step stays on that tool and waits for its reset. Or review a finished draft with `mitty verify SLUG --backend claude`.

Try one tiny turn with `python3 scripts/worker_smoke.py --backend claude` or `--backend codex`.

## Attack, hunt, resume

```sh
mitty attack 'x**2 - 2*x*y + y**2 >= 0' --slug square-demo
mitty attack - --slug my-problem --auto --backend claude --size small < statement.md
mitty attack - --slug my-problem --mode publication --budget 450000 < statement.md
mitty hunt --match entropy --limit 3
mitty hunt --mode publication --limit 2 --budget 900000 --problem-budget 450000
mitty resume my-problem --mode publication --direction "Try AM-GM on the volume numerator"
```

- `attack` registers a new problem. `-` reads the statement and its source from stdin. `--source-key erdos:123` allows reuse of a cited negative verdict.
- `--size bare|small|stark` sets the first round to one, two or three solvers. Each failed round moves up one size.
- `--direction` adds your approach to `problems/SLUG/direction.md`. One solver in every round follows it.
- `hunt` ranks open problems by N × T and skips those waiting on you. A live hunt shares its budget across the selected problems.
- `resume` replays finished steps from the cache, then continues. In economical mode it can continue an earlier draft.
- `problems/SLUG/workers/rounds.json` shows every direction, who chose it, the verdict and the obstacle.

## Limits

- All token ceilings are optional. `--budget` is the total for this account, not an increment. `--problem-budget` and `--daily-budget` persist too. `--no-budget` ignores saved ceilings for one run.
- `--max-calls` limits new model turns. The default is 15, which is one problem through all three round sizes and one set of reviews. A run that reaches the limit pauses, and `resume` continues it.
- Add `--dry-run` to see the plan and the smallest useful budget. A cited statement of about 1,500 characters needs roughly 240,000 tokens if the first round succeeds and about 420,000 for the full ladder. These are placeholder estimates from `mitty/models.json` until observed turns replace them.
- **One turn can exceed any ceiling.** Mitty checks before a turn starts and pauses after a turn that exceeds its estimate.
- `mitty cost [SLUG]` shows recorded usage. If a turn was interrupted before it reported usage, continue with `--account-unknown TOKENS`. A turn cut off by a usage limit is counted at its estimate, or at zero if it was refused at once.
- Keep `.mitty/codex.sqlite3`. It holds the cost records and cached answers for both backends.

## Verify, package, formalize

- `mitty verify SLUG` sends `workers/candidate.tex`, or `writeup.tex` if there is no candidate, to five fresh reviewers. Changed text gets new reviews.
- `mitty paper SLUG` builds the PDF and evidence bundle in `.mitty/publications/SLUG/` without a model. Check proofs, citations, authorship and venue rules yourself.
- `mitty formalize SLUG` is the separate Lean step, described in [RESEARCH.md](RESEARCH.md).

## Interactive sessions from the terminal

`mitty session attack "..."`, `hunt`, `resume` or `publish` opens Codex or Claude Code (`--backend`) with the request filled in. Mitty's budgets do not meter interactive sessions or their subagents.

Start with a `bare` round. A round with three solvers has cost about 1.5 million tokens on one problem.

## Precise algebra claims

Single-line polynomial equalities and `>=` claims use real variables by default. For explicit assumptions pass `--algebra FILE` with a JSON list:

```json
[
  {"lhs": "x*(1-x)", "domain": "unit"},
  {"lhs": "a**2+b**2+c**2", "rhs": "a*b+b*c+c*a", "domain": "real"},
  {"lhs": "x**2-y**2", "relation": "=", "equalities": ["x-y"]}
]
```

Use integer coefficients and `+ - * **` with small exponents. Domains are `real`, `nonnegative` or `unit`, the closed unit box. Defaults are `rhs=0` and `relation=>=`. `denominator` divides the whole difference and must be nonzero. `derivative` differentiates the left side. `scale` reports a homogeneous normalization that assumes a positive scale variable. Results are conditional on your encoding. The [examples](../examples/algebra) are hand-prepared demos and rank first only with `--prefer-prepared`.

## Cost baselines

`mitty benchmark` compares recorded spending with the two historical results. Token counts do not map directly to subscription limits.

## Permissions

Long sessions trigger many approval prompts. Both tools let you pre-approve a project's own commands. That is your decision and is not shipped here.

## Repository history

History was rewritten on 2026-11-30 to remove an accidentally committed GAP install (old head `944a7e27`, new head `283cd6f1`). Clones from before that date must be cloned again. On 2026-12-20 the separate Claude Code and Codex branches were merged into `main`. An older clone moves over with `git fetch && git switch main && git pull`.
