# Mitty research handoff

## Focus

Assess two candidate analytic proofs for Kai-Peng Lu and H. Lü, *Black Hole Entropy Bounded by the Specific Heat*, arXiv:2507.17812, Phys. Rev. D 112, 084030 (2025), DOI 10.1103/3hqz-45z5. The goal is one credible research note if the mathematics and novelty justify it.

## State

Both problems remain CANDIDATE. The reductions pass exact polynomial checks. The argument for Appendix B uses weighted AM–GM to bound Z3. Appendix C uses a radical comparison and a Bernstein certificate for Y4. The arXiv Appendix C plot is numerical evidence. A preliminary search found no later proof, but novelty is unresolved. No independent reviews have been completed. Do not spend another solver call on these reductions.

## Evidence

- `examples/algebra/README.md` and the matching JSON files contain the arguments and polynomial encodings.
- `emd-black-hole-entropy-bound-z3` and `kerr-de-sitter-entropy-specific-heat-y4` are the two ledger slugs.
- Use `mitty resume SLUG --mode local` for each. Read the corresponding `.mitty/local/SLUG/report.md` as needed.
- [Preprint](https://arxiv.org/pdf/2507.17812) and [journal version](https://doi.org/10.1103/3hqz-45z5).

## Next action

Compare Appendices B and C against the original TeX and journal version, including Eq. (93), signs, parameter domains, derivatives, equality and limiting cases. Independently rederive how each sign implies the physical bound. Search forward citations and equivalent formulations for both results. Log sources, queries and coverage gaps. If both survive, investigate sharp residual bounds and prepare a local draft. Request permission before independent model reviews.

## Latest report

[Initial research record](history/initial-research.md)
