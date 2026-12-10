# Computation report (round 1, exploratory)

## What was computed
Definitions: A_{n,m}(A,B) = average of Tr(B A^{c1} ... B A^{cm}) over compositions c of n into m parts (source Lemma 3; equals binom(n+m,m)^-1 Tr S_{n+m,m}). (L): log A_{n,m}(e^a,e^b) - log Tr e^{na+mb} >= 0. (E): A_{n,m}(A,B) / Tr(A^{n/m}B)^m >= 1.
1. Hunt for (L): (3,3) d=3(control),4,5,6 complex; d=4,5 real; (5,3),(4,4) d=3 complex+real. ((3,5) = (5,3) with a,b swapped, not run separately.)
2. Hunt for (E): (3,3) d=3,4,5 complex, d=4 real; (5,3),(4,4) d=3 complex+real; plus rank-deficient PSD A=MM*, B=NN* (rank d-1) for (3,3) d=4, (5,3),(4,4) d=3.
3. P_n (source Sec. 4) built exactly, Bernstein-certified for n=3..10.
4. Tracial SOHS SDP for (E_{3,3}).

## Method + files (all in this directory; seeds fixed)
- `hunt.py` (L-BFGS-B, finite-difference gradients, floating point, heuristic). Regimes: random, nearcomm (small rotation), rank1 (b with one huge eigenvalue), wide (eigenvalues in [-10,10]), large (scale 0.4-30). Modes: `f` min log-ratio; `h` min f/||[a,b]||^2; `g` scale-free tightness rho = (A_{nm}-Tr e^{na+mb})/(Tr e^{na}e^{mb}-Tr e^{na+mb}) (for E: analogous with Tr A^nB^m). Each (regime,mode) gets 120 starts for first batch (1200 runs/config; d=5,6, 5-ish configs fewer, see logs). Drivers `run_hunts.sh`, `run_hunts_g.sh`, `run_hunts2.sh` (second batch throttled to 6 workers, 1 BLAS thread after coordinator request; first batch ran with 14 workers). Logs: `out/hunt_log.txt`, `out/hunt_log2.txt`, `out/hunt_g_log.txt`; raw `out/hunt_*.json`. Command e.g. `MODES=f,h NPROC=6 OMP_NUM_THREADS=1 ../../../.venv/bin/python hunt.py L 3 3 4 c 120 7`.
- `task3_pn_cert.py n [depth]` (exact gmpy2 rationals, adaptive Bernstein on the source's 3 charts), `task3_floatcheck.py` (mpmath 30 digits), `task3_identity_check.py` (Prop 2), `pn_poly.py` (given), `explore.py` (given).
- `task4_sohs.py` (cvxpy; CLARABEL/SCS). Sanity variant run on a known SOHS.

## Results
### Task 1/2 (floating, minimum of f = log ratio over all runs; none below -1e-9)
Every run ended at f >= -2.2e-14 (float noise); the optimiser always slides to f ~ 0 (commuting configurations or flat large-scale limits). Mode f min / mode h min (h = f/||[a,b]||^2):
| case | field | runs | min f | min h |
|---|---|---|---|---|
| L(3,3) d=3 control | c | 1200 | 5e-14 | 6.6e-11 |
| L(3,3) d=4 | c / r | 1200 / 1200 | 2.8e-14 / 3.6e-14 | 5.5e-10 / 3.0e-10 |
| L(3,3) d=5 | c / r | 1200 / 400 | 5e-13 / 0 | 1.9e-11 / 3.8e-10 |
| L(3,3) d=6 | c | 300 | 8.6e-13 | 5.5e-9 |
| L(5,3) d=3 | c / r | 1200 / 1200 | 4e-14 / -2.1e-14 | 1.2e-11 / 1.5e-12 |
| L(4,4) d=3 | c / r | 1200 / 1200 | 6e-14 / 0 | 1.6e-11 / 2.5e-11 |
| E(3,3) d=3 | c | 1200 | 9e-16 | 3e-11 |
| E(3,3) d=4 | c / r | 1200 / 1200 | 4.6e-14 / 8.9e-16 | 7.8e-10 / 4.2e-10 |
| E(3,3) d=5 | c | 400 | 5.4e-13 | 4.7e-9 |
| E(5,3) d=3 | c / r | 1200 / 1200 | 2.9e-15 / -1.8e-15 | 5.9e-11 / 5.0e-12 |
| E(4,4) d=3 | c / r | 1200 / 1200 | 5.8e-15 / -3.3e-16 | 2.2e-11 / 4.8e-11 |
| E rank-deficient (3,3)d4 / (5,3)d3 / (4,4)d3 | c | 60 each | 5.8e-9 / 4.9e-14 / 1.3e-12 | - |
The `h` objective's minimisers are at large norm (comm ~ 10-70), i.e. it is not detecting a local second-order negativity; a negative direction near commuting points would have made h negative. None did.

Scale-free tightness mode `g` (more informative; minimum of rho, need rho>=0 for (L)):
L(3,3): d=4 c 0.2998, d=4 r 0.2999, d=5 c 0.2999, d=6 c 0.2999; E(3,3) d=4 c 0.2997, d=4 r 0.3000.
L(5,3) d=3: 0.139; E(5,3) d=3: 0.139; L(4,4) d=3: 0.108; E(4,4): 0.109.
So (L) and (E) are not close to tight in this normalisation (rho = 0.3 for n+m=6, attained at many scale-limit points, no sign of dimension dependence d=3..6), margins shrink with n+m (0.30 -> 0.14 -> 0.11). (E) never failed while (L) held; E failure was not observed at all.

### Task 3: P_n route (exact)
- My `pn_poly.build` reproduces the source tables: deg P/R = 18/14 (n=3), 72/68 (n=4); omega0,omega1 = 1,8 and 10,8; nnz R = 116, 2283; minimal Bernstein coefficients agree with the source's Table after the factor N^6 (e.g. n=3 chart II 729/3.2e6 *10^6 = 227.8; n=4 chart II 32/759375*15^6 = 480). Polynomial P vs raw definition of Delta checked with mpmath at 300 random points per n=3..7 (rel diff <= 1e-16 except n=6: 6.7e-9, attributable to cancellation near zero of P; not investigated further; the exact division P=(Y-X)^2(1-Y)^2 R is verified exactly).
- P_n = (Y-X)^2(1-Y)^2 R_n exactly divisible for n=3..10, and R_n has ALL Bernstein coefficients positive on the source's three charts with NO subdivision, for n=3,...,10 (exact rationals, `out/task3_n*.txt`). Smallest coefficient (chart III, scaled by N^6; decreasing fast): n=5: 0.516, n=6: 940, n=7: 0.0148, n=8: 2.3e-3, n=9: 519, n=10: 5.4e-5. n=5 omega0=13, deg R=86, nnz 3616; n=6 k=1 (degree 32); n=7 deg R 122.
  => P_5, P_6, P_7 >= 0 on 0<=x<=y<1 (also P_8..P_10). 
- Checking Remark 7(ii): I re-derived Prop 2 (identity numerically verified n=3..8, rel err <= 6e-13), Lemma 5 (pairing: re-read, the algebra is n-independent: needs only Delta>=0 symmetric, G_n>=0), Lemma 6 (square-root removal: n-independent, only uses S1+S2>=sqrt Q, GM>=HM, definitions). Reduction G_n>=0 from G_n(x,y,1) by homogeneity and symmetry is n-independent. I found NO step depending on n=3,4. Only the exact certificate of P_n >= 0 depends on n (and the substitution x=X^k, k=1 if 3|n else 3). Hence, modulo the source's lemmas, (E_{5,3}), (E_{6,3}), (E_{7,3}) hold for d=3, hence (L_{5,3}), (L_{3,5}), (L_{6,3}), (L_{3,6}), (L_{7,3}), ... for d=3 (via ALT+Lie-Trotter, source Lemma 2). Floating check `min G` over random points positive for n=3..7. This is a computation, not a Lean-checked proof; the Bernstein principle is standard, certificate exactness rests on gmpy2 rationals and my independent `pn_poly` builder (the source's own `bmv_certificate.py` generalised was not run; my builder is independent of it and matches it for n=3,4).
- NOT covered: (4,4) at d=3 (m=4 needs a different argument: path weights of length 4 in dimension 3, more negative terms), and any d>=4.

