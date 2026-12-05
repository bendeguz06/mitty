# Verification report: horak-rosa-extended-petersen-class-1 (independent verifier, 2026-12-05)

Claim checked: for every k in {2,...,9} and every k-subset S of {1..2k}, XP(2n,S) with n=4k+1 is Class 1. Evidence: certificates in compute/run2/certs/k2..k9.txt plus the units/complement symmetry reduction. The partial k=10 file is also checked.

All code is my own, written from the source definition, standard library only: `verification_compute/vcheck.py`, `burnside.py`, `k10_remaining.py`. The outputs are in `verification_compute/out_k*.txt`, `orbit_counts_own.txt` and `k10_remaining_orbit_reps.txt`.

## Statement fidelity: MATCHES (for the claimed range k=2..9)
- I re-downloaded the arXiv:2411.10046 e-print myself. The definition in problems24/hahn1.tex matches statement.md verbatim: n=4k+1 with k>=1, S a subset of {1..2k} with |S|=k, vertices Z_n x {1,2}, layer 1 joined at distances in S, layer 2 at distances in S̄={1..2k}\S, plus the spokes x1x2, with d(x,y)=min(|x-y|, n-|x-y|). The conjecture reads: "Every extended Petersen graph, except Petersen graph itself, is of Class 1."
- Since n is odd, every distance lies in {1..2k}. Each layer is 2k-regular (2 neighbours per distance), so XP is (2k+1)-regular on 8k+2 vertices and Delta = 2k+1. My checker confirms the regularity on every built graph. Class 1 means chi' = Delta = 2k+1. That is the right notion.
- For k>=2 the graph has 8k+2 > 10 vertices, so the Petersen exception only concerns k=1, where both S give the Petersen graph.
- "Every extended Petersen graph" ranges over all k>=1 and all k-subsets S. The claim covers ALL S for each k in 2..9, which matches the source's quantifiers for those k. It does not prove the conjecture, which concerns all k.
- Caveat (not checkable here): the original Horák-Rosa (2005) paper is still unread (paywalled). If its definition of "extended Petersen graph" is broader than the 2024 restatement, the claim covers only the restated family.

## Certificate check (b)
vcheck.py builds E from all vertex pairs using the literal d(x,y). It decodes each line along the documented edge order and requires all of the following:
- the decoded edges are exactly E, with no duplicates and none missing;
- the colours lie in 0..2k;
- every vertex sees 2k+1 distinct colours.

| k | lines | all proper (2k+1)-edge-colourings of the literal XP | max colour used |
|---|---|---|---|
| 2 | 1 | yes | 4 |
| 3 | 3 | yes | 6 |
| 4 | 7 | yes | 8 |
| 5 | 23 | yes | 10 |
| 6 | 52 | yes | 12 |
| 7 | 128 | yes | 14 |
| 8 | 659 | yes | 16 |
| 9 | 1367 | yes | 18 |
| 10 (partial) | 793 | yes | 20 |

Mutation tests: one changed colour is caught as a clash. A dropped line is caught as an uncovered subset. A colouring attached to the wrong S is caught as a clash.

