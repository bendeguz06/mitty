# Computation report: confirm-cas for the probe proof of R >= 1 (CCLP AdS5, abq < 0)

ORCHESTRATOR §3b″, pass `confirm-cas`, computer on opus, 2026-12-11. The agent's harness blocked its own write of this file. The orchestrator transcribed its returned report here without changes to content.

## What was computed (precise ranges, definitions used)
Everything here is written from scratch; nothing is reused from compute/report.md.
- **Inputs.** A and V are taken from statement.md as printed. r+ = r is kept general.
- **Ratio.** R is defined as in CGKP (4.2) with D = 5, so A_3 = 2pi^2/Gamma(2) = 2pi^2 and R^12 = (4V/A_3)^3 (A_3/A)^4.
- **Probe steps.** Steps 0-3, the equality case, q = 0, the GJN expansion and the hypotheses used, plus a homogeneous version with r+ restored.
- **Source checks.** An exact first-law check of V, independent of compute/report.md, and a cross-check of A and V against the source.
- **Sanity check.** Random exact-rational sampling on the source domain.

## Method + files
All files are in `problems/cclp-ads5-reverse-isoperimetric-abq-negative/compute/confirm/`. Run each with `.venv/bin/python <dir>/<script>` from the repo root.

| Script | Checks | Runtime |
|---|---|---|
| `symbolic_checks.py` / `.out` | items 1-6 and 8-9 (Steps 0-3, combined certificate, homogeneous form, equality case) | 15 s |
| `side_checks.py` / `.out` | GJN series, the N > 0 lemma, out-of-domain examples | 0.4 s |
| `first_law_check.py` / `.out` | first law at 15 random rational points × 5 directions, for both readings of T | 2.5 s |
| `source_crosscheck.py` / `.out` | A and V against CGKP arXiv v1 | 5 s |
| `random_exact.py` with args `20000 12345` → `random_exact_seed12345.{out,json}` | random exact check | 22 s |
| `random_exact.py` with args `100000 7` → `random_exact_seed7.{out,json}` | random exact check | 88 s |

Everything runs on a single core in under 1 GB, with no external tools.

## Results

### Algebra (all exact)
1. **Normalization.** R^12 = (2V/pi^2)^3 (2pi^2/A)^4. R^12 is scale-invariant: R^12(r,a,b,q,g) = R^12(1, a/r, b/r, q/r^2, g r).
2. **Step 0.** At r+ = 1, A/(2pi^2) = N/(Xa Xb) and 2V/pi^2 = W/(3 Xa^2 Xb^2). Hence R^12 = W^3/(27 N^4 Xa^2 Xb^2).
3. **Step 1.**
   - Identities (i), (ii) and (iii) hold, as do the intermediate form of W and the decomposition W = u + v + w.
   - The hand value W(0.5, 0.3, -0.4, G=1) = 544991/160000 is reproduced.
4. **Step 2 (AM-GM).**
   - With S = u + v + w: (u+v+w)^3 − 27uvw = (1/2) S Σ(u−v)^2 + 3[u(v−w)^2 + v(w−u)^2 + w(u−v)^2].
   - uvw = Xa^2 Xb^2 αβ Xq Yq.
5. **Step 3.** αβ Xq Yq − N^4 = q^2[(a^2+b^2)N^2 + a^2 b^2 q^2] holds identically. The hand values 19, 1044 and 724 are reproduced.
6. **The whole proof is one exact identity in (a, b, q, G):** W^3 − 27 N^4 Xa^2 Xb^2 = AMGMcert(u,v,w) + 27 Xa^2 Xb^2 q^2 [(a^2+b^2) N^2 + a^2 b^2 q^2].
7. **With r+ restored, directly from the source formulas:**
   - u = αβ Xa Xb r^2, v = Xb[α^2 r^2 + (αb + aq)^2], w = Xa[β^2 r^2 + (βa + bq)^2].
   - R^12 = (u+v+w)^3/(27 N^4 Xa^2 Xb^2 r^2).
   - The defect is αβ Xq Yq − N^4 = q^2[(a^2+b^2) r^2 N^2 + a^2 b^2 q^2 r^4].
   - The checker's first guess at the r-weights for this identity printed FAIL. That was the checker's own error; the corrected weights pass. The probe states only the r+ = 1 form, which is correct.

