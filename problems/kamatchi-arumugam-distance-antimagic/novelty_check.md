# Novelty check (ORCHESTRATOR 6.2): Kamatchi–Arumugam distance antimagic conjecture (date 2026-12-05)

Result under test: KA Conjecture 3.1 holds for every graph of order <= 10 (10,014,882 twin-free graphs at n = 10).
Also, KA Conjecture 3.2 (the tree form) holds for every twin-free tree of order <= 26.

VERDICT: NEW (confidence med-high) as a finite frontier extension. Its prior art is PARTIALLY KNOWN, as follows:
- Order <= 8 is refereed: Simanjuntak et al., Symmetry 13 (2021) 2071, Theorem 1 / Table 1.
- Order 9 is unrefereed and public: github.com/zach7036/distance-antimagic-order9, Aug 2026, AI-assisted. It ships certificates and gives 205,914 twin-free graphs, matching OEIS A004110.
- So our order-9 run reproduces known work. The new parts are order 10 and the exhaustive tree census to n = 26.
- I found no prior claim, refereed or not, that covers order 10 or any exhaustive tree census of distance antimagic labelings.
- No counterexample claim exists anywhere I looked.
- The general conjecture and the tree conjecture are both still open. Gallian DS6, 29th edition (Nov 6, 2026), reports no resolution.

## Strongest prior results to credit
- Kamatchi–Arumugam, JCMCC 84 (2013) 61–67. They proved paths, cycles (n != 4), wheels (n != 4), rK2+K1, and coronas G⊙K1, and they stated Conjectures 3.1 and 3.2.
- Simanjuntak–Wijaya, arXiv:1312.7405. D-distance generalisation.
- Simanjuntak, Nadeak, Yasin, Wijaya, Hinding, Sugeng, Symmetry 2021. Exhaustive computation to order 8, plus unions.
- zach7036 order-9 repository (2026). Unrefereed, but it must be credited as the prior order-9 frontier.
- Lladó–Miller, Period. Math. Hungar. 74 (2017). Trees with l leaves and 2l vertices, via the Combinatorial Nullstellensatz. This is the strongest general tree result.
- Kamatchi et al., LNCS 10398 (2017): hypercubes. Kamatchi–Ramalakshmi–Nilavarasi: P_n^2 and related graphs.
- Circulants: Sy et al., AIMS Math 9 (2024). Products: Handa et al., AKCE 2017; Cutinho–Sudha–Arumugam, AKCE 2020; Simanjuntak–Tritama, Symmetry 2022; Wulandari–Simanjuntak, EJGTA 2023.
- Separating-system constructions: Wulandari–Simanjuntak–Saputro, EJGTA 2025. Copies of regular graphs: John–Lubis–Sugeng, 2026.

## QUERIES RUN (all 2026-12-05)
- WebSearch: "distance antimagic" conjecture verified graphs order 10. Best hit is order 8 (Symmetry 2021).
- WebSearch: "distance antimagic" trees conjecture "support vertex" leaf computational. Found Lladó–Miller, Divya–Yamini restatement, arXiv 2501.05035. No computational tree result.
- WebSearch: "distance antimagic" 2026 arXiv. No 2026 arXiv paper.
- WebSearch: Gallian "dynamic survey of graph labeling" 2025 "distance antimagic".
- WebSearch: "distance antimagic" caterpillar OR spider OR lobster trees labeling. Only edge-antimagic hits; irrelevant.
- WebSearch: "distance antimagic" "order 9" OR "order up to 9" OR "order at most 10" graphs exhaustive. Nothing beyond order 8; the order-10 hits are about distance MAGIC.
- WebSearch: "distance antimagic" counterexample Kamatchi Arumugam conjecture disproved OR proved. None. arXiv 2401.00807 refutes a distance MAGIC conjecture, which is a different problem.
- WebSearch: "Graceful antimagic injection" Combinatorial Nullstellensatz Wulandari Simanjuntak. No abstract surfaced.
- WebSearch: "distance antimagic" trees Lladó Miller "2l vertices" OR "no two leaves" new result. Nothing newer.
- WebSearch: "1-vertex antimagic" OR "sigma antimagic" OR "Σ-antimagic" ... open neighborhood sums. Looked for alternate terminology; nothing relevant.
- WebSearch: mathoverflow distance antimagic labeling open neighborhood sums distinct twin-free graph. No MathOverflow thread.
- WebSearch: "distance antimagic" tree "exactly one leaf" OR "at most one leaf" proof 2025 OR 2026. No proof found.
- arXiv API: all:"distance antimagic", sorted by submission date. Newest is 2505.08134 (May 2025); nothing new.
- GitHub API: repositories "distance antimagic" and "antimagic conjecture", sorted by update. Only the zach7036 repos (order <= 9, last push 2026-08-13) and a graceful-variant dataset.
- Semantic Scholar API: citations of DOI 10.3390/sym13112071.
- OpenAlex: cites:W3210154186, plus a search for the 2026 trees/4-cycles paper.
- WebFetch: arxiv.org/abs/2501.05035 and its full PDF (grepped); arxiv.org/abs/2607.20724; msp.org/involve/2025/18-5/p06; combinatorics.org DS6 landing page. I downloaded the DS6 PDF (29th ed.) and grepped it.

## SOURCES CHECKED
- arXiv 2501.05035 (Abrar–Simanjuntak). Its "distance antimagic trees" characterisation is for ORIENTED trees: they are distance antimagic iff they are unidirectional paths. It does not bear on undirected KA 3.2. It restates "verified up to order 8".
- github zach7036/distance-antimagic-research and -order9 (READMEs). Order <= 9 exhaustive, unrefereed. They say any counterexample has order >= 10. No order-10 or tree claims.
- github ingridlnrsmgklt/graph-labeling-dataset. Graceful variant; not relevant.
- Gallian DS6, 29th edition (2026-11-06), pp. ~233–235 and the distance magic section. It lists class results (KA 2013, Cutinho et al., Handa et al., Symmetry 2021, John–Lubis–Sugeng, zero-divisor graphs, Kamatchi–Ramalakshmi–Nilavarasi). It does not mention the conjecture's status beyond the original, and gives no computational frontier or counterexample.
- S2 / OpenAlex forward citers of Symmetry 2021, from 2022 to 2026. These are product, circulant, union, copy, CSS, oriented and "trees and 4-cycles" papers. The last is EDGE antimagic, JIMS 2026, and irrelevant. No frontier extension or counterexample appears.
- arXiv 2607.20724. Z_k-magic/antimagic EDGE labelings via the Nullstellensatz; not relevant.
- Involve 18(5) 2025 p06. Edge-antimagic trees; not relevant.
- Aequationes 2026, "Graceful Antimagic Injection via Combinatorial Nullstellensatz", doi 10.1007/s00010-026-01267-9. STILL INACCESSIBLE (Springer auth redirect). Its title suggests an injective relaxation, not the bijective conjecture or a computation, but this is unverified.
- Not accessed: Google Scholar (no direct engine), zbMATH Open (not queried this round), AimPL page (TLS issue noted in lit_check.md), LNCS 10398 full text.

## NOTES
- Credit order 9 to the zach7036 repo. Do not claim "first verification at order 9".
- The tree claim needs care. KA Conjecture 3.2 is literally phrased as "every support vertex has exactly one leaf". For n >= 3 that is the same as twin-free, which is the form we tested. The Lladó–Miller phrasing is "at most one leaf", the same condition.
- Order 10 is a modest computational extension, given that random labelings succeed at >= 2.7%. It is "new" only in the finite-frontier sense.
