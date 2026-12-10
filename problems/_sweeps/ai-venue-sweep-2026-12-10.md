# AI-venue sweep, 2026-12-10 (lit-checker, standard tier)

Venues searched: GitHub (gh issues/PRs/code/repos, plus file-tree grep of the-omega-institute/trureturing and TRBF/kogaion), Zenodo API, hexagonmath.org API (/api/v1/works?q=), arXiv API (to 2026-12-10), Semantic Scholar forward citations, web search.
Limits: GitHub search was rate-limited (30/min), so omega-repo issue/PR keyword searches were run for topic words, not for every arXiv id; omega's tree has ~56k files (grepped by path). Hexagon API only shows works from 2610-2612 and its q-search is exact-ish; zero hits is weak evidence. Zenodo search is OR-noisy; quoted-phrase queries used. Google Scholar not accessible.

## refined-bmv-lower-bound
Queries: omega issues/PRs "BMV", "Bessis", "refined BMV", "Hagele"; omega tree grep RefinedBMV; Zenodo "Bessis-Moussa-Villani", "BMV conjecture"; hexagon BMV/matrix terms; arXiv all:"Bessis-Moussa-Villani".
Hits:
- omega PRs #32612 (3,3) all finite dims, #32629 (4,3) all dims, #32753 (5,3) all dims, #32905 (p,3) p=8,9,10 all dims, #32670/#32737 d=3,4 p=5,6,7, #32830 three-spectrum all degrees, #33891 (4,4) all dims (PSD form, "arbitrary finite size"), #33930/#33955/#34023/#34036 (6..10,4), #34433 (13,4), #34472 (17,4). All merged 2026-11-21..26, Lean-checked (std3) per PR text, unrefereed; PR text says "Historical priority remains unverified". Blueprint: D5/S3/Quantum/Analysis/RefinedBMV33.md (E33_all), RefinedBMV/DimFour.md etc.
- Zenodo 24562123 (Su Chen, 2026-11-26): claims (E_{n,3}) and hence L_{n,3}, L_{3,n} for ALL n, d=3 (analytic). Unrefereed; Jung (below) says full-triangle quartic for every n "remains open", so Chen's claim is disputed/unverified.
- Zenodo 24980844 and 24989301 (H. Jung, 2026-12-09): d=3, (n,3) certified for n<=39 and multiples of 3 to 72; conditional obstruction to triangle-local proofs for d>=4; states open: (E_{3,3}),(E_{4,3}) d>=4 (contradicted by omega #32612/#32629).
- google-deepmind/formal-conjectures #3457 closed (formalization only).
- arXiv: nothing after 2026-12-01 settling L_{n,m}.
Verdict: PRIOR RESOLUTION FOUND for the registry's smallest targets: T1 (L_{3,3}, d=4; indeed all d) and T2 ((5,3) and (4,4) for d=3; (4,4) all d), by omega-institute/trureturing PRs #32612, #32629, #32753, #33891, dated 2026-11-21 to 11-24 (before our 12-04/05 check). Full L_{n,m} (all n,m,d) still appears OPEN.

## kerr-newman-polar-view-size-inequalities
Queries: omega issues/PRs "Kerr-Newman", "photon sphere", "shadow", "Schwarzschild", "Kerr"; omega tree grep; Zenodo Kerr-Newman shadow/photon sphere; hexagon "Kerr", "photon sphere", "horizon"; arXiv "size of rotating black holes", Kerr-Newman shadow; Semantic Scholar citers of 1911.12368 (55; newest 2611.40812).
Hits: omega PR #35000 (Kerr-Newman first law/Smarr/Penrose, not size inequalities); Zenodo 23136697 (Goodchild, small-spin shadow-area formulas, related, no inequality chain); hexagon 2611.01412, 2612.00243 (unrelated). No citer proves 3sqrt3 M/R_sh >=1 etc. for Kerr-Newman.
Verdict: NO PRIOR RESOLUTION FOUND.

## cclp-ads5-reverse-isoperimetric-abq-negative
Queries: omega "isoperimetric", "thermodynamic volume", "AdS"; GitHub repos "reverse isoperimetric inequality"; Zenodo reverse isoperimetric/thermodynamic volume; hexagon "isoperimetric", "AdS", "thermodynamic"; arXiv reverse isoperimetric; Semantic Scholar citers of 1012.2888 (200+, newest 2612.12275).
Hits: kevin-goldstein/isoperimetric-counterexample (code for 2612.00142, AdS7); arXiv 2606.28427, 2508.13235 (Kumar, conditional/local arguments, not CCLP abq<0 proof); 2512.07825 (Bakhtiarizadeh, 4piJ^2/(3MV)<1, related); 2612.12275, 2611.13074 (not RII). Nothing proves/refutes R>=1 for CCLP g>0, abq<0.
Verdict: RELATED WORK (2612.00142 and repo above: D=7 counterexamples, explicitly not D=5). NO PRIOR RESOLUTION FOUND.

## kerr-newman-hod-orbital-period-bound (novelty re-check)
Queries: arXiv Hod orbital period / Kerr-Newman orbital period; Zenodo; hexagon "Hod"; omega "orbital period","Hod"; Semantic Scholar citers of 2503.21218 (4).
Hits: arXiv 2612.07848 (Y. Peng, 2026-12-04): proves T_min >= L_ph for Kerr-Newman with no energy condition (convexity of a quartic); says Hod T>=4piM has only "supporting evidence" in Kerr-Newman and fails in supergravity/classical matter; does not prove T>=4piM for KN. 2610.40843 (static upper bound). omega PR #35000 unrelated.
Verdict: RELATED WORK (2612.07848). No prior proof of T>=4piM for KN found; novelty claim stands, but cite 2612.07848.

## kerr-newman-lyapunov-entropy-bound (novelty re-check)
Queries: arXiv Lyapunov/photon/entropy/Kerr-Newman; Zenodo; hexagon; omega "Lyapunov" (hits unrelated quantum/dynamics); Semantic Scholar citers of 2403.10605 (17) and 2503.21218.
Hits: 2412.10328 (spherical only), 2610.30736 (rotating Lyapunov bounds via photon-ring radius, not lambda^2<=pi/(4S)), 2605.29923 (saturation of chaos bound), 2612.00277. None proves the entropy bound for Kerr-Newman.
Verdict: NO PRIOR RESOLUTION FOUND (RELATED: 2610.30736).

## myers-perry-single-spin-thermo-volumetric-inequality (novelty re-check)
Queries: arXiv/Zenodo/hexagon/omega "Myers-Perry", "thermo-volumetric", "isoperimetric"; Semantic Scholar citers of 2609.14108 (only 2612.00142).
Hits: nothing proving the inequality; 2612.00142 cites it for context.
Verdict: NO PRIOR RESOLUTION FOUND.

## horak-rosa-extended-petersen-class-1
Queries: omega issues/PRs "Petersen", "extended Petersen", "Horak"; omega tree (only GeneralizedPetersen zero-forcing files); Zenodo "extended Petersen" (0); hexagon "Petersen", "edge colouring", "class 1" (2612.00890 is generalized Petersen monoid graphs, unrelated); arXiv; Semantic Scholar citers of 2411.10046 (0); web.
Hits: TRBF/kogaion (same slug; sibling lab) STATUS: horak-rosa UNVERIFIED, same finite computations.
Verdict: NO PRIOR RESOLUTION FOUND (still open; computations only). Original Horak-Rosa 2005 remains unread.

## kamatchi-arumugam-distance-antimagic
Queries: omega "antimagic", "distance antimagic", "neighborhood sum"; GitHub code "distance antimagic" lean; Zenodo/hexagon "antimagic"; arXiv; Semantic Scholar citers of 1312.7405 (18, none a disproof); web.
Hits: TRBF/kogaion problems/kamatchi-arumugam-distance-antimagic (novelty_check.md, verification_disproof*.md, STATUS.md SOLVED_FORMAL, 2026-12-02 onward): conjecture FALSE via (a) subdivision of G(N,p) with Axenovich-Caro-Yuster arXiv:2102.02487 Lemma 2 (r=2: exists graph on N vertices, Theta(N^{3/2}sqrt(log N)) edges, s(H)>=cN^2), N~10^4, order ~10^7; (b) explicit S(K_n), n>=203 via a weak-Sidon bound (Ruzsa 1993), reported with Lean. I confirmed Lemma 2's statement in the arXiv PDF and that route (a) is logically sound (subdivision-vertex weight = g(u)+g(v); adding a Hamilton cycle keeps twin-freeness and monotonicity). I did not re-verify route (b) or the Lean.
Also: google-deepmind/formal-papers LocalDistanceAntimagic.lean (unrelated), zach7036 order-9 repo (known).
Verdict: PRIOR RESOLUTION FOUND (unrefereed): TRBF/kogaion, 2026-12-02 (GitHub), disproof of the conjecture as stated; route (a) independently sanity-checked. Our PARTIAL (verified order<=10) is a finite check of a conjecture that is false at large order; the "OPEN/PARTIAL" framing and any novelty claim should be dropped.

## Changes
- refined-bmv-lower-bound: smallest targets already solved by omega (11-21..24) and Chen/Jung Zenodo; do not attack T1/T2; lit_check "no later paper" is wrong.
- kamatchi: conjecture refuted publicly 2026-12-02 (kogaion).
- Others unchanged; cite 2612.07848 for Hod record.
