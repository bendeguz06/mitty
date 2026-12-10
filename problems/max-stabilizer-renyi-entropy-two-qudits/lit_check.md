# Literature check: max-stabilizer-renyi-entropy-two-qudits

Date of check: 2026-12-10 (lit-checker, standard-tier TRIAGE, ORCHESTRATOR s3/s7)

```
VERDICT: OPEN-CANDIDATE (needs heavy novelty pass). PARTIALLY SOLVED in the weak sense (rigorous non-tight bounds exist).
         Confidence: med. The conjecture (prime d>=3; in particular d=3, Pi_2 >= 17/81) is not settled
         in any source found as of 2026-12-10. A rigorous but non-tight bound was posted 2026-12-09.
```

## CITATIONS
- Source: Knipfer, Roman, Matcheva, Matchev, arXiv:2607.07197.
- Best rigorous partial result: "Zero-Float Exact Rational Bounds and a Universal Degree-8 Sum-of-Squares Barrier for Bipartite Qudit Stabilizer Renyi-2 Entropy", Zenodo 10.5281/zenodo.25008375 (2026-12-09), aiXiv:2612.03144, repo github.com/xccElephant/oqp-e28-two-qutrit-magic; accepted on open_quantum_problems E28 (github.com/jpbruneton/open_quantum_problems issue 110). The tracker states the bipartite conjectures "remain open", status "Improved".
- Two-qubit analogue: Liu-Low-Yin arXiv:2502.17550; Ye (Nov 2026, "Rigorous Resolution of the Two-Qubit Maximal Magic Conjecture", Palomar Registry; per MathWorld, exact SOS certificate verified in Lean) - qubit only, not accessed directly.
- Related: Erew-Goldstein arXiv:2512.19657 (Clifford-stabilizer extremal states); arXiv:2603.09155 (non-local magic, different quantity).

## WHAT REMAINS OPEN
Everything tight: d=3 inequality Pi_2 >= 17/81 (gap from certified 0.203065 to 0.209877, k=7 SOS closes 31% of gap), d=5 Pi_2 >= 49/625, and general prime d.

## BEST KNOWN BOUNDS
d=3: 0.203065 <= min Pi_2 <= 17/81 (upper bound by exact fiducial in Q(zeta_9)); M_2 < 1.59423 vs ln 5 = 1.6094 vs conjectured 1.5606.
Degree-8 SOS barrier 2/(p^2+1) = 1/5 for p=3 proves a plain degree-8 SOS is insufficient; need degree >=12 with symmetry reduction, and the certificate must be tight at many equality points.

## QUERIES RUN (all 2026-12-10)
1. WebSearch: "Analytical Landscape of Maximal Magic for Two-Qutrit States and Beyond"
2. WebSearch: maximal stabilizer Renyi entropy two qutrits proof ln(81/17) conjecture d^4/(2d^2-1)
3. WebSearch: Palomar Registry "maximal magic" qutrit OR "prime dimension" sum-of-squares Lean Ye
4. WebSearch: "Knipfer" "Matchev" two-qutrit magic conjecture proof stabilizer purity 17/9
5. WebSearch: github maximal magic two qutrits stabilizer Renyi entropy ln(81/17) Lean sum of squares
6. WebSearch: Zenodo maximal stabilizer Renyi entropy two qudits prime dimension d^4/(2d^2-1) proof
7. INSPIRE API arxiv:2607.07197 -> citation_count 2 (titles not retrieved).
8. GitHub issue-search API: "2607.07197", "maximal magic qutrit", "stabilizer Renyi entropy two qutrits" -> hits listed below.
9. Zenodo API: "stabilizer" "qutrit" magic; "two qutrits" "stabilizer Renyi" (sorted newest).
10. arXiv API id_list 2607.07197 (only v1 dated 2026-07-08; abstract unchanged).
11. WebFetch arxiv.org/abs/2512.19657, mathworld StabilizerRenyiEntropy.
Not done: Semantic Scholar/Google Scholar forward citations (web search only; INSPIRE count 2 not inspected), GitHub code search (needs auth).

## SOURCES CHECKED
- arxiv.org/abs/2607.07197: statement; only v1, no later version.
- github.com/jpbruneton/open_quantum_problems/issues/110 (E28): rigorous partial bound only, conjecture "remain open", maintainers re-checked certificates 2026-12-09.
- zenodo.org/records/25008375 (via issue): partial result and SOS barrier.
- github.com/lefttosolve2/open-math-agents PR 229221 (2026-12-08, open, statement stage with sorry for d=5): confirms open as of 2026-12-08; an AI-agent group is working on the ququint version.
- mathworld StabilizerRenyiEntropy: two-qubit solved (Ye, Lean SOS); no qutrit mention.
- arxiv 2512.19657, 2502.17550, 2603.09155: no qutrit maximum proof.
- the-omega-institute/trureturing: no issue on this conjecture found (searches for 2607.07197 returned only an unrelated Erew-Goldstein issue 14173). Searched issues only, not code.

## NOTES
- Competition risk: active AI-agent groups (xccElephant Zenodo; lefttosolve open-math-agents; trureturing, which already handles related qutrit problems) are close; a degree-12/14 SOS attempt came within 3% of tightness. A full proof for d=3 could appear any week.
- The qubit solution (Ye, SOS+Lean) shows the route works at d=2; d=3 needs symmetry-reduced higher-degree SOS.
- Source name "Kalra et al." in the tracker seems to be a mistake (authors are Knipfer et al.).
