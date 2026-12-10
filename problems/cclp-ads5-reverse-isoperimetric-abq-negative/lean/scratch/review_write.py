import json, subprocess
D='problems/cclp-ads5-reverse-isoperimetric-abq-negative/lean/'
REV="Claude Code target-fidelity reviewer (verifier subagent), 2026-12-10"
def fp(n): return subprocess.check_output(['.venv/bin/python','-m','mitty','research','fingerprint',D+n+'.target.json'],text=True).strip()
EV="Reviewer scripts lean/scratch/review_firstlaw.py(.out), review_targets.py(.out)."
R={}
R['parent']=dict(decision="approved",
domains="rp a b q g m real. Hypotheses 0<rp, 0<g, a^2 g^2<1, b^2 g^2<1 (Xi_a, Xi_b>0, the compact CCLP range; AFH Supp. D/E, CCLP eq. (3)), a*b*q<0. Source scope: CGKP 1012.2888 Sec. 4.2 conjectures R>=1 for all black holes; Sec. 4.2.3 claims a proof for CCLP with abq>=0 and only numerics for abq<0; g=0 claimed verified. Target = exactly the open case g>0, abq<0 (g<0 would be identical since everything depends on g^2). Consistency/non-vacuity: witness rp=1, a=1/2, b=1/3, q=-1/5, g=1 (abq=-1/30) satisfies all hypotheses; the positive roots of Delta_r are r=0.02169 and r=1, so rp=1 is literally the largest positive root; R=1.0053775 there (Lean-string conclusion evaluated directly, same value). Lean conventions: rp>0, r>0, Xi_a, Xi_b>0 so no x/0; rpow bases are 2V/pi^2 and (A/(2pi^2))^{-1}: A>0 follows from the hypotheses (area-pos; 20112 sampled admissible points, 0 failures) and V>0 on the domain (volume-pos; 60000 adversarial samples incl. Xi->0, g in [0.01,10], |q| up to 100 rp^2, 0 failures, plus the discriminant argument in volume-pos). Residual MINOR caveat: V>0 is numerically/semi-analytically supported, not yet a proved lemma; if it failed somewhere, Lean's rpow of a negative base would give a spurious value there. CTC-freeness is not imposed: CCLP state it only qualitatively and CGKP/AFH do not impose it; this makes the target stronger than (implies) the physical claim. MINOR consequence: a counterexample to this Lean target would still need a CTC check before being reported as a refutation of CGKP. " + EV,
quantifiers="Universal over rp a b q g m. 2m is fixed by CGKP (3.38) verbatim, so Delta_r(rp)=0. 'r_+ is the largest positive root of Delta_r=0' (CCLP, text after eq. (6), fetched 2026-12-10; AFH Supp. E 'largest root of Delta_5', with the inner-horizon warning) is encoded literally as: forall r>0, Delta_r(r)=0 -> r<=rp, with Delta_r = [(r^2+a^2)(r^2+b^2)(1+g^2 r^2)+q^2+2abq]/r^2 - 2m, CCLP eq. (3) verbatim. Since rp is a root this is exactly 'rp is the largest positive root'. Independently checked: delta-factor identity (sympy), and on 400 rational points (g of both signs, any a,b,q) the literal largest-root predicate (cubic in r^2 solved numerically) agrees with CCLP eq. (8) numerator >=0 in 400/400 cases; an excluded point (rp=1,a=b=0.9,q=-3,g=0.5) has a larger root 1.4765, showing the hypothesis is not vacuous in the other direction. Extremal T=0 included (the source's R>=1 is a closed condition; fine). Physical m>0 is automatic: 2m rp^2 = (y+a^2)(y+b^2)(1+g^2 y)+(q+ab)^2-a^2b^2 > 0.",
assumptions="assumptions list empty; single import Mathlib.Analysis.SpecialFunctions.Pow.Real. Formulas re-derived independently: V = dE/dP|_{S,Ja,Jb,Q} computed from CCLP eqs. (9)-(12) (E, S, J_a, J_b, Q, fetched 2026-12-10) with P = 3g^2/(4pi) (CGKP (1.1)/(1.7), D=5) by 50-digit numerical Jacobian inversion at 40 random points: agrees with the target's three-term V to 4.5e-50 relative (it is also AFH Supp. E eq. (41)). The same first-law computation gives T = kappa/(2pi) with CCLP eq. (8) (g^2(2 rp^2+a^2+b^2)) to 2.8e-50, confirming the formalizer's note that CGKP (3.37)'s printed g^2(rp^2+a^2+b^2) is a typo (it differs, e.g. 1.158 vs 2.184); the target avoids T altogether. A = 2pi^2 N/(Xi_a Xi_b rp) = 4S with S = CCLP eq. (9) and = AFH eq. (39). No hidden assumption beyond the noted omission of CTC-freeness (strengthening).",
conclusion="Lean: 1 <= (4*V/(2*pi^2))^((1:R)/4) * (2*pi^2/A)^((1:R)/3) with V, A written out inline. This is CGKP eq. (4.2) R = ((D-1)V/A_{D-2})^{1/(D-1)} (A_{D-2}/A)^{1/(D-2)} at D=5 with A_3 = 2pi^2 (unit 3-sphere area), direction R>=1 as conjectured. Parenthesisation checked by mechanically translating the JSON statement string to python and evaluating it at 300 random points against independently written A, V, R: max discrepancy 1.4e-38. Schwarzschild-AdS check: a=b=q=0 gives V = pi^2 rp^4/2, A = 2pi^2 rp^3, R = 1. Sampled minimum of R on the parent domain (10320 admissible points): 1.0000000000024 (near Schwarzschild), consistent with the source's numerics. Faithful encoding of the open case of CGKP Sec. 4.2.3.")
R['delta-factor']=dict(decision="approved",
domains="All of r rp a b q g real, no hypotheses; pure polynomial identity (no division).",
quantifiers="Universal; identity y P(x) - x P(y) = (x-y) B(x) with x=r^2, y=rp^2.",
assumptions="None. Intermediate lemma, problem field = parent id, id differs from problem, so it cannot promote the parent. "+EV,
conclusion="TRUE: sympy expand(lhs-rhs) == 0 (independent re-check). Correctly scoped as a helper for the horizon reduction.")
R['horizon-forward']=dict(decision="approved",
domains="rp a b q g m real; 0<rp; 2m given by CGKP (3.38); the literal largest-positive-root hypothesis (string-identical to the parent's hypothesis (6)). No Xi or sign conditions (none are needed).",
quantifiers="Universal; the hypothesis is the parent's forall r>0 clause verbatim; conclusion is CCLP eq. (8) numerator >= 0.",
assumptions="None. Intermediate (problem = parent id). "+EV,
conclusion="TRUE: Delta_r(r) = (r^2-rp^2) B(r^2)/(r^2 rp^2), B(rp^2) = numerator (sympy), and B(x) -> +infinity as x -> infinity (leading coefficient g^2 rp^2 >= 0, and slope rp^2 > 0 when g = 0), so B(rp^2)<0 forces a root x*>rp^2 and r=sqrt(x*)>rp violates the hypothesis. Numerically consistent (400/400 agreement test).")
R['horizon-converse']=dict(decision="approved",
domains="rp a b q g m real; 0<rp; 2m by CGKP (3.38); CCLP (8) numerator >= 0; then for all r>0 with Delta_r(r)=0, r<=rp. No Xi/sign conditions needed.",
quantifiers="Universal, inner forall r>0 identical in form to the parent's hypothesis (6).",
assumptions="None. Intermediate (problem = parent id). "+EV,
conclusion="TRUE: B(x)-B(y) = y(x-y)(1+g^2(x+2y+a^2+b^2)) (sympy), positive for x>y>0, so for r>rp, B(r^2)>B(rp^2)>=0 and Delta_r(r)>0. Numerically consistent (400/400).")
R['area-pos']=dict(decision="approved",
domains="rp a b q g real; 0<rp, a^2 g^2<1, b^2 g^2<1, CCLP (8) numerator >= 0; no sign condition on g or abq (lemma is more general than needed, fine).",
quantifiers="Universal.",
assumptions="None. Intermediate (problem = parent id). "+EV,
conclusion="0 < A with A string-identical in value to the parent's A (checked by evaluation). TRUE as far as checked: 20112 admissible adversarial samples (g of both signs, Xi -> 0, b tiny, |q| over 6 decades), 0 failures; the proof sketch (WLOG ab>0>=q, -q <= ab + rp^2 h, p^2 h^2 < (y+s)^2 using g^2 ab < 1) is sound on inspection.")
R['volume-pos']=dict(decision="approved",
domains="rp a b q g real; 0<rp, 0<g, a^2 g^2<1, b^2 g^2<1; any q, a, b.",
quantifiers="Universal.",
assumptions="None. Intermediate (problem = parent id). "+EV,
conclusion="0 < V, V evaluates identically to the parent's V. TRUE as far as checked: 60000 adversarial samples (Xi down to 1e-8, g in [0.01,10], |q|/rp^2 in [1e-4,1e2]) 0 failures; a=b=0 gives pi^2 rp^4/2; a=0 gives W = rp^2(rp^2+b^2)(3rp^2+b^2-2g^2b^2rp^2)+q^2b^2 > 0. Not independently proved by the reviewer (discriminant argument is the formalizer's).")
R['core-poly']=dict(decision="approved",
domains="Same as parent with hypothesis (6) replaced by CCLP (8) numerator >= 0 (equivalent given (3.38), by horizon-forward/converse); m eliminated.",
quantifiers="Universal over rp a b q g.",
assumptions="None. Intermediate (problem = parent id). Its F string is character-identical to the F hypothesis of clear-denominators. "+EV,
conclusion="0 <= F = W^3 - 27 rp^2 N^4 Xi_a^2 Xi_b^2. Identity (2V/pi^2)^3 - (A/(2pi^2))^4 = F/(27 Xi_a^6 Xi_b^6 rp^6) re-checked numerically (300 pts). NOTE: this lemma is EQUIVALENT to the parent (parent + horizon-converse + area/volume-pos give it back), i.e. it is the open conjecture itself; its truth is NOT established, only numerically supported (10320 admissible abq<0 samples, 0 failures, min R 1.0000000000024). Approved as a faithful, correctly scoped reformulation, not as a known-true fact; proving it does not promote the parent by itself.")
R['clear-denominators']=dict(decision="approved",
domains="rp a b q g real; 0<rp, Xi_a, Xi_b > 0, F >= 0 (F identical to core-poly's).",
quantifiers="Universal.",
assumptions="None. Intermediate (problem = parent id). "+EV,
conclusion="(A/(2pi^2))^4 <= (2V/pi^2)^3 with A, V the parent's (checked by evaluating the strings). TRUE: follows from the identity difference = F/(27 Xi_a^6 Xi_b^6 rp^6) (verified at 300 random points to 1e-38) and positivity of the denominator.")
R['rpow-reduction']=dict(decision="approved",
domains="A V real, 0<A, 0<V.",
quantifiers="Universal.",
assumptions="None. Intermediate (problem = parent id). "+EV,
conclusion="TRUE: with X = 4V/(2pi^2) = 2V/pi^2 > 0 and Y = A/(2pi^2) > 0, R = X^{1/4} Y^{-1/3} and R^12 = X^3/Y^4 >= 1, rpow on positive bases monotone. The conclusion expression is the same shape as the parent's (A, V abstracted).")
R['q0-sanity']=dict(decision="approved",
domains="rp a b g real; 0<rp, 0<g, Xi_a, Xi_b>0; q=0; no horizon condition (stronger than the Kerr-AdS5 statement, which is fine for a sanity lemma). Outside the parent's domain (abq<0 excludes q=0); not used to prove the parent.",
quantifiers="Universal.",
assumptions="None. Intermediate (problem = parent id). "+EV,
conclusion="0 <= F(q=0); the string equals core-poly's F with q=0 (checked by evaluation). TRUE as far as checked: 60000 adversarial samples including points with negative T-numerator, 0 failures (relative tolerance 1e-25). Not proved by the reviewer.")
for n,r in R.items():
    out=dict(fingerprint=fp(n), reviewer=REV, decision=r['decision'], domains=r['domains'], quantifiers=r['quantifiers'], assumptions=r['assumptions'], conclusion=r['conclusion'])
    json.dump(out, open(D+n+'.review.json','w'), indent=2, ensure_ascii=False); open(D+n+'.review.json','a').write('\n')
    print(n, out['fingerprint'][:12], out['decision'])
