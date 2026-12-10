# Reviewer checks (independent of gen_targets.py / check_identities.py):
# (1) translate each target's Lean statement body into python by string substitution and evaluate
#     it against independently written formulas (catches paren / precedence errors in the JSON);
# (2) sympy identities (delta-factor, clear-denominators, horizon converse difference, q0 F);
# (3) witness for the parent hypotheses with abq<0, incl. literal largest-root check via cubic roots;
# (4) random adversarial sampling of area-pos, volume-pos, horizon-forward/converse, q0-sanity, core-poly.
import json, re, random, sys
import mpmath as mp, sympy as sp
mp.mp.dps = 40
D = 'problems/cclp-ads5-reverse-isoperimetric-abq-negative/lean/'
T = {n: json.load(open(D+n+'.target.json')) for n in ['parent','delta-factor','horizon-forward','horizon-converse','area-pos','volume-pos','core-poly','clear-denominators','rpow-reduction','q0-sanity']}
for n,t in T.items():
    assert t['problem']=='cclp-ads5-reverse-isoperimetric-abq-negative', n
    print(n, 'id', t['id'], 'problem ok', 'assumptions', t['assumptions'], 'imports', t['imports'])
def py(s):
    s = s.replace('Real.pi','pi').replace('(1:ℝ)','mpf(1)').replace('^','**')
    return s
pi = mp.pi; mpf = mp.mpf
# independent formulas
def N_(rp,a,b,q,g): return (rp**2+a**2)*(rp**2+b**2)+a*b*q
def A_(rp,a,b,q,g): return 2*pi**2*N_(rp,a,b,q,g)/((1-a**2*g**2)*(1-b**2*g**2)*rp)
def V_(rp,a,b,q,g):
    Xa,Xb=1-a**2*g**2,1-b**2*g**2
    W=((rp**2+a**2)*(rp**2+b**2)*(3*rp**2+(a**2+b**2)*(1-2*g**2*rp**2)+a**2*b**2*g**2*(g**2*rp**2-2))
       -2*a*b*q*(-2*rp**2+(a**2+b**2)*(g**2*rp**2-1)+2*a**2*b**2*g**2)+q**2*(a**2+b**2-2*a**2*b**2*g**2))
    return pi**2*W/(6*Xa**2*Xb**2*rp**2), W
def Tn(rp,a,b,q,g): return rp**4*(1+g**2*(2*rp**2+a**2+b**2))-(a*b+q)**2
def R_(rp,a,b,q,g):
    V=V_(rp,a,b,q,g)[0]; A=A_(rp,a,b,q,g)
    return (4*V/(2*pi**2))**(mpf(1)/4)*(2*pi**2/A)**(mpf(1)/3)
