# Novelty check: horak-rosa-extended-petersen-class-1 (2026-12-05)

Result checked: for every k = 2..9 and every k-subset S of {1..2k}, XP(2n,S) with n = 4k+1 (the definition in arXiv:2411.10046, hahn1) is Class 1, i.e. has chromatic index 2k+1. This was verified independently from explicit certificates and an exhaustive isomorphism pull-back. k = 10 is partial: 793 of 4654 orbits done.

VERDICT: NEW (confidence med). It may be PARTIALLY KNOWN for the smallest k (k=2, possibly k=3) if the unread 2005 paper contains such checks. See the caveat.

## Main caveat: the original paper is still unread
- I could not access P. Horák and A. Rosa, "Extended Petersen graphs", Discrete Math. 299 (2005) 129-140, doi:10.1016/j.disc.2005.03.023 (PII S0012365X05002700). Attempts:
  - ScienceDirect article page via WebFetch: HTTP 403.
  - ScienceDirect PII page S0012365X05002815 (wrong PII, tried first): 403.
  - OpenAlex lists a "bronze OA" PDF at sciencedirect.com/.../S0012365X05002700/pdf. A curl attempt at that PDF and at the Elsevier text-mining API was blocked by this session's permission classifier, so it was not run.
  - The zbMATH review is withheld for licensing reasons. The MaRDI portal page has no abstract.
- What I could learn about the paper:
  - Abstract, first sentence (McMaster Experts page): "We discuss some properties of yet another class of graphs whose smallest member is the Petersen graph". The graphs arise from a construction of Steiner systems S(2,4,v) with maximal arcs, but are "interesting in their own right".
  - zbMATH keywords are 1-factors, orthogonal double covers, Steiner systems; MSC is 05C70.
  - The zbMATH reference list (21 items, metadata visible via the API) includes Holton-Sheehan "The Petersen Graph" (1993) and Chen-Quimpo (1981, Hamiltonian Cayley graphs / circulants). It also includes circulant-isomorphism and enumeration papers: Ádám-type work by Alspach-Parsons 1982, Muzychuk 1997, Klin-Muzychuk-Pöschel 2001, Pálfy 1987, Klin-Liskovets-Pöschel 1996. Further entries: Alspach-Morris-Vilfred 1999 (self-complementary circulants), Greig-Rosa 2003 (maximal arcs), Gronau-Mullin-Rosa 1997 (orthogonal double covers), Froncek-Rosa-Širáň 1996, Lindner-Rosa 1999, Alspach-Heinrich-Liu 1992 (orthogonal factorizations), Hanani 1975, Phelps 1987 x2, Bays 1931, Lambossy 1931, Sachs 1962.
  - This suggests the paper studies isomorphism and enumeration of XP graphs via circulant isomorphism, Hamiltonicity, and 1-factors. A 1-factor result plus some Class 1 families or small cases is plausible.
  - I cannot confirm whether the paper's definition is broader than the 2024 restatement, or which (k,S) it settled. Hahn's 2024 restatement gives no partial results and says only that Horák and Rosa "proposed the following conjecture". So the authors presumably had evidence for small n, most likely k=2 (18 vertices, 5-regular) and perhaps k=3. **Before any public claim, someone with library access must read pp. 129-140.**

## Forward citations (traced)
- OpenAlex filter cites:W1974807847 returns 1 citer: arXiv:2411.10046 (the C&C 2024 problem list).
- Semantic Scholar /citations returns 1 citer: arXiv:2411.10046.
- Crossref is-referenced-by-count = 0. zbMATH rf: query: no citing documents.
- MaRDI "cited in" lists Chartrand-Wilson 1985 and an untitled zbMATH entry. These are parsing artefacts, since a 1985 paper cannot cite a 2005 one. It also lists Gu-Sun "Extended Petersen networks" (Phys. Lett. A, 2009/2012), a different network-design object about Hamilton paths and diameter, with no edge colouring.
- Google Scholar "cited by": not accessible (redirect/captcha), so it was not checked.

