# Attempt: parent assembly (solver D, round 1)

## Summary (3 lines)
- **What was attempted.** I assembled the parent target kerr-newman-polar-view-size-inequalities (fp bd4ee9cf...) from 5 verified premises: kn-size-x, kn-size-y, kn-size-z, kn-size-ph-ge-2m and kn-size-ph-le-3m. The proof is the 6-step skeleton from lean/scratch/skeleton_steps.json.
- **What was proved.** `research verify` accepted the proof with status "verified locally" and axioms [Classical.choice, Quot.sound, propext]. The export to lean/verified succeeded, with 21 modules in the closure.
- **Verdict.** FULL PROOF CLAIMED. The kernel accepted the parent target's own proof.

## Statement as attacked (verbatim)
∀ m a q r : ℝ, 0 < m → a ^ 2 + q ^ 2 ≤ m ^ 2 → r ^ 3 - 3 * m * r ^ 2 + (a ^ 2 + 2 * q ^ 2) * r + a ^ 2 * m = 0 → (∀ s : ℝ, s ^ 3 - 3 * m * s ^ 2 + (a ^ 2 + 2 * q ^ 2) * s + a ^ 2 * m = 0 → s ≤ r) → 3 * Real.sqrt 3 * m / Real.sqrt ((6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m) / (r - m)) ≥ 1 ∧ Real.sqrt ((6 * m * r ^ 2 - 4 * q ^ 2 * r - 2 * a ^ 2 * m) / (r - m)) / (Real.sqrt 3 * Real.sqrt (r ^ 2 + a ^ 2)) ≥ 1 ∧ 2 * Real.sqrt (r ^ 2 + a ^ 2) / (3 * Real.sqrt ((m + Real.sqrt (m ^ 2 - a ^ 2 - q ^ 2)) ^ 2 + a ^ 2)) ≥ 1

This is the statement in the context goal, and it is identical to lean/parent.target.json.

## Argument
1. **Get the context.** I first used solverA/query_search.py to find a query that offers all 5 needed premises; it chose `2m 2q 3m 5 claim`. I then ran `research context kerr-newman-polar-view-size-inequalities bd4ee9cf... --query "2m 2q 3m 5 claim" --limit 16`. All 5 needed premises were offered. The offer id is 9324065223761ae451f764286bad7323f8e72a3ed77f4943e8846e7f8da4a493.
2. **Check the premise statements.** The premise statements in the context match how the skeleton uses them:
   - x, y and z take (m a q r, hm, hdom, 2m≤r, r≤3m, hp).
   - ph-ge-2m takes (m a q r, hm, hdom, hp, hmax).
   - ph-le-3m takes (m a q r, hm, 2m≤r, hp).
3. **The steps** are rendered by attempts/solverD/build.py:
   - `intro m a q r hm hdom hp hmax`
   - `constructor`
   - `exact X m a q r hm hdom (G m a q r hm hdom hp hmax) (L m a q r hm (G m a q r hm hdom hp hmax) hp) hp`
   - `constructor`
   - the same `exact` with Y
   - the same `exact` with Z

   Here X, Y, Z, G and L stand for `Mitty_<fp>.result` of kn-size-x, kn-size-y, kn-size-z, kn-size-ph-ge-2m and kn-size-ph-le-3m.
4. **Verify.** `research verify` returned rc 0 with status "verified locally".

## What was actually proved
The parent target, fingerprint bd4ee9cf0b362aed27e26c8873a4de0257a2fdc9fb9a304ed21a37ba33c0f883, is verified locally. Details:
- **Axioms:** Classical.choice, Quot.sound, propext.
- **Toolchain:** leanprover/lean4:v4.24.0, manifest sha b8815989...
- **Used premises:**
  - b423d838... (kn-size-x)
  - 55636b0d... (kn-size-y)
  - fbced863... (kn-size-z)
  - ffc95d22... (kn-size-ph-ge-2m)
  - f43d8b29... (kn-size-ph-le-3m)
- **used_offers** also lists 174693f9... (kn-size-x-poly). That is a transitive dependency of kn-size-x which happened to be in the offer.
- **Export:** `research export bd4ee9cf... problems/kerr-newman-polar-view-size-inequalities/lean/verified` succeeded. It wrote 21 Mitty_/Target_ module pairs, covering the parent and its closure.

## What blocks the rest
Nothing blocks the parent. The existence companion (kerr-newman-polar-photon-root-exists) is separate and was not attempted here. I did not touch the ledger or any target files.

## Useful lemmas
None new.

## Computational evidence
- attempts/solverD/parent.context.json: the context receipt.
- attempts/solverD/parent.candidate.json
- attempts/solverD/parent.verify.json: the evidence. parent.verify.stderr was empty.
- attempts/solverD/build.py
