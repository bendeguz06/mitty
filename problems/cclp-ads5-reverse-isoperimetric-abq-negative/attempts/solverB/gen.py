"""Generate restricted-step-language proof of cclp-rii-core-poly from the AM-GM certificate.
Every reflection identity is first checked by exact polynomial expansion (ktools.padd == {})."""
import json, os, sys
from ktools import parse, real, render, rarray, topoly, padd, identity_steps, E
HERE=os.path.dirname(os.path.abspath(__file__))
tgt=json.load(open(os.path.join(HERE,"..","..","lean","core-poly.target.json")))
body=tgt["statement"].split("→")[-1].strip(); assert body.startswith("0 ≤ ")
Ft=parse(body[4:].strip())
assert Ft[0]=="sub"
Wt=Ft[1][1]; Yt=Ft[2]           # W^3 - Y
assert Ft[1][0]=="pow" and Ft[1][2]==3
# Y = 27*rp^2*N^4*A^2*B^2  (left assoc mul)
Nt=Yt[1][1][2][1]; At=Yt[1][2][1]; Bt=Yt[2][1]
print("N =",real(Nt)); print("A =",real(At)); print("B =",real(Bt))
Pt=parse("rp^2+a^2"); Qt=parse("rp^2+b^2")
Dt=("mul",Pt,Qt)
assert Nt==("add",Dt,parse("a*b*q")), Nt
def M(*xs):
    e=xs[0]
    for x in xs[1:]: e=("mul",e,x)
    return e
def pw(e,k): return ("pow",e,k)
def num(k): return ("num",k)
s1=M(Bt,pw(Nt,2),Pt); s2=M(At,pw(Nt,2),Qt); s3=M(pw(("var","rp"),2),pw(Dt,2),("mul",At,Bt))
Pi=M(s1,s2,s3); Pi27=("mul",num(27),Pi)
S=("add",("add",s1,s2),s3)
# r = q^2*rp^2*((a^2-b^2)^2 + b^2*P*A + a^2*Q*B)
rt=M(M(pw(("var","q"),2),pw(("var","rp"),2)),("add",("add",pw(parse("a^2-b^2"),2),M(parse("b^2"),Pt,At)),M(parse("a^2"),Qt,Bt)))
D3=pw(Dt,3)
# ---- exact checks
assert padd(topoly(M(D3,Yt)),topoly(Pi27),-1)=={}
assert padd(topoly(("sub",M(Dt,Wt),S)),topoly(rt),-1)=={}
u,v,w=("var","u"),("var","v"),("var","w")
def schur(u,v,w):
    Su=("add",("add",u,v),w)
    t1=M(Su,("add",pw(("sub",("sub",M(num(2),u),v),w),2),M(num(3),pw(("sub",v,w),2))))
    t2=M(num(12),("add",("add",M(u,pw(("sub",v,w),2)),M(v,pw(("sub",w,u),2))),M(w,pw(("sub",u,v),2))))
    return ("add",t1,t2)
Lsch=M(num(4),("sub",pw(("add",("add",u,v),w),3),M(num(27),M(u,v,w))))
assert padd(topoly(Lsch),topoly(schur(u,v,w)),-1)=={}
print("exact identity checks passed")
R=real
HP=f"(add_pos_of_pos_of_nonneg (pow_pos hrp 2) (sq_nonneg a))"
HQ=f"(add_pos_of_pos_of_nonneg (pow_pos hrp 2) (sq_nonneg b))"
HA="(Iff.mpr sub_pos ha)"; HB="(Iff.mpr sub_pos hb)"
steps=["intro rp a b q g hrp hg ha hb habq hT",
 f"apply Iff.mp (mul_nonneg_iff_of_pos_left (pow_pos (mul_pos {HP} {HQ}) 3))",
 f"apply Eq.mpr (congrArg (LE.le 0) (mul_sub {R(D3)} {R(pw(Wt,3))} {R(Yt)}))",
 "apply Iff.mpr sub_nonneg"]
