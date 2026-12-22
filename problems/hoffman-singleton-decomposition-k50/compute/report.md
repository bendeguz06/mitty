# Six edge-disjoint Hoffman-Singleton graphs in K_50: independent rediscovery, 2026-12-22

**Not new.** Six copies were public on 2026-12-08: github.com/omar7550/math-open-problems, folder hoffman-singleton-packings-k50, which credits earlier unpublished work of M. Mačaj. We found that repository only after our own packings; its code was not used. The question of seven copies stays open.

- Method: all copies share an automorphism t of order 7 (seven 7-cycles, one fixed point), so pairs fall in 175 orbits and each copy uses 25. A second symmetry s: (i,a) -> (pi(i), u a) with pi a 6-cycle permutes the six copies. `z7.cpp` searches every base copy for each u.
- Result: 1008 base copies for u=1, 504 for u=2, 504 for u=4, none for u=3,5,6 (s of image-length 6, s^6=1).
- `packing6_u{1,2,4}.json` hold one explicit packing each. `verify_packing.py` (separate code, networkx) confirms six disjoint copies, 1050 of 1225 edges, and rejects a corrupted file.
- The leftover 7-regular graph is never a Hoffman-Singleton graph here (it always has triangles).
- `anneal.cpp`, `orbit.cpp`, `shared.cpp`: annealing without symmetry, with copies permuted, with a shared automorphism. Best overlap for 7 copies permuted by an order-7 symmetry: 14, about 5 short runs. No conclusion.

Reproduce: `autos.py` prints one automorphism per cycle type; feed the order-7 line's permutation to `z7 6 U list.bin`, then `expand.py U list.bin out.json`, then `verify_packing.py out.json`.
