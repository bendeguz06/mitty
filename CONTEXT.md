# Mitty research handoff

## Focus

Standalone Lean formalization of the Kerr–de Sitter entropy bound and the unique heat-capacity pole, kerr-de-sitter-entropy-specific-heat-y4.

## State

Lean 4.24.0 checked the proposed Appendix C statement including the corner, the sharper intrinsic inequality with equality, separate coefficient optimality, the reduced temperature derivative and a unique simple fixed-J pole. Six theorem audits passed using only standard axioms. The user requested commit, push and website publication. No ledger promotion, workers or independent review. Kerr remains UNVERIFIED in the ledger. The closed-form temperature and physical domain are inputs. The metric derivation, K comparison and EMD result are outside this Lean proof. Journal comparison and novelty remain open.

## Evidence

examples/algebra/entropy/KerrEntropy.lean, check_kerr.py, README.md, kerr_poles.tex, kerr_poles.py, draft.tex and verify.py. Run .venv/bin/python -m examples.algebra.entropy.check_kerr. History 20261212T135758235872Z.md for prior art, 20261212T135409203719Z.md for sensitivity and 20261212T092007928796Z.md for the draft. Website /mitty/entropy-bounds/ on bendeguz06.github.io. Preserve the original candidate and the separate EMD work.

## Next action

Extend the Lean bridge back to the event-horizon coordinates in draft.tex Eq. (7), deriving the reduced temperature and allowed charge domain from the geometric formulas. Preserve the review candidate and keep target fidelity and paper reviews separate. Compare the journal text if an authorized copy becomes available.

## Latest report

[20261212T141441413430Z](history/20261212T141441413430Z.md)