## QUERIES RUN (all 2026-12-05)
1. WebSearch (standard): Horák Rosa "Extended Petersen graphs" Discrete Mathematics 2005
2. WebFetch: sciencedirect.com/science/article/pii/S0012365X05002815 returned 403
3. WebFetch: experts.mcmaster.ca/scholarly-works/255704 returned the abstract (partial)
4. Crossref API works/10.1016/j.disc.2005.03.023: no abstract, 0 citations, PII S0012365X05002700
5. OpenAlex works/doi: no abstract. cited_by_count = 1. bronze OA link exists.
6. curl ScienceDirect PDF / Elsevier TDM API: DENIED by the permission classifier, not run
7. WebFetch: sciencedirect.com/science/article/pii/S0012365X05002700 returned 403
8. WebSearch: "extended Petersen graph" chromatic index "Class 1" circulant 4k+1
9. WebSearch: Steiner systems S(2,4,v) maximal arcs Petersen graph Horák Rosa construction 1-factorization
10. WebFetch arXiv:2512.20878 (search hit): total colouring of C_n(1,3), irrelevant
11. WebFetch + pdftotext: Reid-Rosa, "Steiner systems S(2,4,v) - a survey", EJC DS18 (2010). grep for Petersen/Horák found nothing. The maximal-arc section cites Greig-Rosa 2003 and does not mention XP graphs.
12. OpenAlex cites:W1974807847; Semantic Scholar /citations; OpenAlex search "extended Petersen" from 2005
13. OpenAlex: Gu-Sun "Extended Petersen networks" metadata
14. zbMATH API document 2213200 (keywords, MSC, reference list)
15. arXiv API: all:"extended Petersen" OR abs:"Horak and Rosa" found nothing relevant
16. WebSearch: "extended Petersen graphs" Horák Rosa pdf
17. WebSearch: "extended Petersen graphs" 1-factorization OR "Class 1" OR "chromatic index" OR "edge-colouring" Rosa
18. WebFetch: MaRDI Publication:2568480 and Publication:665322
19. WebSearch: Greig Rosa "Maximal arcs in Steiner systems S(2,4,v)" Discrete Mathematics 267 2003 abstract
20. zbMATH API documents 3882487 and 3900813 (MaRDI "cited in" entries): the first is Chartrand-Wilson 1985, an artefact; the second gave no JSON
21. WebSearch: Horák Rosa conjecture extended Petersen graphs Class 1 proof OR counterexample OR computer 2025
22. WebSearch: Hahn "chromatic index of extended Petersen graphs" Cycles and Colourings
23. WebSearch: AI solves "extended Petersen" conjecture edge coloring Class 1 SAT verification circulant layers
24. arXiv API: abs:Petersen AND abs:"class 1" (sorted by date); abs:circulant AND abs:"chromatic index"
These add to the 2026-11-27 lit_check.md queries: arXiv e-prints of 2411.10046 and 2511.02892, OpenAlex/S2/Crossref/zbMATH traces, and the zbMATH ti:"extended Petersen" search.

## SOURCES CHECKED
- arXiv:2411.10046 (C&C 2024, hahn1): the conjecture is restated with no partial results. It is the only forward citation.
- arXiv:2511.02892 (C&C 2025; per lit_check.md): no update.
- doi:10.1016/j.disc.2005.03.023: original paper, NOT ACCESSIBLE. Abstract fragment, keywords and reference list only.
- experts.mcmaster.ca/scholarly-works/255704: abstract (Steiner S(2,4,v) maximal-arc motivation).
- experts.mcmaster.ca/scholarly-works/256962 and the Bohrium page: Greig-Rosa 2003 abstract (maximal arcs and an "application to the motivating colouring problem"). Nothing on XP Class 1.
- EJC DS18 survey (Reid-Rosa 2010): no mention of extended Petersen graphs.
- portal.mardi4nfdi.de Publication:2568480 and 665322: metadata only. Gu-Sun is a different object.
- Chinese "extended Petersen graph G(n,k)/P(n,k)" papers (2005-2011, adjacent-strong/total colourings): a different object (cubic generalized-Petersen variant).
- arXiv:2512.20878, 2608.10028, 2608.10012, 2611.13394 (search hits): unrelated (total colouring of C_n(1,3); the Petersen colouring conjecture).
- Generalized Petersen graphs GP(n,k): Class 1 except the Petersen graph (Castagna-Prins 1972). This is a different family that overlaps XP only at k=1.
- AI-assisted claims: none found about this conjecture.

## Prior results to credit
- Horák-Rosa 2005: the definition, the conjecture, and k=1 (the Petersen graph is the exception). Any small-k checks they made are unknown, as the paper is unread.
- Hahn 2024 (arXiv:2411.10046): the restatement used here, including our exact definition.
- Standard facts: circulant isomorphism under multipliers (Ádám-type maps) and the layer swap S <-> S̄, used for the orbit reduction (cf. the circulant-isomorphism literature cited by H-R). Castagna-Prins for the GP(n,k) analogue.

## NOTES
- Nothing found in 21 years reports Class 1 for any family or any k >= 2. With only one forward citation, a systematic computer check for k = 2..9 would be new unless it is in the 2005 paper itself, and a 2005 paper probably did not cover k >= 4 (34+ vertex, 9+-regular graphs, 7+ orbits).
- Recommended wording: "verified for k = 2..9 (all S); we could not consult whether Horák-Rosa 2005 already checked the smallest cases." Upgrade the verdict to NEW (high) only after reading the original.
