# Computation report: cclp-ads5-reverse-isoperimetric-abq-negative (exploratory round, 2026-12-10)

All commands run from the repo root with `.venv/bin/python`. Machine was heavily loaded by another job (load ~150), so runs were scaled down; no file exceeds 5 MB.
Convention: r+ = 1 (scaling), a, b, q, g are in units of r+; "R12" = R^12 = W^3/(27 N^4 Xa^2 Xb^2) (identity checked exactly at 50 random rational points by `checkF.py`, 50/50).

## (a) Which T formula is right
- Source fetch (pdftotext of arXiv:1012.2888 eq. 3.37): CGKP print T = { r+^4 [1 + g^2 (r+^2 + a^2 + b^2)] - (ab+q)^2 } / ( 2 pi r+ [...] ), i.e. coefficient g^2(r+^2+a^2+b^2). The statement file transcribes CGKP faithfully.
- Original CCLP, hep-th/0506029 eq. (8): kappa = { r+^4 [1 + g^2 (2 r+^2 + a^2 + b^2)] - (ab+q)^2 } / ( r+ [(r+^2+a^2)(r+^2+b^2)+abq] ), T = kappa/2pi, i.e. g^2(2 r+^2 + a^2+b^2).
- So the typo is in the CGKP paper (and hence in statement.md, which copies it); the CCLP original is the corrected form.
- Independent confirmation: `exact_checks.py` (exact Fractions, forward-mode AD of M(S,Ja,Jb,Q,P) from the CCLP charges): rerun result `exact_checks_rerun.out`: A=4S 40/40; V = dM/dP 40/40 (statement V is right); T(statement) = dM/dS 0/40; T(corrected) 40/40. (Note: this checks the first law on the CCLP charges as printed in CGKP/CCLP, consistent with the CCLP original.)
- Consequence: the "T >= 0" condition in statement.md must use the corrected T. With the typo'd T the sign condition would be wrong (weaker: omits g^2 r+^2).

## (b) Outer-horizon condition
Exact identity (verified 120/120 in exact_checks.py): with x = r^2, y = r+^2, P(x) = (x+a^2)(x+b^2)(1+g^2 x)+q^2+2abq,
Delta(r) = P(x)/x - P(y)/y = (x - y) B(x) / (x y),  B(x) = g^2 x y (x+y+a^2+b^2) + x y - (ab+q)^2.
B is strictly INCREASING in x>0 (statement.md/lit_check says "decreasing" for the factor defined with the opposite sign; only a sign convention slip). Hence: if B(y) >= 0 then B(x) > 0 for x > y and r+ is the largest root (B(y)=0 gives a double root, extremal). If B(y) < 0, B has a root x* > y (B -> infinity), so r+ is not the largest root. And B(y) = r+^4[1 + g^2(2 r+^2 + a^2 + b^2)] - (ab+q)^2 = numerator of the CORRECTED T. So with the correct T: r+ outermost root of Delta_5  <=>  numerator of T >= 0 (given the denominator (r+^2+a^2)(r+^2+b^2)+abq = A Xa Xb r+/(2pi^2) > 0). Confirmed; with the typo'd T the claim would be false.

## (c) search_seed3 "minR = 0.000269" is floating-point garbage
Files: `c_settle.py/.out`, `c_exactfloat.py/.out`.
- The exact rational value of the reported float point (a=6.4531e-81, b=6.4530e-81, q=-2.19147e80, g=1.54963e80, r+=1), evaluated with the statement's A, V in exact Fractions: admissible (T_num >= 0, abq<0, V>0, A>0) and R = 2.88859174 (not 2.7e-4).
- Normalised neighbourhood: for g in {1.55e80, 1e3, 1e20, 1e80} with ag = 0.99999, bg = 0.99998 and q = q0 + t (q1-q0), t in {1e-30, 1e-10, 1e-3, 0.1, 0.5, 0.9, 0.999} (q rounded to exact rationals from 400-digit mpmath): all admissible, R from 2.1949 (t=0.999) to 2.8886 (t->0, extremal). g-independence of the values (agreement to 9 digits across g=1e3..1e80) also confirms scaling. No R < 1. Conclusion: not a violation; float breakdown (Hnum 1e156, cancellation in W,N).

