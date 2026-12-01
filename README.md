# Mitty

Mitty runs Lean-first research from the command line and Claude Code. Start with [the verified research workflow](docs/RESEARCH.md), [the architecture](docs/ARCHITECTURE.md) and [the roadmap](docs/ROADMAP.md). The original Kogaion ledger and Claude Code research tools are included under the [upstream MIT license](LICENSE).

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

Run from a checkout with `python3 -m mitty`. To install the `mitty` command, run `python3 -m pip install -e .` in a virtual environment. Run the full suite from the repository root with `python3 -m pytest tests -q`. Provide the pinned Mathlib packages to include its integration test.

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

## Historical research scoreboard

<!-- scoreboard:start -->
| status | problem | result | verification |
|---|---|---|---|
| SOLVED_FORMAL | [`lattice-sensitivity-zd-colorings`](problems/lattice-sensitivity-zd-colorings/) | PROVED (exactly as stated): Boppana arXiv:1207.1824 Conjecture 1 (attributed to Aaronson) -- there exist constants c, k such that every nontrivial 2-colouring C of Z^d (origin red, a blue point on each axis) satisfies d  | Lean 4, 0 sorry |
| PARTIAL | [`barat-non-nested-matching-ordered-ramsey`](problems/barat-non-nested-matching-ordered-ramsey/) | Barat-Gyarfas-Toth Conjecture 2.5 (R(n) = 3n-1 for monochromatic non-nested n-matchings in 2-coloured ordered K_m) verified for n = 4, 5, 6, 7: R(4)=11, R(5)=14, R(6)=17, R(7)=20, each with an explicit lower-bound colour | DRAT certificates + independent verifiers |
| PARTIAL | [`behague-hypercube-connected-1-factorization-r-d`](problems/behague-hypercube-connected-1-factorization-r-d/) | r(d) = 3 for every 3 <= d <= 54 (previously known only for d = 3, 4, 6): there is a 1-factorization of Q_d in which every 3 perfect matchings have connected union | independent verifiers |
| PARTIAL | [`hahn-rainbow-connection-dirac-rc2`](problems/hahn-rainbow-connection-dirac-rc2/) | Caro-Lev-Roditty-Tuza-Yuster Problem 4.3 / Hahn: every non-complete graph with delta >= ceil(n/2) has rc = 2 for all n <= 12 (exhaustive; n <= 11 independently re-verified by a second exact solver; n = 12 (495,369,039 gr | DRAT certificates + independent verifiers |
| PARTIAL | [`intersecting-triangulations-ekr`](problems/intersecting-triangulations-ekr/) | Kalai-Meagher conjecture holds for N = 10: every intersecting family of triangulations of a convex 10-gon has at most C_7 = 429 members, and the only maximum families are the 10 ear-stars (Ellis uniqueness version) | DRAT certificates + independent verifiers |
| PARTIAL | [`kardos-strong-6-edge-colouring-truncated-cubic`](problems/kardos-strong-6-edge-colouring-truncated-cubic/) | Kardos question (chi_s(T(G)) = 6 for every simple cubic G): verified for all 7,875,918 connected simple cubic G with n <= 22 and all bridged G with n <= 24 (previously: bases <= 4 vertices) | independent verifiers |
| PARTIAL | [`kourovka-21-130-sun-distinct-cyclic-sums`](problems/kourovka-21-130-sun-distinct-cyclic-sums/) | Sun conjecture (Kourovka 21.130) proved in new cases: (R1) all \|A\| <= 9 in every finite abelian group of odd order (exhaustive universal relation-pattern certificate up to S_n symmetry: 5,096 orbits at n=8, 212,775 at  | independent verifiers |
| PARTIAL | [`meunier-stable-kneser-chromatic-number`](problems/meunier-stable-kneser-chromatic-number/) | (A) THEOREM (verified 3/3, conditional on Talbot 2003 Thm 3 uniqueness): for all s >= 3, k >= 2 with 2s > k^2-k-4, chi(KG_s(sk+2,k)) = s+2, i.e | DRAT certificates + independent verifiers |
| PARTIAL | [`rectangle-free-grid-5-coloring`](problems/rectangle-free-grid-5-coloring/) | Four previously open grid sizes (11x36, 11x37, 11x38, 12x36) admit rectangle-free 5-colourings (explicit certificates); hence the max 5-colourable width for 12 rows is exactly 36, and G_{12,37}, G_{13,36} (and transposes | Lean 4 certificates |
<!-- scoreboard:end -->