# split parent statement: conclusion after last "→ 1 ≤ "
ps = T['parent']['statement']
concl = ps.split('→ 1 ≤ ',1)[1]
cp = T['core-poly']['statement'].rsplit('→ 0 ≤ ',1)[1]
cd_h = T['clear-denominators']['statement'].split('→ 0 ≤ ',1)[1].split(' → ((2 * Real.pi')[0]
print('core-poly F string == clear-denominators F string:', cp.strip()==cd_h.strip()[:len(cp.strip())] and cd_h.strip()==cp.strip())
cdc = T['clear-denominators']['statement'].split(' → ((2 * Real.pi',1)[1]
cdc = '((2 * Real.pi'+cdc
apos = T['area-pos']['statement'].rsplit('→ 0 < ',1)[1]
vpos = T['volume-pos']['statement'].rsplit('→ 0 < ',1)[1]
q0 = T['q0-sanity']['statement'].rsplit('→ 0 ≤ ',1)[1]
random.seed(7)
mx=0
for i in range(300):
    g=mpf(random.uniform(0.05,3)); rp=mpf(random.uniform(0.1,3)); a=mpf(random.uniform(-.99,.99))/g; b=mpf(random.uniform(-.99,.99))/g; q=mpf(random.uniform(-4,4))*rp**2
    env=dict(rp=rp,a=a,b=b,q=q,g=g,pi=pi,mpf=mpf)
    V,W=V_(rp,a,b,q,g); A=A_(rp,a,b,q,g); Nn=N_(rp,a,b,q,g); Xa,Xb=1-a**2*g**2,1-b**2*g**2
    F = W**3-27*rp**2*Nn**4*Xa**2*Xb**2
    if V>0 and A>0:
        mx=max(mx,abs(eval(py(concl),env)-R_(rp,a,b,q,g)))
    mx=max(mx,abs(eval(py(cp),env)-F)/(1+abs(F)))
    lhs_cd=eval(py(cdc.split(' ≤ ')[0]),env); rhs_cd=eval(py(cdc.split(' ≤ ')[1]),env)
    mx=max(mx,abs(lhs_cd-(A/(2*pi**2))**4)/(1+abs(lhs_cd)), abs(rhs_cd-(2*V/pi**2)**3)/(1+abs(rhs_cd)))
    mx=max(mx,abs(eval(py(apos),env)-A)/(1+abs(A)), abs(eval(py(vpos),env)-V)/(1+abs(V)))
    # identity F/(27 Xi^6 rp^6)
    mx=max(mx, abs((2*V/pi**2)**3-(A/(2*pi**2))**4 - F/(27*Xa**6*Xb**6*rp**6))/(1+abs(F/(27*Xa**6*Xb**6*rp**6))))
    env['q']=0; F0=(V_(rp,a,b,0,g)[1])**3-27*rp**2*N_(rp,a,b,0,g)**4*Xa**2*Xb**2
    mx=max(mx,abs(eval(py(q0),env)-F0)/(1+abs(F0)))
print('max discrepancy of Lean-string expressions vs independent formulas:', mp.nstr(mx,5))

# sympy identities
r,rp,a,b,q,g,m=sp.symbols('r rp a b q g m',real=True)
lhs=rp**2*((r**2+a**2)*(r**2+b**2)*(1+g**2*r**2)+q**2+2*a*b*q)-r**2*((rp**2+a**2)*(rp**2+b**2)*(1+g**2*rp**2)+q**2+2*a*b*q)
rhs=(r**2-rp**2)*(g**2*r**2*rp**2*(r**2+rp**2+a**2+b**2)+r**2*rp**2-(a*b+q)**2)
print('delta-factor identity:', sp.expand(lhs-rhs)==0)
B=lambda x,y: g**2*x*y*(x+y+a**2+b**2)+x*y-(a*b+q)**2
x,y=sp.symbols('x y')
print('B(x)-B(y) = y(x-y)(1+g^2(x+2y+s)):', sp.expand(B(x,y)-B(y,y)-y*(x-y)*(1+g**2*(x+2*y+a**2+b**2)))==0)
print('B(rp^2,rp^2) = T-numerator:', sp.expand(B(rp**2,rp**2)-(rp**4*(1+g**2*(2*rp**2+a**2+b**2))-(a*b+q)**2))==0)

# witness + literal largest-root check
def roots_pos(rp,a,b,q,g):
    m=((rp**2+a**2)*(rp**2+b**2)*(1+g**2*rp**2)+q**2+2*a*b*q)/(2*rp**2)
    X=sp.Symbol('X')
    poly=sp.Poly(sp.expand((X+a**2)*(X+b**2)*(1+g**2*X)+q**2+2*a*b*q-2*m*X),X)
    return [sp.sqrt(rt) for rt in sp.Poly(poly).nroots(n=30) if rt.is_real and rt>0]