## (d) Cleaner search (mpmath, 80 digits; 400 digits whenever R12-1 <= 0 or < 1e-6 (a^2+b^2))
Files: `d_search.py` (Nelder-Mead in mp; outputs `d_search_seed1.out/.json` (60 starts per scenario), `d_search_seed2.out/.json` (100 starts)); `d_random.py` (stratified random scan; `d_random_seed7.out/.json`).
Parametrisation (all in mp, scale-normalised): u = ln g (|u|<=30), ag = sigmoid(ea), bg = sigmoid(eb) (so 1-ag as small as 1e-35), q = q0 + (q1-q0) exp(-w) with q0 = -(ab+h) the extremal T=0 value (w large = extremal), h = sqrt(1+g^2(2+a^2+b^2)), q1 = min(0,-ab+h). WLOG a,b>0, q<0 (symmetries preserve A,V,T). Admissible = abq<0, corrected T-numerator >= 0, Xa,Xb>0, N>0, W>0 (V>0).
Important: R = 1 identically at a=b=0 for every q, g (static RN-AdS), so inf R = 1 is attained on that whole locus, not only at Schwarzschild; an unconstrained optimizer exploits this (and 80-digit underflow at a ~ 1e-48). Hence searches impose a hard constraint a^2+b^2 >= delta (r+=1 units) and report min R-1 versus delta (R12-1 ~ c*delta expected).
Scenarios (21): full (delta 1e-12..10), extremal T=0, a=b, a=b extremal, ag=0.999/0.999999 (+extremal), ag=bg=0.99999 (+extremal), b/a = 1e-3, 1e-8 (+extremal, +ag=0.9999), bg=0.99999 with a small.
Results (seed 1 and 2 agree to 3-4 digits; minimum over scenario of R):
| scenario | min R found | at |
|---|---|---|
| full, delta 1e-2 | 1.00000069 | a~b~0.0707, q~-1.67e-3, ag~6e-4 |
| full, delta 1e-1 / 1 / 10 | 1.0000638 / 1.003440 / 1.0512 | a=b-ish, small q, small ag |
| full, delta 1e-6 / 1e-12 | 1+1e-13 / 1+1e-25 (R12-1 ~ delta, exactly the near-Schwarzschild infimum) | small a,b |
| extremal (T=0), delta 1e-4 / 1e-1 / 1 | 1.0000083 / 1.0075 / 1.0446 | b=a/... , q=-1.0000001 |
| a=b, delta 1e-1 / 1 | 1.0000638 / 1.003440 | |
| a=b extremal, delta 1e-1 | 1.00816 | |
| b/a = 1e-3, 1e-8 (delta 1e-2) | 1.0000028 | |
| ag=0.999 / 0.999999 (delta 1e-2) | 1.4963 / 2.6599 | R grows without bound as ag->1 |
| ag=bg=0.99999 | 2.2268 (extremal 2.9798) | |
| bg=0.99999, a small | 2.1955 | |
Minimum of R12-1 over the unconstrained region is 0 (a=b=0 locus); nowhere negative. No "VIOLATION CANDIDATE" line was printed in any run.
Random scan `d_random.py` (seed 7, 6 workers x 150000 draws, 9 modes: ag->1, ag,bg->1, a=b, b<<a, small g, large g, extremal w in [40,200], uniform t): 896,978 admissible points, 0 violations; min R12-1 = 2.4e-42 (at a~2.9e-20, b~1.1e-20, i.e. near static), min (R12-1)/(a^2+b^2) = 8.8e-12 at a=b=1.3e-9, q=-3e-6 (consistent with GJN: R12-1 ~ 2 q^2 eps^2, ratio -> 0 only as q->0). Recheck at 400 digits was automatic for all points with R12-1 < 1e-6 (a^2+b^2).
Ranges reached: g r+ in [1e-13, 1e13] (|u|<=30 in optimiser, <=14 in random scan), 1-ag down to ~1e-35 in the sigmoid parametrisation (1e-6 fixed scenarios), b/a down to 1e-8 (optimiser) and ~1e-26 (random, mode 4), extremal to T-numerator relative 1e-40.
Min R found overall in the nonconstrained sense: R -> 1 at a,b -> 0 (any q); with delta fixed, R12-1 ~ delta.

## (e) Structure of F = W^3 - 27 N^4 Xa^2 Xb^2 (`e_struct.py/.out`, sympy; no proof claims)
- F has 696 monomials; degree 6 in q and 6 in G. F(a=b=0)=0 identically (static case R=1).
- F(b=0) = a^2 * P(a,q,G): so abq=0 slice factors a^2.
- F at a=b factors as  -a^2 (G a^2 - 1)^3 * K(a,q,G)  = a^2 Xa^3 K  (Xa>0), so reduces to a smaller polynomial K (degree ~16 in a).
- F(q=0) = (G+1)^2 (a^2+1)^3 (b^2+1)^3 * (polynomial in a,b,G, deg 6 each), consistent with the Kerr-AdS5 proof (CGKP 4.2.1).
- G=0 (ungauged) F is a polynomial in (a,b,q) with all low-order terms positive (a^12(1+b^2)^3 + ...); G eliminated at T=0 via G=((ab+q)^2-1)/(2+a^2+b^2) gives numerator of degree ~24+ in (a,b) over (a^2+b^2+2)^6; it irreducible-ish (one big factor).
- Monotonicity in |q| on abq<0 side (older scan_mono.out): d log R12/dq < 0 at 94.8% of 4e5 float points, fails at 5.2% (largest violation at a~1.02/g..., ag~0.97, small |q|), so no global monotone structure; but failures occur at small |q| where R is far above 1.
- Observations only: R12-1 vanishes to second order in (a,b) at the static locus; the sign-sensitive piece is the cross term abq in W and N. A structural proof would probably need a q-dependent case split or SOS on a 4-variable semialgebraic set; not attempted.

## Reproduce
- (a),(b): `.venv/bin/python problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/exact_checks.py` (1 s).
- (c): `c_settle.py` (needs cwd = repo root), `c_exactfloat.py` (seconds). (c_settle.py had its `if __name__` stub edited out; it runs top to bottom.)
- (d): from compute/: `../../../.venv/bin/python -W ignore d_search.py SEED NSTART` (seed 1: 60, seed 2: 100; 1 min unloaded, 13 min at load 150), `d_random.py 7 150000` (5 min loaded). Fixed seeds. Large 1.5M run was killed on timeout (load) and not used.
- (e): from repo root: `.venv/bin/python -c "import os,sys; os.chdir('problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute'); sys.path.insert(0,'.'); exec(open('e_struct.py').read())"` (1 min).

## Limitations
Numerical, heuristic coverage only (local optimisation + random sampling); proves nothing. V>0 and N>0 imposed; CTC-freeness not imposed (would only shrink the domain). Regions with |u|>30 (g r+ beyond 1e13) and 1-ag < 1e-35 not explored; ultra-spinning limit ag->1 shows R increasing. Typo in T implies earlier lit-check "T>=0" (statement T) wording must be updated.
