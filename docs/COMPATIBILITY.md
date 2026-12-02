# Lean compatibility

Mitty selects the compiler with elan for every proof. The repository's root `lean-toolchain` links to the pin in `mitty/environment`. Lake resolves the physics library and all of its dependencies in that directory. At the selected revision Physlib uses the Lean namespace `PhysLean`.

| Environment | Compiler | Libraries |
| --- | --- | --- |
| Mitty research | Lean 4.24.0 | PhysLean `564c8c52` and Mathlib `f897ebcf`, with identical Mathlib pins in both projects |
| Historical Kogaion proofs | Lean 4.37.0-rc1 | The independent Lake project in `lean/OpenProblems` |

To prepare the research environment from a checkout, run the following commands from the repository root.

```sh
elan toolchain install "$(cat lean-toolchain)"
(cd mitty/environment && lake exe cache get && lake build PhysLean.ClassicalMechanics.HarmonicOscillator.Basic)
python3 -m mitty research doctor
```

Build other modules with `lake build MODULE` in the same directory as needed. For an installed Python package, set `MITTY_PACKAGES` to the absolute path of the prepared checkout's `mitty/environment/.lake/packages` directory. The doctor checks the installed compiler, each dependency's Git revision and the toolchain and transitive pins required by the math and physics libraries. The physics integration test also exercises compiled modules, theorem search, verification and the axiom audit.

## Upgrading

1. Choose a physics revision and read its `lean-toolchain` and `lake-manifest.json`. Use its Lean release and resolved Mathlib revision together.
2. In a fresh checkout, edit `mitty/environment/lean-toolchain` and the physics revision in `mitty/environment/lakefile.toml`, then run `lake update` there. Review the resolved manifest. If upstream renamed modules or changed its API, update the imports, search adapter and example statements in the same change.
3. Build the example modules and run the doctor as above. Review fixture statements against their source before updating review fingerprints. Run `python3 -m pytest tests -q` with the prepared packages. CI repeats the build, doctor and tests.
4. Commit the toolchain, Lake configuration, manifest and any reviewed fixture changes together. Rebuild historical Kogaion proofs in their own Lake directory using that directory's pin.

A target fingerprint includes the Lean toolchain and dependency identity. A changed environment requires a new review and target revision before verification. Existing mathematical reviews keep their original identity while their original dependency closure matches. The physics profile fingerprints the full research lockfile. Keep old checkouts and their lockfiles to reproduce earlier proof evidence.