## Symmetry reduction and coverage (c)
- Proof: let a be a unit mod n. The map (x,l) -> (ax,l) is a bijection. It sends distance d to red(ad), and red(a·) permutes {1..2k}, because red(ad)=red(ad') implies ad = ±ad', hence d = ±d', hence d = d'. So the layer-1 edges at distance in S map onto the layer-1 edges at distance in red(aS), and the layer-2 edges at distance in S̄ map onto those at distance in the complement of red(aS). Spokes go to spokes. The layer swap (x,l) -> (x,3-l) maps XP(S) onto XP(S̄). Both maps are isomorphisms.
- I did not rely on this lemma. For EVERY k-subset T (all C(2k,k) of them, for each k=2..9), vcheck.py finds an explicit (a, swap) that sends T to a certified U. It pulls U's colouring back along the vertex map and checks from scratch that the result is a proper (2k+1)-edge-colouring of XP(T). This passed for all 6, 20, 70, 252, 924, 3432, 12870 and 48620 subsets. The pipeline's own verifier checked the isomorphism only on 300 random subsets for k=8,9. My check is exhaustive.
- Orbit counts: I computed them with Burnside over Z_n^* x Z_2 (fixed sets by cycle-type DP; for the complement-twisted elements, 2^{#cycles} if all cycles are even and 0 otherwise) and with a direct orbit enumeration. Both give 1, 1, 3, 7, 23, 52, 128, 659, 1367, 4654, 29520 for k=1..11 (enumeration up to k=10). This agrees exactly with compute/run2/orbit_counts.txt. Each certificate file for k<=9 has exactly one line per orbit.

## Issues found
1. MINOR. compute/report.md says the k=8,9 isomorphism checks used 300 random subsets only. This is now superseded by my exhaustive transported-colouring check.
2. MINOR / scope. The original 2005 paper is unread, so prior small-k verification and any broader original definition are unknown. This affects novelty, not correctness.
3. Scope. The result is a finite verification for k=2..9, not a proof of the conjecture.

## Remaining (d)
- k=10: all 793 partial certificates are valid, and they hit 793 distinct orbits (no orbit twice). 3861 of the 4654 orbits remain uncertified. Their minimal representatives are in verification_compute/k10_remaining_orbit_reps.txt.
- k=11: all 29520 orbits remain (|G_eff|=24, 705432 subsets).
- k>=12: untouched, and the general conjecture is open.

## Verdict: CORRECT (for k = 2..9 exactly; k=10 partial at 793/4654 orbits; k>=11 not done)
## Confidence: 99%
The colourings are explicit, and two independently written pieces of code agree on them. The coverage check transports the colourings and so does not depend on an isomorphism lemma. The orbit counts were re-derived two ways. The only residual uncertainty is the definition in the unread original paper.

## k=10, 11 extension

This was an independent re-check, done 2026-12-05. It covers the k=10 certificates (`compute/run2/certs/k10.txt`, 793 lines, plus `compute/run3/certs_k10_rest.txt`, 3861 lines) and the k=11 certificates (`compute/run3/certs_k11.txt`, 29520 lines, gitignored; it is byte-identical to the decompressed `.gz`). To regenerate it, follow `compute/run3/report.md`.

### (1) Audit of `compute/run3/vcheck_stream.py`
- It `exec`s the verbatim source of `verification_compute/vcheck.py` with only the trailing `main()` removed, and it asserts that the source ends in `main()`. So `build`, `decode` and `proper` are the unmodified functions.
- `main()`'s loops are re-implemented in the wrapper, but they are logically identical to the original:
  - every non-blank line is parsed;
  - a malformed line raises an exception. It is not skipped.
  - S is asserted to be a valid k-subset with no duplicates;
  - every line is decoded and checked with `proper`, which checks edge-set equality, the colour range 0..2k and 2k+1 distinct colours per vertex;
  - all C(2k,k) subsets are iterated, and for each one a covering (a, swap) is found and the colouring transported along an explicit vertex map. The result is re-checked with `proper` against `build(T)`.
- Vacuity tests:
  - an empty file prints "0 certificate lines", then fails with UNCOVERED;
  - a k=9 file run as k=10 fails the assertion;
  - one changed colour fails as a clash;
  - a dropped line fails as UNCOVERED.
- Minor issues:
  - the "all proper" message prints even when there are 0 lines, although the run still fails afterwards;
  - the k=10 run used a merged `/tmp` file that was not kept, so I re-checked from the actual files.
- I found no defect.

### (2) Own checker: `verification_compute/ext_check.py`
I wrote this fresh, standard library only, and it imports nothing from vcheck or the pipeline.
- It builds E from all vertex pairs using d(x,y) = min(|x-y|, n-|x-y|), with integer-encoded vertices.
- For each line, it decodes the colour string by index arithmetic and requires all of the following:
  - every decoded edge lies in E and none appears twice;
  - |col| = |E| = n(2k+1);
  - the colours lie in 0..2k;
  - every vertex's colour bitmask is full.
- Coverage: the union of {red(aS), complement} over units a and certified S must equal all k-subsets, with the total counted independently.
- Full transport: for every T, it pulls a certified colouring back along x -> ax (with the layer swap where needed) and re-checks it from scratch against XP(T).

The outputs are in `verification_compute/ext_out_k10.txt` and `ext_out_k11.txt`:

| k | lines | all proper (2k+1)-colourings | orbit-union coverage | transport |
|---|---|---|---|---|
| 10 | 4654 (793+3861, no duplicate S) | yes | 184756 / 184756 | all 184756 OK |
| 11 | 29520 | yes | 705432 / 705432 | all 705432 OK |

The same checker also passes on k=2, 5 and 9 from run2.

### (3) Mutation tests: `verification_compute/ext_mutate.sh`, output in `ext_mutate_out.txt`
All 12 mutants were killed:
- one colour changed (k=9 and k=11);
- a line deleted (k=9 and k=10);
- two S labels swapped;
- an empty file;
- a truncated string;
- a k mismatch;
- a colour out of range;
- a duplicated line;
- a garbage line;
- a code mutant that transports without the layer swap.

### Verdict: CORRECT for k = 10 and k = 11 (in addition to k = 2..9). Confidence 99%.
Two independently written checkers agree. Each certificate is an explicit, self-validating colouring, and coverage is verified by transport without relying on the isomorphism lemma. The residual caveats are unchanged from above: the 2005 paper is unread, and this is a finite verification, not a proof of the conjecture for all k.
