# Mitty

**Bring an open problem in mathematics or physics. Mitty checks what is known, asks you which way to attack, and has AI agents write a draft that five independent reviews try to break.**

It runs in Claude Code and in Codex, from the same checkout and with the same commands.

```text
/mitty attack "Hod's bound T >= 4*pi*M on light-speed circular orbits holds for every Kerr-Newman black hole (arXiv:2503.21218)"
```

That is one of the [results](#results) below. The paper had checked the bound only numerically. Mitty proved it for every Kerr–Newman black hole, found a sharper bound, and had the Lean proof checker confirm both.

## Quick start

You need git, Python 3.12 or newer, and [Claude Code](https://claude.com/claude-code) or [Codex](https://developers.openai.com/codex) with a subscription login. On Windows, use WSL2. [INSTALL.md](INSTALL.md) has the details.

```sh
git clone https://github.com/bendeguz06/mitty.git
cd mitty
./setup.sh
```

Then open your tool in that folder:

| | Claude Code | Codex |
| --- | --- | --- |
| Start | `claude` | `codex` |
| Solve a problem | `/mitty attack <statement, link or arXiv id>` | `$mitty attack <...>` |
| Find problems worth solving | `/mitty hunt [topic]` | `$mitty hunt [topic]` |
| Continue where you stopped | `/mitty resume` | `$mitty resume` |
| Package a finished draft | `/mitty publish <slug>` | `$mitty publish <slug>` |
| Make a Lean proof of it | `/mitty formalize <slug>` | `$mitty formalize <slug>` |

## How it works

```mermaid
flowchart LR
    P(["Your problem"]) --> L["Literature check<br/>still open?"]
    L --> D{{"You choose<br/>a direction"}}
    D --> S["Solving round<br/>1 to 3 solvers"]
    S --> C["Critic<br/>weakest step"]
    C -->|gap| D
    C -->|sound| R["Five reviews"]
    R -->|objection| D
    R -->|all pass| W(["Solved draft"])
    W -.->|only if you ask| F["Lean pipeline"]
```

1. **Check.** Agents search papers, citations and code repositories for an existing solution. Many "open" problems are already solved, and those stop here.
2. **You choose.** Mitty shows two to four ways to attack, each with honest odds and the main risk. Pick one, combine them, or write your own. It asks again only when a round fails.
3. **Solve.** Solvers work separately on paper and with computation. A critic picks the strongest attempt and tests its weakest step.
4. **Review.** Five fresh agents see only the problem and the draft. One checks that it proves the original statement, one checks that it is new, and three look for the error. One real objection sends it back.

Work starts small and grows only when it has to:

| Round | Solvers | Critic | Used |
| --- | --- | --- | --- |
| `bare` | 1 | 1 | first |
| `small` | 2 | 1 | if `bare` fails |
| `stark` | 3 | 1 | if `small` fails |

Name a size to start there, as in `/mitty attack small ...`.

### Without you

Add `auto` and Mitty runs the same loop in the background, chooses its own directions and writes down why:

```text
/mitty attack auto "your problem"
```

From a terminal, use `mitty attack "your problem" --auto --backend claude` or `--backend codex`. You can set token limits, follow progress with `mitty status`, and redirect it later with `mitty resume SLUG --auto --direction "try this instead"`. A full run can use several hundred thousand tokens of your subscription. See [unattended runs](docs/RUNNING.md).

Ranking the queue and testing algebra cost nothing: `mitty hunt` and `mitty attack` use no model unless you ask for one.

## What "solved" means

AI proofs of open problems are usually wrong, so a status is never higher than its evidence.

| Status | Evidence |
| --- | --- |
| `SOLVED_INFORMAL` | A complete draft passed all five reviews. Reviewers are AI agents and can be wrong, so have an expert read it before you rely on it. |
| `PARTIAL` | The same, for a special case or a weaker bound. |
| `SOLVED_FORMAL` | The Lean kernel also checked a proof of the whole statement. |
| `UNVERIFIED` | A draft exists but has not passed. |

**Lean is a separate pipeline.** It never runs during solving. Once a draft is solved, `formalize` translates it into Lean 4 with Mathlib and [Physlib](https://github.com/leanprover-community/physlib), freezes the reviewed statement, and lets the kernel decide. See [the Lean workflow](docs/RESEARCH.md).

Mitty never submits or publishes anything by itself.

## Results

Generated from [the ledger](ledger.jsonl). [STATUS.md](STATUS.md) has the full queue.

<!-- scoreboard:start -->
| status | problem | result | verification |
|---|---|---|---|
| SOLVED_INFORMAL | [`cclp-ads5-reverse-isoperimetric-abq-negative`](problems/cclp-ads5-reverse-isoperimetric-abq-negative/) | The Cvetic-Gibbons-Kubiznak-Pope reverse isoperimetric inequality R >= 1 holds for every D=5 CCLP black hole (minimal gauged supergravity) with r+ > 0, g >= 0, a^2 g^2 < 1, b^2 g^2 < 1, A > 0 and ANY sign of abq, with eq | independent verifiers |
| SOLVED_INFORMAL | [`kerr-de-sitter-global-entropy-estimate`](problems/kerr-de-sitter-global-entropy-estimate/) | Kerr-de Sitter at fixed J (J=ma/Xi^2, alpha=1/(2 sqrt(2 pi)), u=g^2 S/pi): B + 3tau/2 + 3tau^2/8 + 17u/4 <= 1 on the event-horizon branch with T>0 and its T=0 boundary, equality only at extremal flat Kerr, each coefficie | fidelity MATCHES |
| PARTIAL | [`horak-rosa-extended-petersen-class-1`](problems/horak-rosa-extended-petersen-class-1/) | Horak-Rosa (as restated in arXiv:2411.10046, problem hahn1): every extended Petersen graph XP(4k+1,S), S any k-subset of {1..2k}, is Class 1 - verified for all k = 2..11 (every S; explicit (2k+1)-edge-colouring certifica | independent verifiers |
<!-- scoreboard:end -->

## Find your way around

| Path | What it holds |
| --- | --- |
| [`ORCHESTRATOR.md`](ORCHESTRATOR.md) | The research protocol that both tools follow |
| [`.agents/skills/mitty/`](.agents/skills/mitty/) | The shared skill, its actions and the agents' role prompts |
| [`problems/`](problems/) | One folder per problem: statement, literature, attempts, reviews, draft |
| [`ledger.jsonl`](ledger.jsonl), [`CONTEXT.md`](CONTEXT.md), [`history/`](history/) | Every status and its cost, the current handoff, and earlier reports |
| [`mitty/`](mitty/), [`scripts/`](scripts/), [`tests/`](tests/) | The command line, background workers, Lean checker and tools |
| [`docs/`](docs/) | [Command line](docs/RUNNING.md), [Lean](docs/RESEARCH.md), [architecture](docs/ARCHITECTURE.md), [roadmap](docs/ROADMAP.md) |

To contribute a result or a fix, read [CONTRIBUTING.md](CONTRIBUTING.md).

Mitty builds on [Kogaion](https://github.com/TRBF/kogaion) for problem discovery, literature review and adversarial checking. Its [original ledger](archive/kogaion/ledger.jsonl) is archived here with attribution. [MIT license](LICENSE).
