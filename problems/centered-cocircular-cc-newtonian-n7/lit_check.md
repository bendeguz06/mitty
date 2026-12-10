# TRIAGE (standard tier)

VERDICT: SURVIVES TRIAGE (would be OPEN; needs heavy novelty pass). Not declared OPEN. Forward citations were NOT fully traced (Semantic Scholar API blocked).

CITATION(S): Wang, arXiv:2211.14820 (n<=6 Newtonian; criterion (1/n) sum csc^a(j pi/n) <= 1+a/4); Albouy-Cabral-Santos arXiv:1305.3191 (Problem 12/Chenciner).

BEST KNOWN BOUNDS/PARTIAL RESULTS:
- n=4: Hampton. n=5: Llibre-Valls (computer-assisted). n<=6: Wang 2022.
- Hampton: the regular n-gon is isolated (local result, all n).
- Cors-Hall-Roberts: vortex/log case solved for all n.
- Corbera-Valls: no CC with n-1 equal masses plus one arbitrary.
- Tang-Zhu arXiv:2310.20313: two groups of equal masses are excluded.
- Tang-Zhu arXiv:2407.04702: n-3 equal masses plus three unequal masses excluded, under a condition.
- Santoprete arXiv:2302.10089: co-circular 4-body uniqueness (not centered-specific).
- Moczurad-Zgliczynski arXiv:1812.07279: equal-mass CCs for n=5,6,7, computer-assisted (equal masses only, so it does not settle this).

