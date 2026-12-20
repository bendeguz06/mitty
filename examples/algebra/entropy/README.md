# Black hole entropy bounds

## Replay the proofs

Run this command from the checkout root with Lean 4.24.0 and Mitty's pinned
Mathlib packages installed.

```sh
.venv/bin/python -m examples.algebra.entropy.check_entropy
```

The offline checker compiles [DilatonEntropy.lean](DilatonEntropy.lean) and
[KerrEntropy.lean](KerrEntropy.lean) in fresh directories. It requires the two
Appendix theorems to have the exact types of the proposals in
[targets.py](targets.py), including both endpoint zeros. It prints file hashes
and audits 22 declarations for unexpected axioms. The only dependencies on
axioms were `propext`, `Classical.choice` and `Quot.sound`. To replay just
the 16 Kerr declarations, use `examples.algebra.entropy.check_kerr`.
Neither checker runs workers or modifies the ledger.

| Declarations | What Lean checks |
| --- | --- |
| `Dilaton.appendixB`, `bracket_pos` | [Lu and Lü, Appendix B (88)](https://arxiv.org/pdf/2507.17812v1#page=20), the zero at $(4,0)$ and strict positivity for all $0<N\le4$, $b>0$ |
| `Dilaton.quadratic`, `refined` | Quadratic estimate, explicit gap in Eq. (2) of the [draft](draft.tex), lower bound and equality cases |
| `Dilaton.fixed_charge`, `physical_bound` | Fixed-charge derivative of the horizon data, positive entropy derivative, refined upper bound and equality exactly for $q=0$ or $N=4$ |
| `KerrEntropy.appendixC`, `bracket_pos` | [Appendix C (93)](https://arxiv.org/pdf/2507.17812v1#page=22), with a unique zero at $(1,0)$ in the closed plot square |
| `KerrGeometry.angular`, `area_law`, `temperature` | Angular determinant, integrated area divided by four, and temperature from the radial derivatives of the metric coefficients |
| `KerrGeometry.horizon`, `realize`, `physical_bound` | Map to the positive-temperature domain, reverse construction of horizon parameters and the fixed-angular-momentum derivative bound |
| `KerrSharp.sharp`, `KerrPole.bound`, `sharp_constants` | Closed-domain equality case, strict interior bound including zero spin and individual optimality of $3/2$, $3/8$ and $17/4$ |
| `KerrPole.pole` | At every admissible fixed nonzero spin the temperature has one maximum and the heat capacity has a simple pole with negative residue |
| `KerrSensitivity.alternative`, `ordered`, `opposite`, `alternative_bound` | Derivative at fixed $K$, strict ordering off the axis, opposite signs at an exact point and the same strengthened inequality |

The dilaton calculation takes the horizon data from Eqs. (33)–(35) and a
differentiable path with $q(\mu)(\mu+q(\mu))$ locally constant. For Kerr,
the physical inputs are the metric coefficients, the area law, the local
Hawking temperature prescription and $J=ma/\Xi^2$. The proof uses a positive
root of $\Delta$ with $\Delta'>0$, $g>0$ and the variables $u=g^2S/\pi$,
$q=(2g^2J)^2$. It does not establish the field equations or global causal
structure. The alternative calculation assumes a differentiable path holding
$K=J/\Xi^2$ fixed. The full pole curves, maximum separation and triple-horizon
limits use the companion note and exact algebra below.

[Anninos and Anous, Section 3 and Appendix A](https://arxiv.org/pdf/1002.1717#page=10)
already gave the phase diagram and fixed-$J$ formula. The static refinement
is proposed in [Lu, Lü and Yang, Eq. (1.7)](https://arxiv.org/pdf/2610.35264v1#page=4).
The replay certifies the mathematical statements. Priority and independent
assessment of the physical interpretation require separate evidence.

## What follows from the published formulas

Both independent source checks found that the manuscript covers the requested
domains. These checks concern the transcribed claims. The status of the
stronger estimates is a separate question.

**Kerr.** The [novelty review](../../../problems/kerr-de-sitter-entropy-specific-heat-y4/workers/recheck.json)
classified the original Appendix C sign as an elementary consequence of
[Lu and Lü, Eqs. (43)–(46) and (58)–(59)](https://arxiv.org/pdf/2507.17812v1#page=12).
In the draft's notation $B = F(z,h)/(2\sqrt{2(1+zh)}(1+z)^{3/2})$, with
$0\le z\le 1$ and $0<h\le 1/3$. Direct subtraction gives

$$F(z,0)-F(z,h)=h[3+(23-9h)z+(13-6h)z^2+(1-h)z^3]>0.$$

The denominator is at least its flat value. Set $t=\sqrt{(1+z)/2}$.
The flat gap is $8t^3-F(z,0)=4(1-t)(3t^3+t^2+t+1)\ge0$.
Thus $B<1$, even at the zero-temperature edge for $h>0$. For the cold extremal branch,
[Mariani and Toldo, Eqs. (2.19), (3.6)–(3.7)](https://arxiv.org/pdf/2505.02674#page=13)
give $U=M_{\rm gap}/2$. In the present normalization this implies
$B=(1-6h-3h^2)/[(1+h)\sqrt{1+3h}]=1-17u/4+O(u^2)$ with $u=2h/(1+3h)$.
The global inequality with both optimal corrections is the strongest
candidate for a new result. Priority remains open.

**Dilaton.** The [novelty review](../../../problems/emd-black-hole-entropy-bound-z3/workers/recheck.json)
found no earlier explicit analytic solution but left priority uncertain.
The ledger retains `UNVERIFIED`. Neither original claim passed the novelty gate,
so the three subsequent paper reviews and formal ledger promotion did not run.

Write $p=N/4$, $d=1-p$, $v=q/(\mu+q)$ and
$L=1+(1-2p)v>0$. Concavity gives $\tau=(1-v)^p\le 1-pv$. Thus

$$L(1-B-3\tau/2)=L-(1+dv)\tau\ge L-(1+dv)(1-pv)=pdv^2.$$

The draft's quadratic estimate improves this last expression to
$pdv^2(3+dv)/2$, with the optimal leading term at $v=0$.
[verify.py](verify.py) checks both short comparisons by exact algebra.

## Review the draft and the proposed ledger targets

From the checkout root, run an offline preflight with the pinned Lean environment and Python virtual environment installed.

```sh
.venv/bin/python -m examples.algebra.entropy.run
```

The preflight runs the exact SymPy checks, compiles the paper and checks that both proposed statements elaborate in Lean. It spends no model tokens. Add `--live` to authorize the full run with a ChatGPT-authenticated Codex CLI. Add `--claim kerr` or `--claim emd` to select one claim.

Token ceilings are optional. For example, add `--daily-budget 600000 --budget 300000` to limit the UTC day across the checkout and each claim separately. Saved limits and usage persist. Use `--no-budget` to ignore saved ceilings for one run. A call can exceed an estimate or limit.

Each claim gets the same draft and its own original ledger statement. The runner requests the standard five paper checks. Only a fully verified paper can proceed to the separate Lean target review. The reviewer must approve the exact target fingerprint before Mitty freezes it and attempts a kernel-checked proof. The targets cover the original Appendix B and C inequalities and the stated endpoint zeros. The stronger estimates and thermodynamic interpretation remain outside these Lean targets.

The live run writes the normal Mitty ledger, budget and research records. Inspect `problems/<slug>/workers/` for the paper and reviews and `problems/<slug>/lean/workers/` for the target and formalization evidence. A stalled attempt can leave a verified paper without a Lean proof. Check `.venv/bin/mitty cost` before retrying. The same command reuses compatible reviews and skips completed claims. A `KNOWN_RESULT` remains available for offline replay. The live runner preserves that decision, continues with the other claim and returns 2 if either claim did not reach formal ledger status. Reconcile any differing local manuscript before rerunning.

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
