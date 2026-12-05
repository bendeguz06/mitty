# run3: Class 1 colourings for remaining k=10 orbits, and k=11 (all orbits)

Result: heuristic found a proper (2k+1)-edge-colouring for EVERY orbit representative tried. Zero heuristic failures.
- k=10: 3861/3861 remaining orbit reps coloured (`certs_k10_rest.txt`). With run2's 793, all 4654 orbits are certified.
  Full vcheck.py on run2+run3 merged file: 4654 lines proper, and all C(20,10)=184756 subsets covered with transported
  colouring verified (`vcheck_k10_full.log`, 5 min). So XP(82,S) is Class 1 for every S, k=10.
- k=11 (n=45): 29520/29520 orbit reps coloured (`certs_k11.txt.gz`, 19 MB; uncompressed 31 MB). Validation: see end.
Class 1 colourings are self-validating; vcheck is the independent check.

## Method
`kempe.c`: randomised Kempe-chain edge colouring. Edges in the same canonical order as run2 (vcheck format). Stack of uncoloured
edges; for edge uv: colour with a random common free colour if one exists; otherwise try all (a free at u, b free at v) pairs,
flip the a/b alternating path from v if it does not end at u, then colour uv with a; if all fail, random kick (colour uv with
a free at u, uncolour the edge at v with that colour, push it). Per-attempt iteration cap, random restart on cap.
Output verified in-program (all vertices see all 2k+1 colours) and then by vcheck.py.

## Commands (from repo root, problem dir = problems/horak-rosa-extended-petersen-class-1)
    cd compute/run3 && gcc -O2 -o kempe kempe.c
    # k=10 (10 shards in parallel; 28 s wall, ~4 CPU-min)
    split -n l/10 -d ../../verification_compute/k10_remaining_orbit_reps.txt shard_
    for f in shard_*; do ./kempe 10 200000 < $f > out_$f & done; wait; cat out_shard_* > certs_k10_rest.txt
    # validation (merge with run2)
    cat ../run2/certs/k10.txt certs_k10_rest.txt > /tmp/k10_all.txt
    cd ../../verification_compute && ../../../.venv/bin/python vcheck.py 10 /tmp/k10_all.txt
    # k=11
    cd compute/run3 && ../../../../.venv/bin/python orbit_reps.py 11 > k11_reps.txt   # 29520 reps, 30 s
    split -n l/9 -d k11_reps.txt s11_; for f in s11_*; do ./kempe 11 400000 < $f > o_$f & done; wait
    cat o_s11_* > certs_k11.txt   # ~10 min wall on 9 cores
    cd ../../verification_compute && ../../../.venv/bin/python vcheck.py 11 ../compute/run3/certs_k11.txt
orbit_reps.py reproduces the same 3861+793 split's orbit set (k=10 count agrees with run2: 4654; k=11: 29520 as in Burnside).
certs_k11.txt(.gz) and the binary are in .gitignore; regenerate with the commands above (deterministic seeds per line).
Failures: `k10_failures.txt`, `k11_failures.txt` both empty. (A failure would not have been evidence of Class 2.)

## Limitations
Finite verification only (k=2..11), not a proof. Orbit reduction relies on the isomorphism maps, which vcheck re-verifies
by transporting colourings for all subsets (done for k=10 and, see below, k=11).

## k=11 validation (done)
The first attempt, plain vcheck.py 11, was killed at 10.8 GB RSS, so it produced no result. I re-checked with `vcheck_stream.py`. It
reuses vcheck.py's functions unmodified and keeps only the certificate strings in memory, so the total was about 0.5 GB with 8 workers.
Command: `.venv/bin/python -W ignore compute/run3/vcheck_stream.py 11 compute/run3/certs_k11.txt 8` (from the problem dir).
Result (`vcheck_k11_full.log`): 29520 lines are proper 23-edge-colourings of the literal XP(90,S), and all 705432 = C(22,11) subsets
are covered with the transported colouring verified. Sanity run on k=9 with the stream checker also passes.
