# Black hole formalizations

Each file combines the statements and proofs for one research note. To check a file with Mitty’s pinned Lean environment, run these commands from the repository root after setup.

```sh
cd mitty/environment
lake env lean ../../examples/physics/black-holes/MyersPerry.lean
```

| Result | Lean source |
| --- | --- |
| Single-spin Myers–Perry mass–volume counterexample | [MyersPerry.lean](MyersPerry.lean) |
| Kerr–Newman orbital period | [KerrNewmanOrbitalPeriod.lean](KerrNewmanOrbitalPeriod.lean) |
| Kerr–Newman Lyapunov–entropy bound | [KerrNewmanLyapunovEntropy.lean](KerrNewmanLyapunovEntropy.lean) |
| Kerr–Newman polar-view size inequalities | [KerrNewmanPolarView.lean](KerrNewmanPolarView.lean) |

The [dilaton and Kerr–de Sitter entropy bounds](../../algebra/entropy/) have a separate replay script.