### Task 4: tracial SOHS for E_{3,3}
f = (1/20)Tr S_{6,3}(X^2,Y^2) - Tr(X^2Y^2)^3 (4 cyclic classes). Gram over the 64 words of length 6 (parity blocks 32+32), 180 cyclic-class constraints, minimise inf-norm residual t with G>=0. Result: t = 3.66e-4 (CLARABEL, trace cap 50 and 1000), 3.4e-4 (SCS), i.e. stably nonzero: numerically NO degree-6 tracial sum of Hermitian squares (cyclic equivalence only) exists. Sanity run on a planted SOHS gives t = 1.2e-9. Caveats: a residual of 4e-4 against coefficients O(0.05-1) is small; floating-point only; an exact infeasibility proof (dual certificate) was not extracted. Higher-degree certificates (multiplying by a positive tracial polynomial, or degree-8 words with extra relations) were not tried. Note f vanishes at X=Y=I so strict feasibility is impossible, so zero residual would need exact solutions on the boundary; the obtained 3.7e-4 is nevertheless far above solver tolerance (1e-9 in the sanity case).

## Surprises / conjectures
- (L) and (E) margins in scale-free form: rho_min = 0.300 for (3,3) in all d=3..6, real or complex; 0.139 for (5,3), 0.108 for (4,4). Suggests (L_{3,3}) is true for all d with room to spare, unlike the (5,5) upper bound.
- P_n >= 0 holds with a single Bernstein box per chart up to n=10, so (L_{n,3}) at d=3 looks provable for all those n; the margin shrinks (chart III 5e-5 at n=10), a genuine all-n argument would need a different method.
- Dimension-free degree-6 SOHS does not exist for E_{3,3}, so the d>=4 case via pure SOHS needs more (higher degree, or a non-SOS argument).

## Candidate counterexamples
None. COUNTEREXAMPLE TO (L): no. COUNTEREXAMPLE TO (E): no.

## Limitations
Heuristic local optimisation in floating point; no guarantee of global coverage, d=5,6 and Er cases had fewer starts; first batch ran with 14 workers/multithreaded BLAS (load issue flagged by coordinator; later batch throttled). (3,5) and E(3,3) d=6 and real d=6 not run. Float errors ~1e-14 in f. SDP exploratory.
