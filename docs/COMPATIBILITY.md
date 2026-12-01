# Lean environments

| Project | Revision inspected | Lean | Mathlib | Decision |
| --- | --- | --- | --- | --- |
| Mitty Analysis and MVP | `ebb561b` pilot manifest | 4.24.0 | `f897ebcf72cd16f89ab4577d0c826cd14afaafc7` | Use the existing pilot lockfile for compatible mathematical imports. |
| Kogaion OpenProblems | `1aef944feed4cf1f056a7b468548df8db5decaaf` | 4.37.0-rc1 | `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` | Retain separate Lake build for historical proofs. |
| Physlib | `be8a47ab47638078584ab48f876a1a9ed1ebeeb2` | 4.36.0 | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` | Separate build. |
| Tau Ceti | `f6a70c1b68fb4b512b07b51ae3725c4785d8a768` | 4.37.0-rc1 | `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` | Candidate for Kogaion's environment. Matching these two pins leaves integration untested. |

Physlib and Tau Ceti versions were read from their committed toolchain and Lake manifest files. Neither was built. Their compiled modules cannot be imported into the MVP's Lean version. Physics data and external search results stay outside the verified index until independently checked in a compatible environment.

[Physlib revision](https://github.com/leanprover-community/Physlib/tree/be8a47ab47638078584ab48f876a1a9ed1ebeeb2) · [Tau Ceti revision](https://github.com/TauCetiProject/TauCeti/tree/f6a70c1b68fb4b512b07b51ae3725c4785d8a768)

## Local build checks

Lean reported release 4.24.0 at compiler commit `797c613eb9b6d4ec95db23e3e00af9ac6657f24b`. The Analysis pilot's `EinsiedlerWieser/Quadratur.lean` elaborated with exit code 0 using the manifest-matched local packages. The integration test searched `Mathlib.Data.Nat.Basic`, retrieved `LT.lt.nat_succ_le` from `Mathlib.Data.Nat.Init`, used that returned name in a proof and checked its direct dependency. The demo also rebuilt both verified declarations with the standard library alone.

The inherited OpenProblems Lean build was not run. It requires the separate 4.37.0-rc1 toolchain. The Kogaion Python tests and ledger lint were run in the merged checkout.
