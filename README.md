# Mitty

Mitty is an automated theorem proving (ATP) agent for mathematics and physics. Its first task is to turn a problem from a sheet into a faithful Lean statement.

## Local web interface

From the checkout, run `python3 -m mitty web` and open [Mitty](http://127.0.0.1:8765). Paste a problem or sheet in the prompt box. **Lab settings** controls the agent roster, each agent’s role, provider and model, and how often Lean checks a certificate. The **Prompt** tab streams public responses. **Lean formalization** shows Lean drafts as they arrive, plus the exact certificate source sent to the local checker and its verdict. **Proof graph** groups reported approaches by agent and connects steps to their premises. Expand step details to read complete claims. Proposed lemmas and resolution steps can appear in the graph even when the current propositional verifier cannot check them.

Set the selected providers' API keys in the server environment before launch. The browser shows which keys are configured. Settings start from the selected CLI lab's roster when available and saved edits persist in this browser. Each submission saves its own prompt, roster, outputs, and traces in a CLI-compatible database under `.mitty/<lab filename>/runs/`. To use another roster or port, run `python3 -m mitty --lab NAME.lab web --port 8766`.

## Repository layout

The [Analysis I and II pilot](formalizations/analysis/PILOT.md) pairs the German script with the checked Lean edition. From a fresh checkout, run `python3 formalizations/analysis/init_lab.py` to create its local Mitty lab.

| Path | Purpose |
| --- | --- |
| `mitty/cli.py` | User commands and the installed `mitty` entry point |
| `mitty/lab.py`, `mitty/runner.py` | Sheet intake, SQLite labs, agent execution, and run history |
| `mitty/agents.py`, `mitty/providers.py` | Agent roles and calls to OpenAI, Anthropic, and DeepSeek |
| `mitty/lean.py` | Certificate parsing and replay with the packaged Lean toolchain pin |
| `examples/` | A starter problem sheet |
| `tests/` | Offline regression tests for the lab workflow |
| `docs/` | Research specification and Mitty policy |

Run from a checkout with `python3 -m mitty`. To install the `mitty` command, run `python3 -m pip install -e .` in a virtual environment. Run the tests from the repository root with `python3 -m unittest discover -s tests`.

## Intended interface

A student gives **Mitty** a sheet and a request such as “Formalize exercise 2.” Mitty uses the default lab and returns the extracted problem, its proposed Lean statement, and any assumptions that need clarification.

The **lab** is an internal, reusable configuration. It specifies which agents participate, their roles, providers and models, the proving profiles available to them, and their compute limits. Selecting a different lab is an optional setting.

A **run** is one attempt at a task. It ties the sheet and selected exercise to a snapshot of the lab configuration, intermediate outputs, verification status, time, and cost. Running the same exercise with two labs lets you measure, for example, whether adding an independent reviewer improves the formalization.

## Current prototype CLI

The prototype exposes the lab controls directly and stores one sheet per lab database. The commands below exercise that implementation. Requires Python 3.10+ and, for text-based PDFs, Poppler's `pdftotext`. Markdown, text, and LaTeX inputs use the Python standard library alone.

```sh
python3 -m mitty init examples/sheet.md
python3 -m mitty add-agent Ada --role formalizer --provider openai --model gpt-4.1
python3 -m mitty add-agent Emmy --role reviewer --provider anthropic --model claude-sonnet-4-6
python3 -m mitty add-agent Sofia --role retriever --provider deepseek --model deepseek-flash
python3 -m mitty show
python3 -m mitty run
python3 -m mitty results RUN_ID
```

The commands above create `mitty.lab` in the current directory. To use a different sheet, supply `--lab NAME.lab` before each subcommand and pass the sheet path to `init`. Each lab stores a snapshot of the extracted sheet text, its agents, and their run history. Agents run in registration order. Each receives the original sheet and the preceding agents' labeled outputs for that run. Use a built-in role or describe a custom purpose with `--role`.

Set the API key for each configured provider in the environment before invoking `run`: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, or `DEEPSEEK_API_KEY`. Choose model IDs available to your account. Only `run` sends the extracted sheet and earlier outputs to the selected providers. It prints a run ID and saves each result with status, elapsed time, and reported token usage. A failed or truncated response is labeled and the remaining agents continue.

This first implementation produces candidate Lean statements, reviews, and suggested library matches. General sheet-statement elaboration and the equivalent-formulation index are specified in [SPEC.md](docs/SPEC.md) for subsequent implementation. PDF imports use the text layer and require a transcription for essential figures.

## Inspecting Lean proof actions

Agents can submit a propositional certificate with named hypotheses, steps, and a goal. The lab checks supported proof applications with the local Lean executable. Install the toolchain named in `lean-toolchain` using elan. Run `python3 -m mitty run --checks checkpoint` to check each complete certificate once, or use `--checks each` to replay after each proposed step. Read the recorded actions with `python3 -m mitty trace RUN_ID`. Each certificate checks a goal supplied by the agent. Full Mathlib or Physlib replay and automatic alignment to the original exercise remain future work. The checker processes certificates after an agent responds; its reports are available to subsequent agents.

[Mitty policy](docs/POLICY.md) defines the evidence required for proof claims and the experiment for reducing token use.
