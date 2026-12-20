# Initial research record

Two candidate derivations from the [local physics queue](../discovery/arxiv_physics_gr.json) share [the same paper](https://arxiv.org/abs/2507.17812). The [working notes](../examples/algebra/README.md) contain both calculations. Local checks used exact arithmetic and preserved CANDIDATE status.

- For the EMD expression, normalization by a positive power and a weighted AM–GM upper estimate with a negative multiplier produce a polynomial lower bound. Expansion and nonnegativity passed. Verify the reduction and admissible coupling range.
- For Kerr–de Sitter, comparison of two radicands leaves a polynomial of bidegree (3,5). The unnormalized Bernstein expansion has 23 positive coefficients and one zero. Direct reconstruction matched. The arXiv version, Appendix C, Eq. (93) and Fig. 2, uses a numerical plot. Verify all physical assumptions and the published text.
- The preliminary literature search covered the paper title and combinations of Kerr–de Sitter, specific heat, Y4, analytic proof and Bernstein. It did not establish novelty. Full forward-citation and source checks remain open for both claims.

The separate Kerr photon-ring calculation depends on a potentially consequential sign in the definition of surface gravity. It is outside the two-appendix project. CCLP has an existing informal paper and unfinished local Lean artifacts. Preserve those files.