W1=dict(rp=sp.Integer(1),a=sp.Rational(1,2),b=sp.Rational(1,3),q=sp.Rational(-1,5),g=sp.Integer(1))
print('witness', W1, 'pos roots r of Delta_r:', roots_pos(**W1), 'Tnum', Tn(*[mpf(sp.N(W1[k],40)) for k in ['rp','a','b','q','g']]))
wv=[mpf(sp.N(W1[k],40)) for k in ['rp','a','b','q','g']]
print(' abq',W1['a']*W1['b']*W1['q'],'A',A_(*wv),'V',V_(*wv)[0],'R',R_(*wv), 'Lean-string conclusion', eval(py(concl),dict(zip(['rp','a','b','q','g'],wv),pi=pi,mpf=mpf)))
# A point with Tnum<0 (excluded by hyp 6): show larger root exists
W2=dict(rp=sp.Integer(1),a=sp.Rational(9,10),b=sp.Rational(9,10),q=sp.Rational(-3,1),g=sp.Rational(1,2))
print('excluded pt', W2, 'pos roots', roots_pos(**W2), 'Tnum', Tn(*[mpf(sp.N(W2[k],40)) for k in ['rp','a','b','q','g']]))

# random adversarial sampling of lemma truth
random.seed(11)
cnt=dict(area=0,vol=0,hf=0,q0=0,core=0); bad=dict(area=0,vol=0,hf=0,q0=0,core=0); minR=mpf(10); argmin=None
def samp():
    g=mpf(10)**random.uniform(-2,1)*random.choice([1,-1])
    rp=mpf(10)**random.uniform(-2,1)
    u=random.choice([random.uniform(-1,1), random.choice([1,-1])*(1-10**random.uniform(-8,-1))])
    v=random.choice([random.uniform(-1,1), random.choice([1,-1])*(1-10**random.uniform(-8,-1)), 10**random.uniform(-6,-1)])
    a=mpf(u)/abs(g); b=mpf(v)/abs(g)
    q=mpf(random.choice([1,-1]))*mpf(10)**random.uniform(-4,2)*rp**2
    return rp,a,b,q,g
for i in range(60000):
    rp,a,b,q,g=samp(); Xa,Xb=1-a**2*g**2,1-b**2*g**2
    if Xa<=0 or Xb<=0: continue
    V,W=V_(rp,a,b,q,abs(g)); cnt['vol']+=1
    if not V>0: bad['vol']+=1; print('VOL FAIL',rp,a,b,q,g)
    Nn=N_(rp,a,b,0,g); F0=V_(rp,a,b,0,abs(g))[1]**3-27*rp**2*Nn**4*Xa**2*Xb**2; cnt['q0']+=1
    if F0< -mpf(10)**-25*abs(V_(rp,a,b,0,abs(g))[1])**3: bad['q0']+=1; print('Q0 FAIL',rp,a,b,g,F0)
    tn=Tn(rp,a,b,q,g)
    if tn>=0:
        cnt['area']+=1
        if not N_(rp,a,b,q,g)>0: bad['area']+=1; print('AREA FAIL',rp,a,b,q,g)
        if a*b*q<0:
            cnt['core']+=1; Nn=N_(rp,a,b,q,g); F=W**3-27*rp**2*Nn**4*Xa**2*Xb**2
            Rv=R_(rp,a,b,q,abs(g))
            if Rv<minR: minR=Rv; argmin=(rp,a,b,q,g)
            if F<0: bad['core']+=1; print('CORE FAIL',rp,a,b,q,g,F)
print('counts',cnt,'failures',bad,'min R on parent domain sample',mp.nstr(minR,15),[mp.nstr(t,6) for t in argmin])
# horizon-forward/converse: compare 'largest root' predicate with Tnum>=0
agree=0; tot=0
random.seed(5)
for i in range(400):
    rp=sp.Rational(random.randint(1,30),10); a=sp.Rational(random.randint(-30,30),10); b=sp.Rational(random.randint(-30,30),10); q=sp.Rational(random.randint(-80,80),10); gg=sp.Rational(random.randint(-20,20),10)
    rts=roots_pos(rp,a,b,q,gg)
    largest = all(r0<=rp+sp.Rational(1,10**20) for r0 in rts)
    tn=Tn(*[mpf(sp.N(t,40)) for t in (rp,a,b,q,gg)])
    tot+=1; agree+= (largest == (tn>=0))
    if largest != (tn>=0): print('DISAGREE', rp,a,b,q,gg,rts,tn)
print('largest-root <=> Tnum>=0 agreement', agree,'/',tot)
