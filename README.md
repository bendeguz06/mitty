# Mitty

Mitty is a research project on logic-first AI agents for symbolic reasoning. It builds on [Kogaion](https://github.com/TRBF/kogaion) for problem discovery, literature review and adversarial checking. Mitty adds a Lean workflow for mathematical and physical claims. A reviewer checks the translation of the original question, a solver proposes a proof, and Lean checks it against the reviewed statement.

## Follow a problem through the system

| Stage | Where it happens | What it produces |
| --- | --- | --- |
| Discover or submit | `mitty codex hunt` or `attack` or the Claude Code skills, `ORCHESTRATOR.md`, `plugin/` | A problem directory with the statement, literature and attempts |
| Review and freeze | `mitty research fingerprint` and `freeze` | A reviewed Lean target tied to its assumptions, imports and environment |
| Retrieve and verify | `mitty research context` and `verify` | Ranked local or library premises, a kernel-checked theorem and its axiom and dependency records |
| Reuse and report | `mitty research export`, `problems/`, `ledger.jsonl` | Replayable Lean source, per-problem evidence and a research history |

Run Codex from the checkout with its usual CLI login. Supply the original statement as an argument or on standard input.

```sh
codex login status
python3 -m mitty codex attack - < conjecture.txt
python3 -m mitty codex hunt resume
```

Both Codex and Claude Code use the roles in `plugin/agents/` and the research workflow in `ORCHESTRATOR.md`. For Claude Code, start `claude` and use `/attack` or `/hunt`. The deterministic examples below run without a model account. See [CLI options, output and cancellation](docs/RUNNING.md#codex-cli).

## Run the first proof

Install Python 3.10+ and [elan](https://github.com/leanprover/elan), then run from the repository root. The inherited Kogaion scientific tools require Python 3.12+.

```sh
elan toolchain install "$(cat lean-toolchain)"
python3 scripts/demo_reuse.py .mitty/demo
python3 -m mitty research --store .mitty/demo/research.sqlite3 show empty-payload
```

The first worker proves a cancellation lemma. The second retrieves it and uses it to prove a statement about packet lengths. The demo writes the proof dependencies to `.mitty/demo/evidence.json` and exports Lean source under `.mitty/demo/lean/`.

## Verify a physics result

This example asks whether an ideal one-dimensional spring exerts a restoring force proportional to displacement. The reviewed target quantifies over the oscillator model, which supplies positive mass and stiffness. The selected Physlib release calls its modules `PhysLean`.

```sh
(cd mitty/environment && lake exe cache get && lake build PhysLean.ClassicalMechanics.HarmonicOscillator.Basic)
python3 -m mitty research doctor
fp=$(python3 -m mitty research freeze examples/physics/spring-force.target.json examples/physics/spring-force.review.json)
python3 -m mitty research context spring-force "$fp" --query 'HarmonicOscillator force_eq_linear' --limit 1 > .mitty/spring-context.json
```

Use `jq` to submit the theorem returned by that search as a one-step proof. The verifier checks the proof, records its actual dependencies and exports the declaration for replay.

```sh
jq '{fingerprint, offer, premises: [], steps: ["exact " + .premises[0].name]}' .mitty/spring-context.json > .mitty/spring-candidate.json
python3 -m mitty research verify spring-force .mitty/spring-candidate.json
python3 -m mitty research export "$fp" .mitty/spring-lean
```

The expected direct dependency is `ClassicalMechanics.HarmonicOscillator.force_eq_linear`. You can supply a different reviewed target and import the modules it needs. See [running a research session](docs/RESEARCH.md) and [upgrading Lean and the libraries together](docs/COMPATIBILITY.md).

## Run a problem sheet with a model

The sheet CLI stores one sheet, its agents and their outputs in a local SQLite lab. Choose a fresh lab path. The Codex provider uses your CLI login and configured model. Supply `--model NAME` to override it for one agent. Markdown, text and LaTeX work directly. Text-based PDFs require Poppler's `pdftotext`.

```sh
python3 -m mitty --lab exercises.lab init examples/sheet.md
python3 -m mitty --lab exercises.lab add-agent Ada --role formalizer --provider codex
python3 -m mitty --lab exercises.lab show
python3 -m mitty --lab exercises.lab run --profile physlib
```

The existing HTTP providers also accept named models, for example `--provider openai --model "$OPENAI_MODEL"` with `OPENAI_API_KEY` set.

The sheet profile guides the agent's drafts. Choose `auto` for per-goal guidance, `mathlib` for mathematical reasoning or `physlib` for physical models and assumptions. Research verification uses the imports in the reviewed target. Use `results RUN_ID` to read a sheet run and `trace RUN_ID` to inspect its propositional proof checks.

## Historical research scoreboard

The entries below come from the inherited Kogaion ledger. Each problem directory contains the evidence for its recorded status. Kogaion's code and research tooling are distributed under the [MIT license](LICENSE).
<!-- scoreboard:start -->
| status | problem | result | verification |
|---|---|---|---|
| SOLVED_FORMAL | [`lattice-sensitivity-zd-colorings`](problems/lattice-sensitivity-zd-colorings/) | PROVED (exactly as stated): Boppana arXiv:1207.1824 Conjecture 1 (attributed to Aaronson) -- there exist constants c, k such that every nontrivial 2-colouring C of Z^d (origin red, a blue point on each axis) satisfies d  | Lean 4, 0 sorry |
| SOLVED_FORMAL | [`myers-perry-single-spin-thermo-volumetric-inequality`](problems/myers-perry-single-spin-thermo-volumetric-inequality/) | DISPROVED (claim refuted as written): arXiv:2609.14108v1 claims singly-rotating asymptotically flat Myers-Perry black holes satisfy the thermo-volumetric inequality (16piM/((D-2)A))^{1/(D-3)} >= ((D-1)V/A)^{1/(D-1)} in a | independent verifiers |
| PARTIAL | [`barat-non-nested-matching-ordered-ramsey`](problems/barat-non-nested-matching-ordered-ramsey/) | Barat-Gyarfas-Toth Conjecture 2.5 (R(n) = 3n-1 for monochromatic non-nested n-matchings in 2-coloured ordered K_m) verified for n = 4, 5, 6, 7: R(4)=11, R(5)=14, R(6)=17, R(7)=20, each with an explicit lower-bound colour | DRAT certificates + independent verifiers |
| PARTIAL | [`behague-hypercube-connected-1-factorization-r-d`](problems/behague-hypercube-connected-1-factorization-r-d/) | r(d) = 3 for every 3 <= d <= 54 (previously known only for d = 3, 4, 6): there is a 1-factorization of Q_d in which every 3 perfect matchings have connected union | independent verifiers |
| PARTIAL | [`hahn-rainbow-connection-dirac-rc2`](problems/hahn-rainbow-connection-dirac-rc2/) | Caro-Lev-Roditty-Tuza-Yuster Problem 4.3 / Hahn: every non-complete graph with delta >= ceil(n/2) has rc = 2 for all n <= 12 (exhaustive; n <= 11 independently re-verified by a second exact solver; n = 12 (495,369,039 gr | DRAT certificates + independent verifiers |
| PARTIAL | [`intersecting-triangulations-ekr`](problems/intersecting-triangulations-ekr/) | Kalai-Meagher conjecture holds for N = 10: every intersecting family of triangulations of a convex 10-gon has at most C_7 = 429 members, and the only maximum families are the 10 ear-stars (Ellis uniqueness version) | DRAT certificates + independent verifiers |
| PARTIAL | [`kardos-strong-6-edge-colouring-truncated-cubic`](problems/kardos-strong-6-edge-colouring-truncated-cubic/) | Kardos question (chi_s(T(G)) = 6 for every simple cubic G): verified for all 7,875,918 connected simple cubic G with n <= 22 and all bridged G with n <= 24 (previously: bases <= 4 vertices) | independent verifiers |
| PARTIAL | [`kourovka-21-130-sun-distinct-cyclic-sums`](problems/kourovka-21-130-sun-distinct-cyclic-sums/) | Sun conjecture (Kourovka 21.130) proved in new cases: (R1) all \|A\| <= 9 in every finite abelian group of odd order (exhaustive universal relation-pattern certificate up to S_n symmetry: 5,096 orbits at n=8, 212,775 at  | independent verifiers |
| PARTIAL | [`meunier-stable-kneser-chromatic-number`](problems/meunier-stable-kneser-chromatic-number/) | (A) THEOREM (verified 3/3, conditional on Talbot 2003 Thm 3 uniqueness): for all s >= 3, k >= 2 with 2s > k^2-k-4, chi(KG_s(sk+2,k)) = s+2, i.e | DRAT certificates + independent verifiers |
| PARTIAL | [`rectangle-free-grid-5-coloring`](problems/rectangle-free-grid-5-coloring/) | Four previously open grid sizes (11x36, 11x37, 11x38, 12x36) admit rectangle-free 5-colourings (explicit certificates); hence the max 5-colourable width for 12 rows is exactly 36, and G_{12,37}, G_{13,36} (and transposes | Lean 4 certificates |
<!-- scoreboard:end -->
