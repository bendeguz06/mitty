# Formalization plan: sharp target kerr-newman-lyapunov-entropy-bound-sharp

Status: the intermediate targets below are PROPOSED at revision 1. None is reviewed or frozen. The frozen sharp
parent is `sharp.target.json`, fingerprint 98ba2b64c2b27114c5a2ae88ea790d149efb0cc5a5c461a2172ec4b7f1024d87.
Nothing in this file is verification evidence.

All files have `problem` = `kerr-newman-lyapunov-entropy-bound`, the import `Mathlib.Analysis.SpecialFunctions.Pow.Real`
and `assumptions: []`. The fingerprints were computed with `research fingerprint`. All 10 files ELABORATE through
`scratch/elaborate_targets.py`, with axioms [Classical.choice, Quot.sound, propext].

| file | id | role | fingerprint |
|---|---|---|---|
| sharp-identity.target.json | kn-lyap-sharp-identity | I3 x840, SOS-embedded (reflection) | a6b44322bfd25b7d18cb42404e16e67e0c1181c280aa11bb9b8aad71ce2bf182 |
| sharp-nonneg.target.json | kn-lyap-sharp-nonneg | RHS >= 0 (apply tree) | 503e7063ea926a893a9914c74f4ef7312df4becb2431fac9a2c6f5da65f4bde4 |
| sharp-poly.target.json | kn-lyap-sharp-poly | M >= 0 | c23e1ae17519d32b462bfdf4e17fec72f06894c8fae7ecb5a2f5577970a04ae6 |
| sharp-lambda-bound.target.json | kn-lyap-sharp-lambda-bound | 27(4m^2-2q^2)L <= 4 | 0a0067e7494b3db512d34b61ccd4f5b204087f9a9092b7394d13a26a205cfa8b |
| sharp-sqrt-id.target.json | kn-lyap-sharp-sqrt-id | identity (reflection) | 572ce1ccc31a39a58640f8350db7ce7d91a6dbb119cd64113b01edbf5c91414f |
| sharp-sqrt-bound.target.json | kn-lyap-sharp-sqrt-bound | 2m sqrt(D) <= 2m^2-q^2 | 7757372adbfad9d917a8b35c3daf99cd6afa0df0c12d8ce3887ce22deb7e9b8b |
| sharp-entropy-id.target.json | kn-lyap-sharp-entropy-id | identity (reflection) | f85f9624c31dd1c247811af1fb0054e9cbbe7a6bac30cfcd7d6ee722236a20e1 |
| sharp-entropy.target.json | kn-lyap-sharp-entropy | S/pi <= 4m^2-2q^2 | 0c7c9125914bfa455915143b65ba11046a5004869f5b7aa23af029c487e91edf |
| sharp-combine.target.json | kn-lyap-sharp-combine | sign split on L | b5d795b2625cca035daee144450faf07444180fee4d73e888d0461ca7066e709 |
| sharp-pi.target.json | kn-lyap-sharp-pi | cancel pi | e4c829f2b464f3b28eebc0fc26cd1af178090f761e37a6f4c6f933e2d26e201f |

The sharp parent also reuses `kn-lyap-lambda-rewrite`, which is unsolved and being proved by the other solver, and
`kn-lyap-horizon-ge-mass`, which is verified.

## Design

- **SOS embedding.** The identity is solverB's I3 multiplied by 840. It uses V3's corrected regroupings, and the
  two quadratics are written as integer sums of squares:
  40(40x^2-46mx+134m^2) = (40x-23m)^2 + 4831 m^2 and 84(84x^2-198mx+302m^2) = (84x-99m)^2 + 15567 m^2.
  With these forms there are no fractions, and sharp-nonneg is a pure add/mul/sq/pow_nonneg tree.
  `scratch/make_sharp_targets.py` generates the files and checks the identities by exact polynomial expansion.
- **Sign split.** The split on T is moved into sharp-combine, as a case split on the sign of L. sharp-lambda-bound
  only clears a positive denominator.
- **Output shapes.** sharp-lambda-bound uses exactly the expression that the lambda-rewrite RHS produces with r := r0.
  sharp-poly is stated in the post-`mul_div_assoc`/`div_le_iff` shape.

## Sharp parent skeleton (restricted language; `scratch/SharpChain.lean` compiles it with full-tactic stand-ins)

    intro m a q r0 hm h hr hring
    apply Eq.trans_le (lambda_rewrite m r0 q)
    apply sharp_pi
    exact add_pos_of_pos_of_nonneg (pow_pos (lt_of_lt_of_le hm (horizon_ge_mass m a q)) 2) (sq_nonneg a)
    apply sharp_combine _ _ (4 * m ^ 2 - 2 * q ^ 2)
    exact le_of_lt (add_pos_of_pos_of_nonneg (pow_pos (lt_of_lt_of_le hm (horizon_ge_mass m a q)) 2) (sq_nonneg a))
    exact sharp_entropy m a q hm h
    apply sharp_lambda_bound m r0 q hm
    exact le_of_lt (lt_of_le_of_lt (horizon_ge_mass m a q) hr)
    exact lt_of_le_of_lt (le_trans (le_add_of_nonneg_left (sq_nonneg a)) h) (lt_of_eq_of_lt (pow_two m) (mul_lt_mul_of_pos_left (lt_of_le_of_lt (horizon_ge_mass m a q) hr) hm))
    exact le_trans (le_add_of_nonneg_left (sq_nonneg a)) h

In the real run the lemma names become `Mitty_<FP:id>.result`. `scratch/SharpChain.lean` proves all 10 intermediates and
this skeleton with full tactics. It has `sorry` only in the lambda_rewrite stand-in, which is a parent-chain target.
This was checked with `cd mitty/environment && lake env lean ../../problems/kerr-newman-lyapunov-entropy-bound/lean/scratch/SharpChain.lean`.
