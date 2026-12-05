# Verification report: kamatchi-arumugam-distance-antimagic (computational claim)

Verifier: independent adversarial verifier (ORCHESTRATOR section 6), 2026-12-05.
Claim checked: the Kamatchi–Arumugam conjecture (KA 2013, Conj. 3.1: "G is distance antimagic iff N(u) != N(v) for all distinct u, v") holds for (i) every graph of order n <= 10, connected or not, and (ii) every tree of order n <= 26.
All code is my own and is in `verification_compute/`. I reused none of the pipeline's logic. The original `dal.c` was compiled only so I could regenerate its certificates and check them with my own checker.

## Statement fidelity: MATCHES (for the finite claim)
- **Definition.** I use a bijection f: V -> {1..n} and w(u) = sum of f(v) over v in N(u) (the open neighbourhood). The labelling is valid iff the w(u) are pairwise distinct. This matches the AimPL wording in statement.md and the KA original as quoted in lit_check.md.
- **Hypothesis.** "All vertices have distinct neighbourhoods" means distinct OPEN neighbourhoods. The necessity direction (twins force equal weights) is trivial. So "twin-free (open)" is exactly the conjecture's hypothesis. A brute-force check over every labelled graph with n <= 6 confirms both the definition and the hypothesis, with no nauty involved: a labelling exists iff the graph is twin-free, with 0 mismatches (`brute_labelled.py`).
- **Connectivity.** The KA wording is "a graph". The run covers disconnected graphs too, which is a superset, so this is fine. A single isolated vertex is allowed: its weight is 0, which is distinct from every other weight since labels are >= 1.
- **Trees.** The tree run is the special case of Conj. 3.1 restricted to trees. For n >= 2 it is also equivalent to KA Conj. 3.2 ("every support vertex has exactly one leaf").
- **Order 1–7.** The report says orders 1–7 were "not rerun". I reran them (below), so the claimed range n <= 10 is now covered computationally in full.

## Independent computations
1. **General graphs, n = 1..10 (geng, all graphs).** My own C labeller (`dav.c`) handles graph6 decoding, twin test, random search, local search and an exhaustive fallback.

   | n | graphs | twin-free | A000088 | A004110 |
   |---|---|---|---|---|
   | 1 | 1 | 1 | match | match |
   | 2 | 2 | 1 | match | match |
   | 3 | 4 | 2 | match | match |
   | 4 | 11 | 5 | match | match |
   | 5 | 34 | 16 | match | match |
   | 6 | 156 | 78 | match | match |
   | 7 | 1044 | 588 | match | match |
   | 8 | 12346 | 8047 | match | match |
   | 9 | 274668 | 205914 | match | match |
   | 10 | 12005168 | 10014882 | match | match |

   - The OEIS values come from the oeis.org JSON for A000088 and A004110.
   - Every twin-free graph got a labelling, with 0 failures. Random sampling alone succeeded every time (at most 300 tries).
   - All 214,652 of my certificates for n <= 9, plus a 500,741-line sample at n = 10, were re-checked by a third, pure-Python checker (`pycheck.py`): 0 bad.
2. **Exact counts.**
   - n = 8: my exhaustive counts agree with the pipeline's numpy counts on all 8047 twin-free graphs. The graphs with count > 0 are exactly the twin-free ones.
   - n = 10, all 382 "hard" graphs (`compute/hard`): my exhaustive 10! counts equal dal's counts for all 382 (min 98100, ICOedPKL?). Their 382 certificates also pass my checker.
3. **Pipeline certificates.** I regenerated n10 with the original dal (8 cores, 13 s); the .err stats were byte-identical to the committed ones. My checker then validated:
   - all 12,005,168 n10 lines: 1,990,286 T lines that really have twins, 10,014,882 valid certificates, 0 bad. All g6 strings are distinct.
   - all 274,668 n9 lines: 0 bad.
4. **Trees, n = 1..26.**
   - **Generation.** gentreeg was built from `tools/nauty2_8_9/gentreeg.c` into the scratchpad. I decoded sparse6 myself.
   - **Per-tree checks.** For every tree, `dav` asserts tree-ness. It also checks that twin-freeness equals the leaf criterion, and finds a labelling with random search and then local search.
   - **Independent re-check.** Every certificate was re-checked by `pycheck.py`, which has its own sparse6 decoder.
   - **Totals.**
     - All trees: 1, 1, 1, 2, ..., 279,793,450. These equal A000055 for ALL n <= 26. The pipeline compared against A000055 only up to n = 22.
     - Twin-free trees: equal A002988 for n = 1..26 (6,798,293 at n = 26).
     - 0 FAIL, 0 bad, 0 leaf-criterion mismatches.
   - **Note.** gentreeg res/mod emits P3 8 times at n = 3. This is harmless (P3 has twins).
   - See `verification_compute/trees_summary.txt`.
5. **Leaf lemma (re-proved).** In a tree with N(u) = N(v) and u != v:
   - u and v are non-adjacent, since u is in N(v) but u is not in N(u).
   - If both have degree >= 2, two common neighbours x != y give a 4-cycle u-x-v-y, which is impossible in a tree. So deg u = deg v <= 1.
   - Degree 0 occurs only for n = 1.
   - So the twins are two leaves on a common support vertex. The converse is immediate.

## Issues found
1. Report, "orders 1-7 follow from literature, not rerun". This is a minor provenance gap, closed by this verification (MINOR).
2. Pipeline trees n = 23..26: twin lines were not stored, so the tree total was not checked against A000055, and the twin-free count was cross-checked only against A002988, whose name ("trimmed trees") is not literally "twin-free". This was a GAP in the original evidence. It is closed here: every tree was enumerated and classified directly, and the totals match A000055 (MINOR now).
3. Trust in nauty (geng/gentreeg) for isomorph-complete generation remains. It is mitigated by exact totals against A000088/A000055 and by the brute-force labelled check for n <= 6 (MINOR).

## Verdict: CORRECT
Verified ranges:
- every graph (connected or not) of order 1..10;
- every tree of order 1..26.

In both, each twin-free member has a distance antimagic labelling.

The claim is finite and computational only. It says nothing about the general conjecture.

## Confidence: 98%
Three independent implementations agree: my C, my Python, and the pipeline's dal/networkx. Exact counts agree, and every population total matches OEIS. The residual risk is a shared assumption about nauty completeness, which the OEIS totals mitigate.