# IDY with atoms rp,N,A,B,P,Q
atoms=["rp","N","A","B","P","Q"]; lv={"rp":"rp","N":R(Nt),"A":R(At),"B":R(Bt),"P":R(Pt),"Q":R(Qt)}
ctx=rarray([lv[x] for x in atoms]); idx={x:i for i,x in enumerate(atoms)}
vP,vQ,vN,vA,vB,vr=[("var",x) for x in "P Q N A B rp".split()]
vD=("mul",vP,vQ)
Ya=M(num(27),pw(vr,2),pw(vN,4),pw(vA,2),pw(vB,2))
s1a=M(vB,pw(vN,2),vP); s2a=M(vA,pw(vN,2),vQ); s3a=M(pw(vr,2),pw(vD,2),("mul",vA,vB))
Pia=("mul",num(27),M(s1a,s2a,s3a))
assert padd(topoly(M(pw(vD,3),Ya)),topoly(Pia),-1)=={}
idy=f"(Eq.trans (Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {ctx} {render(M(pw(vD,3),Ya),idx)} {render(Pia,idx)} (Eq.refl true)) (Eq.refl {R(Pi27)}))"
steps.append(f"apply le_of_eq_of_le {idy}")
steps.append(f"apply le_of_eq_of_le' (mul_pow {R(Dt)} {R(Wt)} 3)")
steps.append("apply le_trans")
steps.append("apply Iff.mp sub_nonneg")
steps.append("apply Iff.mp (mul_nonneg_iff_of_pos_left four_pos)")
# Schur with atoms s1,s2,s3
ctxs=rarray([R(s1),R(s2),R(s3)]); idxs={"u":0,"v":1,"w":2}
steps.append(f"apply Eq.mpr (congrArg (LE.le 0) (Lean.Grind.CommRing.Expr.eq_of_toPoly_eq {ctxs} {render(Lsch,idxs)} {render(schur(u,v,w),idxs)} (Eq.refl true)))")
Hs1=f"(mul_nonneg (mul_nonneg (le_of_lt {HB}) (sq_nonneg {R(Nt)})) (le_of_lt {HP}))"
Hs2=f"(mul_nonneg (mul_nonneg (le_of_lt {HA}) (sq_nonneg {R(Nt)})) (le_of_lt {HQ}))"
Hs3=f"(mul_nonneg (mul_nonneg (sq_nonneg rp) (sq_nonneg {R(Dt)})) (mul_nonneg (le_of_lt {HA}) (le_of_lt {HB})))"
steps+=["apply add_nonneg","apply mul_nonneg","apply add_nonneg","apply add_nonneg",
 f"exact {Hs1}",f"exact {Hs2}",f"exact {Hs3}",
 "apply add_nonneg","apply sq_nonneg","apply mul_nonneg","exact zero_le_three","apply sq_nonneg",
 "apply mul_nonneg","exact (le_of_lt (Nat.ofNat_pos))",
 "apply add_nonneg","apply add_nonneg",
 "apply mul_nonneg",f"exact {Hs1}","apply sq_nonneg",
 "apply mul_nonneg",f"exact {Hs2}","apply sq_nonneg",
 "apply mul_nonneg",f"exact {Hs3}","apply sq_nonneg"]
# second le_trans goal: S^3 <= (D W)^3
steps.append("apply Iff.mpr (Odd.pow_le_pow (Iff.mpr Nat.odd_iff (Eq.refl 1)))")
steps.append("apply Iff.mp sub_nonneg")
HR=(f"(mul_nonneg (mul_nonneg (sq_nonneg q) (sq_nonneg rp)) (add_nonneg (add_nonneg (sq_nonneg {R(parse('a^2-b^2'))}) "
    f"(mul_nonneg (mul_nonneg (sq_nonneg b) (le_of_lt {HP})) (le_of_lt {HA}))) (mul_nonneg (mul_nonneg (sq_nonneg a) (le_of_lt {HQ})) (le_of_lt {HB}))))")
steps.append(f"apply le_of_le_of_eq {HR}")
steps+=identity_steps(rt,("sub",M(Dt,Wt),S),["rp","a","b","q","g"])
for i,s in enumerate(steps):
    if len(s)>2048: print("TOO LONG step",i,len(s))
print("nsteps",len(steps), "maxlen",max(map(len,steps)))
json.dump(steps,open(os.path.join(HERE,"core-poly.steps.json"),"w"),indent=1)
