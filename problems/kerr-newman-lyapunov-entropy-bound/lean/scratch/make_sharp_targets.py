import json,sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from sharp_poly_check import check
D=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../'
base=json.load(open(D+'sharp.target.json'))
lit=base['literature']
PRE="Intermediate lemma for the SHARP target kerr-newman-lyapunov-entropy-bound-sharp (not a claim of the source; route of attempts/solverB.md, verified 3/3 in verification.md). "
def X(s,x): return s.replace('X',x)
x='(r - m)'
den='(m * r - Q) * (r ^ 2 + m * r + 2 * (m * r - Q)) ^ 2'
N='(r - m) ^ 2 * (4 * (m * r - Q) - m * r)'
B='(4 * m ^ 2 - 2 * Q)'
lhs=f'840 * m ^ 3 * (4 * ({den}) - 27 * {B} * ({N}))'
def rhsx(x,rr):
    M0=f'{x} * (640 * m ^ 4 + 160 * {x} ^ 4 + m * {x} * ((40 * {x} - 23 * m) ^ 2 + 4831 * m ^ 2))'
    M1=f'{rr} * ({x} - 2 * m) ^ 2 * ({x} ^ 2 + 14 * m * {x} + 4 * m ^ 2)'
    W=f'{x} * (12096 * m ^ 4 + 672 * {x} ^ 4 + m * {x} * ((84 * {x} - 99 * m) ^ 2 + 15567 * m ^ 2))'
    return f'21 * Q ^ 2 * ({M0}) + 3360 * (m ^ 2 - Q) ^ 2 * ({M1}) + 10 * (m ^ 2 - Q) * Q * ({W}) + 13440 * m ^ 3 * (m ^ 2 - Q) * Q ^ 2'
