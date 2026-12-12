# Black hole entropy bounds

## Replay the standalone Kerr proofs

The [Lean file](KerrEntropy.lean) uses Lean 4.24.0 and the pinned Mathlib in
Mitty's environment. From the checkout root with the pinned packages installed,
run the following offline check.

```sh
.venv/bin/python -m examples.algebra.entropy.check_kerr
```

This compiles in a fresh directory, type-checks the result against the proposed
`Y4` statement in [targets.py](targets.py) and audits six theorems for
unexpected axioms. It does not run reviewers or change the ledger.

| Declaration | Scope |
| --- | --- |
| `KerrEntropy.appendixC` | Lu and Lü, [Appendix C (93)](https://arxiv.org/pdf/2507.17812v1#page=22), including the separate corner equality |
| `KerrEntropy.bracket_pos` | Strict positivity off that corner in the closed square of squared plot coordinates |
| `KerrSharp.sharp` | Strengthened inequality and equality case on the closed intrinsic domain |
| `KerrPole.bound` | Strict bound for the derivative of the explicit reduced temperature, including zero spin |
| `KerrPole.sharp_constants` | Each of 3/2, 3/8 and 17/4 is separately maximal even on positive-temperature states with nonzero spin |
| `KerrPole.pole` | For each admissible nonzero fixed spin, the derivative has one zero, the temperature has a strict maximum and the capacity has a simple pole with negative residue |

The calculus uses $u=g^2S/\pi$, $q=(2g^2J)^2$, and the reduced temperature
$4\pi T/g$ for $g>0$. The proof assumes this formula and its event horizon
domain. It does not derive the physical model from the metric, cover the
alternative constraint $K$ or prove the dilaton result. The earlier phase
diagram and fixed-$J$ formula appear in [Anninos and Anous, Section 3 and
Appendix A](https://arxiv.org/pdf/1002.1717#page=10).

## Review the draft and the proposed ledger targets

From the checkout root, run an offline preflight with the pinned Lean environment and Python virtual environment installed.

```sh
.venv/bin/python -m examples.algebra.entropy.run --daily-budget 600000 --budget 300000
```

The preflight runs the exact SymPy checks, compiles the paper and checks that both proposed statements elaborate in Lean. It spends no model tokens. Add `--live` to authorize the full run with a ChatGPT-authenticated Codex CLI. Add `--claim kerr` or `--claim emd` to select one claim.

The example sets a 600,000-token checkout-wide ceiling for the current UTC day and an absolute 300,000-token ceiling for each problem and its account. Existing usage counts. A single call can exceed the ceiling.

Each claim gets the same draft and its own original ledger statement. The runner requests the standard five paper checks. Only a fully verified paper can proceed to the separate Lean target review. The reviewer must approve the exact target fingerprint before Mitty freezes it and attempts a kernel-checked proof. The targets cover the original Appendix B and C inequalities and the stated endpoint zeros. The stronger estimates and thermodynamic interpretation remain outside these Lean targets.

The live run writes the normal Mitty ledger, budget and research records. Inspect `problems/<slug>/codex/` for the paper and reviews and `problems/<slug>/lean/codex/` for the target and formalization evidence. A stalled attempt can leave a verified paper without a Lean proof. Check `.venv/bin/mitty cost` before retrying. The same command reuses compatible reviews and skips completed claims. Reconcile any differing local manuscript before rerunning.

## Kerr heat-capacity poles

The [unverified companion note](kerr_poles.tex) locates the poles of the physical
fixed-$J$ heat capacity and compares them with the alternative constraint in
Section 4 of the draft. The note and its [exact checks](kerr_poles.py) are
separate from the review manuscript and the proposed Lean target.

Run from the checkout root with SymPy and pdfLaTeX with TikZ installed.

```sh
.venv/bin/python examples/algebra/entropy/kerr_poles.py
mkdir -p output/pdf
for pass in 1 2; do
    pdflatex -no-shell-escape -halt-on-error -output-directory=output/pdf \
        -jobname=kerr-poles-unverified examples/algebra/entropy/kerr_poles.tex || break
done
```
