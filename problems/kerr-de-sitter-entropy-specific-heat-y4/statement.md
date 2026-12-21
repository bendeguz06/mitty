# kerr-de-sitter-entropy-specific-heat-y4

Source: Kai-Peng Lu, H. Lu, 'Black Hole Entropy Bounded by the Specific Heat', 2025, https://arxiv.org/abs/2507.17812

[Lu-Lu 2025, Appendix C, 'The sign of Y_3 of the Kerr-dS black hole'] With \(0\le x\le 1\), \(0<y<1\) (parametrizing Kerr-dS by \(a=\frac{r_+ \sqrt{(1-3 g^2 r_+^2)(1-t)}}{\sqrt{1+g^2 r_+^2}}\), \(\sqrt{1-t}=x\), \(1-3g^2r_+^2=1-y^2\), \(r_+=\frac{y}{\sqrt3 g}\)),
$$Y_3 = -\frac{y^5}{9 \sqrt{3} g^5 (y^2+3)^{7/2}} \bigg[ 2 (y^2+3) \Big(3 x^2 (1-y^2)+y^2+3\Big)^2 \sqrt{-2 x^2 y^4+2 (x^2+1) y^2+6} + \sqrt{3 x^2 (1-y^2)+y^2+3} \Big(3 x^6 y^2 (y^2-3) (y^2-1)^3-3 x^4 (y^2-1)^2 (2 y^6-7 y^4-30 y^2+27) + x^2 (y^2+3)^2 (3 y^6-26 y^4+41 y^2-18)+(y^2+1) (y^2+3)^3\Big) \bigg].$$
"The sign of \(Y_3\) depends on the large bracket term in the above expression, which we call it \(Y_4\). The analytical proof of the sign of \(Y_4\) is also rather complicated. Therefore, we simply draw the numerical picture of \(Y_4\) in the region \(0\le x \le 1,\ 0<y<1\), and we find that \(Y_4\ge 0\) in the whole region. At the point \(x=1, y=0\), \(Y_4=0\)." (Y_4 >= 0 establishes the conjectured upper entropy bound S <= alpha T^{-1} C_Q^{3/2}-type bound (eq. (19)) for general Kerr-dS.)

## Known results

(Added by the novelty re-check of 2026-12-21; see `novelty_global.md`. The original statement above is unchanged.)

- **Original Appendix C sign (Y4≥0, i.e. B≤1 for Kerr-dS):** elementary corollary of Lu–Lü arXiv:2507.17812v1 eqs. (43)–(46), (58)–(59) (earlier recheck `workers/recheck.json`; agreed with on this narrow point).
- **Fixed-J heat capacity of Kerr-dS:** formula and sign regions in Anninos–Anous, arXiv:1002.1717 (JHEP 08 (2010) 131), §3 and App. A.
- **Refined static bound R=1−B−(3/2)τ≥0:** proposed for asymptotically flat static black holes by Lu–Lü–Yang, arXiv:2610.35264v1 (2026-10-26), eq. (1.7). Its Conclusion lists rotating configurations as open, and it does not treat Λ>0.
- **Flat Kerr (g=0) slice:** the exact curve B+(3/2)τ=H(√2τ)/√2 for flat Kerr is derived (unrefereed; self-reported Lean 4 proof, standard axioms) in WSGMReallyAi/lean-small-problems, commit 7e538a9 (2026-12-20), `notes/rotating-heat.md`, `LeanSmallProblems/BlackHoles/RotatingHeat.lean`. The u=0 case of B+(3/2)τ+(3/8)τ²≤1, including optimal 3/2 and 3/8, follows from it by one-variable algebra. That repo does not treat Λ.
- **Cold (T=0) slice:** Mariani–Toldo, arXiv:2505.02674v1 eqs. (3.5)–(3.7), give S=S0+2T/M_gap at fixed J, so U=M_gap/2. This yields B_cold=(1−6h−3h²)/((1+h)√(1+3h)) with u=2h/(1+3h), hence B_cold=1−(17/4)u+O(u²). The τ=0 case of the global inequality follows by one-variable algebra (checked numerically on 0<h<1/3, 2026-12-21).
- **Global coupled estimate B+(3/2)τ+(3/8)τ²+(17/4)u≤1 on g>0, T>0:** no prior statement found as of 2026-12-21 (APS full text, INSPIRE and Google Scholar not accessible; confidence med).