rhs_id=rhsx(x,'((r - m) + m)')
assert check(lhs,rhs_id)[0]
rhs_nn=rhsx('x','(x + m)')
Lq='(r - m) ^ 2 * (4 * (m * r - q ^ 2) - m * r) / ((m * r - q ^ 2) * (r ^ 2 + m * r + 2 * (m * r - q ^ 2)) ^ 2)'
T={
'identity':("Polynomial identity (solverB identity I3, scaled by 840 and with the quadratics 40x^2-46mx+134m^2 and 84x^2-198mx+302m^2 written as sums of squares: 40(40x^2-46mx+134m^2) = (40x-23m)^2+4831m^2, 84(84x^2-198mx+302m^2) = (84x-99m)^2+15567m^2), x = r - m written literally, Q a free real standing for q^2. LHS: 840 m^3 (4 P D^2 - 27 (4m^2-2Q) U T) with P = mr-Q, D = r^2+mr+2(mr-Q), U = (r-m)^2, T = 4(mr-Q)-mr. RHS: 21 Q^2 M0' + 3360 (m^2-Q)^2 M1 + 10 (m^2-Q) Q W' + 13440 m^3 (m^2-Q) Q^2 with M1 = r (x-2m)^2 (x^2+14mx+4m^2). Unconditional; checked by exact polynomial expansion.",
  f'∀ m r Q : ℝ, {lhs} = {rhs_id}'),
'nonneg':("Each summand of the RHS of kn-lyap-sharp-identity is nonnegative when m > 0, x >= 0 and 0 <= Q <= m^2 (x stands for r - m, (x + m) for r). Pure add_nonneg/mul_nonneg/sq_nonneg/pow_nonneg tree.",
  f'∀ m x Q : ℝ, 0 < m → 0 ≤ x → 0 ≤ Q → Q ≤ m ^ 2 → 0 ≤ {rhs_nn}'),
'poly':("Key polynomial inequality M >= 0 (solverB Step 3): 27 (4m^2-2q^2) U T <= 4 P D^2 for m > 0, r >= m, q^2 <= m^2, with t = m r - q^2 written out as in the output of kn-lyap-lambda-rewrite. Follows from kn-lyap-sharp-identity (Q := q^2), kn-lyap-sharp-nonneg (x := r - m, Q := q^2) and 840 m^3 > 0.",
  '∀ m r q : ℝ, 0 < m → m ≤ r → q ^ 2 ≤ m ^ 2 → 27 * (4 * m ^ 2 - 2 * q ^ 2) * ((r - m) ^ 2 * (4 * (m * r - q ^ 2) - m * r)) ≤ 4 * ((m * r - q ^ 2) * (r ^ 2 + m * r + 2 * (m * r - q ^ 2)) ^ 2)'),
'lambda-bound':("solverB Step 4 core: 27 (4m^2-2q^2) lambda^2 <= 4, where lambda^2 is in the rewritten form produced by kn-lyap-lambda-rewrite (r = r0). The hypothesis q^2 < m r makes the denominator positive (the parent derives it from r0 > r_+ >= m >= |q|). From kn-lyap-sharp-poly by clearing the positive denominator; no sign split on T needed here.",
  f'∀ m r q : ℝ, 0 < m → m ≤ r → q ^ 2 < m * r → q ^ 2 ≤ m ^ 2 → 27 * (4 * m ^ 2 - 2 * q ^ 2) * ({Lq}) ≤ 4'),
'sqrt-id':("Polynomial identity used for 2 m sqrt(m^2-a^2-q^2) <= 2m^2 - q^2: (2m^2-q^2)^2 - (2m)^2 (m^2-a^2-q^2) = (q^2)^2 + (2ma)^2. Unconditional.",
  '∀ m a q : ℝ, (2 * m ^ 2 - q ^ 2) ^ 2 - (2 * m) ^ 2 * (m ^ 2 - a ^ 2 - q ^ 2) = (q ^ 2) ^ 2 + (2 * m * a) ^ 2'),
'sqrt-bound':("solverB Step 2 core: 2 m sqrt(m^2-a^2-q^2) <= 2m^2 - q^2 for m > 0 and a^2+q^2 <= m^2 (RHS >= m^2 >= 0; squares compared via kn-lyap-sharp-sqrt-id and Real.sq_sqrt).",
  '∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → 2 * m * Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2) ≤ 2 * m ^ 2 - q ^ 2'),
'entropy-id':("Polynomial identity for the entropy step (solverB Step 1): with w a free real standing for sqrt(m^2-a^2-q^2), (m+w)^2 + a^2 - (4m^2-2q^2) = 2m(w-m) + q^2 + (w^2 - (m^2-a^2-q^2)). Unconditional.",
  '∀ m a q w : ℝ, (m + w) ^ 2 + a ^ 2 - (4 * m ^ 2 - 2 * q ^ 2) = 2 * m * (w - m) + q ^ 2 + (w ^ 2 - (m ^ 2 - a ^ 2 - q ^ 2))'),
'entropy':("solverB Steps 1-2: S/pi = r_+^2 + a^2 <= 4m^2 - 2q^2, with r_+ = m + sqrt(m^2-a^2-q^2) written literally as in the sharp target. From kn-lyap-sharp-entropy-id (w := sqrt), Real.sq_sqrt and kn-lyap-sharp-sqrt-bound.",
  '∀ m a q : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → (m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2 ≤ 4 * m ^ 2 - 2 * q ^ 2'),
'combine':("solverB Step 4 sign split on T, abstracted: for reals L (lambda^2), S (= S/pi) and B (= 4m^2-2q^2), 0 <= S, S <= B and 27 B L <= 4 imply 27 S L <= 4 (if L < 0 then 27 S L <= 0; if L >= 0 then 27 S L <= 27 B L). Case split via le_total 0 L.",
  '∀ L S B : ℝ, 0 ≤ S → S ≤ B → 27 * B * L ≤ 4 → 27 * S * L ≤ 4'),
'pi':("Cancel pi: for S > 0, 27 S L <= 4 implies L <= 4 pi / (27 (pi S)), the RHS shape of the sharp target (Real.pi > 0).",
  '∀ L S : ℝ, 0 < S → 27 * S * L ≤ 4 → L ≤ 4 * Real.pi / (27 * (Real.pi * S))'),
}
for k,(o,s) in T.items():
    rec={'id':'kn-lyap-sharp-'+k,'problem':'kerr-newman-lyapunov-entropy-bound','revision':1,'original':PRE+o,'literature':lit,'statement':s,'imports':base['imports'],'assumptions':[]}
    json.dump(rec,open(D+'sharp-'+k+'.target.json','w'),ensure_ascii=False,indent=2); open(D+'sharp-'+k+'.target.json','a').write('\n')
# sanity-check the other identities
for k in ['sqrt-id','entropy-id']:
    s=T[k][1].split(',',1)[1]; l,r=s.split(' = '); print(k,check(l,r)[0])
