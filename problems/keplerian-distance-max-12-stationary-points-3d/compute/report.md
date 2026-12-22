# Counterexample search, 2026-12-22

Question: do two confocal ellipses in R^3 (e1, e2 > 0) ever have more than 12 stationary points of d^2?

Result: **none found.** This is numerical evidence, not a proof.

- `search.cpp` solves dF/du = 0 for v and counts sign changes of dF/dv along the two branches. Build: `g++ -O3 -march=native -o search search.cpp`. Run: `./search SEED SECONDS`, seeds 1-4, 75 s each. Runs are time-limited, so sample totals vary by machine.
- About 10.7 million random pairs: half uniform-like (e = sqrt(U), a2/a1 within e^±1.5), half extreme (1-e down to 1e-4, a2/a1 within e^±3, near-coplanar, near-perpendicular, near-aligned).
- 12 points: about 0.005% of uniform and 0.16% of extreme samples.
- About 6.3 million hill-climbing steps from 12-point pairs, trying to create one more pair: none gained.
- Five raw counts of 14 were float64 artefacts. `exact_count.py` (80-digit resultant, degree 16) gives exactly 12 for each.

Validation: agrees with an independent grid-Newton count (Morse index sum 0 in every case) on 200/200 uniform pairs at grid 256, and on 200/200 extreme pairs at grid 20011. At grid 256 it undercounts 23/200 extreme pairs and at 1024 3/200, never overcounting there. The extreme run used grid 768, so a rare 14 could be missed. The exactly symmetric circle witness (e=0, I=pi/2) breaks the elimination (a vertical branch); slightly perturbed it gives 10, as published.
An earlier version of the counter lost points at branch ends; its output was discarded.

# Kill tests for the probe's directions, 2026-12-22

All floating-point or 50-digit numerics, not proofs. Scripts: `kill_tests.py SEARCH_BINARY SEED` (seeds 1-4), `quartet.py SEED` (seeds 1-4), `newton_count.py` (reference counter).

- **Direction 3 (#max <= 2, #min <= 4): false.** Of 122 pairs with 12 points, 112 had 3 minima and 3 maxima, 9 had (4,2), 1 had (2,4).
- **Direction 2 (trace form on a fixed small set): the sets tried fail.** At least 2 negative eigenvalues were needed on every sample. They were missing in 243/318 samples for {1, sin u, cos u, sin v, cos v}, 123/318 with the products added, 90/318 with 13 functions. Parameter-dependent test functions were not tried.
- **Direction 1 (follow the isotropic quartet): fails in the form proposed.** Starting near-coplanar, tilting, turning omega_1 once and tilting back: of 375 paths, 97 completed and 45 of those returned a different set of 4 (table below). So the quartet is not globally defined. It also becomes real on many paths.

| Outcome of a path | Paths |
|---|---|
| hits a double root shared with an outside solution, after becoming real | 182 |
| hits a double root shared with an outside solution, or unresolved | 96 |
| never real, same 4 return | 50 |
| never real, different 4 return | 29 |
| became real, different 4 return | 16 |
| became real, same 4 return | 2 |

Direction 4 (lemmas near degenerate faces) was not tested. It can give a partial result only.