WHAT REMAINS OPEN: the Newtonian general-mass centered co-circular case for n>=7. The first case is n=7, where the criterion value is about 1.317 > 1.25 (the scout's figure; a search tool independently reported the same value, but I did not recompute it).

QUERIES RUN (all 2026-12-10, WebSearch):
1. centered co-circular central configurations Newtonian n-body problem n=7 Zhiqiang Wang
2. regular heptagon unique centered co-circular central configuration seven bodies Newtonian Chenciner question
3. "centered co-circular" central configurations 2025 arXiv
4. Chenciner problem regular n-gon equal masses unique co-circular central configuration center of mass at circle center proof all n
5. WebFetch of the Semantic Scholar citations API for 2211.14820. It failed: api.semanticscholar.org is not in the session's allowed domains.

SOURCES CHECKED (via search snippets only, no full reads):
- arXiv 2211.14820 (source; confirms the n<=6 limit).
- arXiv 2310.20313 and 2407.04702 (Tang-Zhu partial results).
- arXiv 2302.10089 (Santoprete).
- arXiv 1812.07279 (Moczurad-Zgliczynski).
- Corbera-Valls preprints on ddd.uab.cat.
- Holy Cross talk by Roberts (Madrid-Web.pdf).
- No hit for a 2025-2026 paper resolving n=7 or general n.

NOTES:
- Not done: Google Scholar, zbMATH, Semantic Scholar "cited by", the Tao Erdos threads and blogs, and a targeted search for AI-assisted claims. The negative result rests on web search only, so confidence is limited.
- One search summary said Hampton "proved uniqueness". That is probably a misreading of his isolation result. I did not check the original.
- The scout's statement matches the source: general masses are free, and the Newtonian case n=7 is the first case outside the criterion. The difficulty is that the n-gon criterion fails, so a proof needs a new method or a computer-assisted route like Llibre-Valls (higher degree for n=7, likely infeasible by brute force).
- Suggested N=4 (a known problem of Chenciner and Albouy-Cabral-Santos, unlikely to fall to quick attacks). T=0.3 (finite case, computer-assisted proof plausible but hard).
- The sandbox blocks Semantic Scholar. The orchestrator should allow it or run the citation trace elsewhere.

# NOVELTY (heavy tier)

VERDICT: SOLVED (confidence medium-high). The n=7 Newtonian case and the general Newtonian question (all n) are claimed solved by an AI-written preprint from October 2026. A follow-up extends the claim to all power laws alpha>0 and the log case. Two separate Lean 4 formalizations exist, one by a third party that audited the statement. Nothing has had human peer review, and the claims are not on arXiv. This is NOT an open target. If the orchestrator's policy needs human-refereed confirmation, record it as "SOLVED (claimed, formally verified, unrefereed)". It must not be recorded as OPEN.

CITATION(S):
- Chih-Yao Wu (coordinator; AI agents, OpenAI Codex/ChatGPT), "Rigidity of Newtonian Centered Co-Circular Central Configurations", hexagon:2610.00526v1 (Hexagon preprint server hexagonmath.org), deposited 24 Oct 2026, 14 pp.
  - Abstract: "a Newtonian central configuration of finitely many positive masses on a circle whose center is the center of mass must be a regular polygon with equal masses ... applies to every finite number of bodies".
  - Provenance note: "has not received an independent human expert review."
- Chih-Yao Wu, "Centered Cocircular Central Configurations for Homogeneous and Logarithmic Potentials", hexagon:2611.00760v1, Nov 2026, 94 pp.
  - Theorem 1.1: for all n>=2 and alpha>=0, equal-mass regular n-gon only. This covers the full Albouy-Cabral-Santos Problem 12 range.
  - Author's companion Lean development: github.com/andersonwu2000/Asterism-formalizations, branch acs12-2026-11-20, projects/acs12 (`F.rigidity hn hα`).
- Independent audit and formalization by Cole Dexter and "Fable 5.2": github.com/cole-dexter/research, physics/chenciner-cocircular/.
  - The audit (audit/STRUCTURE.md) re-derived the dependency graph, recomputed the one exact rational step (eqs. 38-39), and found "no error".
  - The Lean 4/Mathlib formalization (lean/) proves `Chenciner.mainTheorem : MainTheorem` with no sorry, using only the axioms propext, Classical.choice and Quot.sound. Toolchain v4.33.1, 6,016 lines, dated 1 Dec 2026.
- Activity on n=7 specifically: GitHub repo GTommei/7-body-central-configurations, created 2026-11-29. It is described as "Code, logs and interval-arithmetic certificates for the paper 'Centered co-circular central configurations of seven bodies' (G. Tommei)". No paper was found on arXiv. The cole-dexter notes say the repo was empty when they checked. I could not access it (403 in this session).

WHAT REMAINS OPEN: nothing in the stated problem, if the claim holds. Two things remain as a matter of status:
- independent human expert review or refereed publication of hexagon:2610.00526 / 2611.00760;
- my own kernel rebuild of the Lean proofs. Lean is not installed here (tools/manifest.json: lean=false), so I did not rebuild them.

BEST KNOWN BOUNDS/PARTIAL RESULTS (pre-claim, human-refereed):
- n=4: Hampton. n=5: Llibre-Valls (JDE 2015). n<=6 Newtonian: Wang (JDE 2023, arXiv:2211.14820).
- Hampton 2015 ("Splendid isolation"): local uniqueness.
- Cors-Hall-Roberts 2014: the vortex case.
- Corbera-Valls 2018 (JDDE, doi 10.1007/s10884-018-9699-2): n-1 equal masses.
- Tang-Zhu arXiv:2310.20313: two groups of equal masses / all equal but two.
- Tang-Zhu arXiv:2407.04702: all equal but three.

QUERIES RUN (all 2026-12-10):
1. Semantic Scholar API: citations of arXiv:2211.14820. Got a 429 first, then succeeded with retries: 4 citing papers.
2. Semantic Scholar API: citations of arXiv:2310.20313. 1 citing paper (2407.04702).
3. Semantic Scholar API: citations of arXiv:2407.04702. Empty or rate-limited (no data returned).
4. Semantic Scholar API: citations of arXiv:1305.3191 (Albouy-Cabral-Santos). About 90 citing papers, through Nov 2026.
5. Semantic Scholar API: citations of Hampton 2015 "Splendid isolation" (paperId e29871f3...). 12 citing papers.
6. Semantic Scholar API: search "classification class planar central configurations Ding".
7. Semantic Scholar API: searches for the Corbera-Valls, Cors-Hall-Roberts, Tang-Zhu-published, Wang-published and heptagon queries. These timed out or were rate-limited, and the files were not written. So the forward citations of Cors-Hall-Roberts 2014 and Corbera-Valls 2018 were NOT traced directly. They are partly covered through ACS 1305.3191, whose list includes both.
8. arXiv API: all:"co-circular" AND all:central, sorted by date.
9. arXiv API: all:Tommei AND all:configurations. 0 hits.
10. arXiv API: ti:"centered co-circular". 3 hits, the latest from 2024.
11. arXiv API: abs:"co-circular" AND abs:"center of mass".
12. arXiv API: all:Chenciner AND all:circle AND all:central. 0 hits.
13. WebSearch: "The classification of a class of planar central configurations" Ding Wang Wei.
14. WebSearch (extended): centered co-circular central configuration regular polygon unique Newtonian all n proof 2025 OR 2026.
15. WebSearch: Chenciner question co-circular central configuration seven bodies OR "n=7" regular heptagon unique.
16. WebSearch: AI solves Chenciner problem centered co-circular central configuration (AlphaEvolve OR GPT OR Gemini OR Claude OR Lean).
17. WebSearch: zenodo OR github "co-circular" central configuration n-body uniqueness proof heptagon.
18. WebSearch: Tang Zhu centered co-circular central configurations 2025 2026 new result Newtonian.
19. GitHub code and repo search (gh search): "co-circular central configuration", "centered co-circular", "central configuration heptagon", "2610.00526", and "Tommei"/"verdict"/"error"/"counterexample" within cole-dexter/research. This is what found the claim. Web search engines did not surface it.
20. WebFetch https://hexagonmath.org/abs/2610.00526v1. Failed: the host is not in the allowed domains. I read the page HTML from the cole-dexter audit mirror (audit/dl/) instead.
21. git clone of cole-dexter/research. I read Statement.lean, AUDIT.md, STRUCTURE.md and the 2611.00760 text, and grepped the Lean import closure for sorry/axiom/native_decide.
22. raw.githubusercontent: the README of andersonwu2000/Asterism-formalizations projects/acs12.

SOURCES CHECKED:
- arXiv:2211.14820 (Wang): n<=6 Newtonian. Semantic Scholar citers:
  - Ding-Wang-Wei 2026: square+center+1 six-body classification; not relevant.
  - Xu 2026: ring problem; not relevant.
  - Fernandes-Silva-Vidal 2025: stacked CCs; not relevant.
  - Tang-Zhu.
- arXiv:1305.3191 (ACS) citers 2023-2026: Huangfu-Shen 2611.06465, Tomar 2609.35632, Dias-Tsai, Roberts 2411.07867, Hampton 2407.18615 and others. None addresses Problem 12 except Tang-Zhu. Semantic Scholar does NOT index Hexagon, so the solution is invisible there.
- Hampton 2015 citers: only Tang-Zhu and Wang are relevant.
- Semantic Scholar 2026 search also surfaced 2610.28168 and 2610.16107 (five-body finiteness). Not relevant here.
- hexagon:2610.00526 (via mirror HTML and text): claims all-n Newtonian rigidity. AI-developed. "no independent human expert review". No code; one exact rational step.
- hexagon:2611.00760 (via mirror text): extends the claim to all alpha>=0, n>=2.
- cole-dexter/research physics/chenciner-cocircular:
  - Audit: no error found.
  - Lean: mainTheorem is sorry-free (my grep of the import closure agrees: the only "sorry" hits are in comments). Their own audit notes the .olean files were not replayed with lean4checker.
  - I checked Statement.lean myself:
    - Hypotheses: unit circle, injective positions, positive masses, and Newtonian CC equations centered at the circle center with lambda existential.
    - Conclusion: equal masses and the n-th roots of unity up to rotation and relabeling.
    - The centre-of-mass condition is derived (lam_pos, centred). PaperTheorem has the dimensional form with the explicit centring hypothesis.
    - This faithfully matches Chenciner/ACS Problem 12 (Newtonian).
  - The lakefile points Mathlib at a local path, so it is not reproducible as-is from a fresh clone.
- andersonwu2000/Asterism-formalizations acs12 README: a second, author-side Lean development of the full-range theorem. Not inspected beyond the README.
- GTommei/7-body-central-configurations: repo exists (description from gh search). Contents not accessible here.
- Web search engines: no hit for any of the above. The claims are invisible to standard web and arXiv searches; the triage's negative result came from this.

NOTES:
- Statement match: the scout statement matches Wang's Theorem 1.1 and Chenciner's question. ACS Problem 12 is the same question (the 2611.00760 introduction frames it over the power-law range). The scout's n=7 criterion arithmetic is not relevant any more.
- Provenance caution: both claims are AI-generated and unrefereed, on a non-arXiv server. The confidence rests on:
  - a third-party sorry-free Lean proof whose statement I read and judge faithful;
  - a second, independent Lean development by the author;
  - a third-party line audit.
  Neither Lean build was reproduced by me. That is the residual risk, and it is why confidence is medium-high rather than high.
- Mitty's lab should not attack this problem: any result would duplicate the Oct 2026 claim. At most, a "verify/reproduce the formalization" task could be filed, and it would need Lean installed plus network access to hexagonmath.org and github.com.
- N (novelty potential, 1-5) = 1. T (tractability, 0-1) = 0.9 in the sense that it is demonstrably tractable (claimed proof exists, 14 pp). Its research value to us is ~0.