### Hypotheses actually used
- **Signs of u, v, w.** u, v, w >= 0 needs exactly Xa, Xb >= 0, because α, β, Xq, Yq and r^2 are always positive.
  - The source's a^2 g^2 < 1 and b^2 g^2 < 1 supply this, and it is genuinely needed: at a = b = 2, q = −1, G = 1 we get Xa = Xb = −3, W = −309 and R^12 < 0.
- **A > 0 and N.** Given Xa, Xb > 0, A > 0 is equivalent to N > 0. V > 0 then follows from u > 0. The proof only divides by N != 0. Nothing is used silently.
- **Not used:** the sign of abq, g > 0, the horizon condition, and T in either reading.
- **N > 0 on the corrected outer-horizon domain is automatic.** Exactly, (1+s)^2 − x^2 − x(2+s) at s = 2x + y equals x^2 + 3xy + 2x + y^2 + 2y + 1 > 0.
- **Erratum in the probe's side remark:** "a^2 b^2 G < ab" must read "< |ab|". The proof does not use this remark.

### Equality case
- R = 1 exactly when a = b = 0, for any q and G.
- At q = 0, exactly: u − v = −αβ Xb a^2 (1+G) and u − w = −αβ Xa b^2 (1+G).
- GJN check: at a = b = eps and q = e5, R^12 and the bound both equal 1 + 2 e5^2 eps^2 + O(eps^4).

### Fidelity of V and A to the source
- **A.** A(statement) = 4 S(CGKP v1 eq. 3.37), exactly.
- **First law.**
  - With P = 3g^2/(4pi) and V from statement.md, dE − T dS − Ωa dJa − Ωb dJb − Φ dQ − V dP = 0 exactly, in all 5 directions at all 15 rational points.
  - This needs CCLP's corrected T, g^2(2r^2+a^2+b^2). With T as printed in statement.md, 73 of 75 components are nonzero. This independently confirms the T typo.
- **Cross-check against CGKP v1.**
  - The q-dependent terms of v1 eq. (3.39) match statement.md's V exactly, under V = −(16pi/3)Θ.
  - V(q=0) matches the Kerr-AdS form V = r+ A/4 [1 + (1+g^2 r+^2)/(3 r+^2)(a^2/Xa + b^2/Xb)]. This form was quoted from memory, not fetched.
  - A literal reading of v1 eq. (3.8) for Θ0 gives 2/3 of that Kerr-AdS piece. This looks like a normalization or reading issue in v1 and does not matter, because the first-law check settles V.

### Random exact-rational check (heuristic)
Two runs, with 20,000 points per regime (seed 12345) and 100,000 per regime (seed 7):

| Quantity | seed 12345 | seed 7 |
|---|---|---|
| R^12 < 1 | 0 | 0 |
| R^12 below the probe's bound | 0 | 0 |
| A <= 0 | 0 | 0 |
| V <= 0 | 0 | 0 |
| min(R^12 − 1) | 1.5e-17 | 1.6e-18 |

- **Domain:** r+ in [10^−1.5, 10^1.5], g in [10^−2, 10^2], a^2 g^2 < 1, b^2 g^2 < 1, abq < 0, and the corrected horizon condition, all tested exactly.
- **Regimes:** generic, ultraspin (a g → 1), both ultraspin, small a and b, and small b. Half of each regime's points are near the extremal boundary.
- **Location of the minima:** both are positive exact rationals near a = b = 0.

## Surprises / conjectures suggested by data
None that contradict the probe. The whole proof is the single identity in item 6 plus Xa, Xb >= 0. That makes it easy to formalize: `ring` for the identity, then `positivity`/`nlinarith` for the right-hand side.

## Candidate counterexamples (with independent verification)
None.

## Limitations
- The random check is heuristic; the proof rests on the exact identities.
- The first-law inputs (CCLP E, J, Q, Ω, Φ) are the checker's reading of CGKP v1 (3.37). The exact first law in 5 independent directions makes a transcription error very unlikely.
- Novelty was not checked in this pass; see `novelty_check.md`.

VERDICT: CONFIRMED
