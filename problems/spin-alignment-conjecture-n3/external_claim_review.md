# External claim review: n1stal/conjecture-lab, research/spin-alignment.md, item 2

Reviewer: verifier (heavy tier), 2026-12-10. This is an adversarial review of a third-party, unrefereed, AI-assisted argument.
Source fetched from https://raw.githubusercontent.com/n1stal/conjecture-lab/main/research/spin-alignment.md (16960 bytes, "Updated 3 December 2026").
Numerics: `compute/item2_step_check.py` (numpy only).

## VERDICT: CORRECT for n = 3 (confidence: moderately high, about 85%)

I set out to find the error and did not find one. Every step of item 2 checks out when restricted to n <= 3 sites, together with the item-1 lemma it uses. The write-up is terse. It is a sketch, not a paper. But each terse step can be filled in by standard arguments, and I did fill them in (see below). An independent numerical implementation of the exact procedure (site A, then B, then C) confirms every inequality and identity in the chain. It ends exactly at H0.

## Statement fidelity: MATCHES (in fact proves something stronger)

- Target: 2202.08380 (91)-(92) at n = 3. Qubit Q = diag(s, 1-s) with s <= 1/2. Weights x_M >= 0 over all subsets M, including the empty set. Mixed omega_M. Minimise the von Neumann entropy. Aligned omega_M = |1><1|^{⊗|M|} is optimal. Qudit version (95)-(96) with any Upsilon.
- Claim: det(tI+H) >= det(tI+H0) for all t > 0. Here H uses arbitrary pure psi_I, H0 is the top-eigenvector-aligned mixture, Q is any qudit density matrix, and the weights are arbitrary. Mixed omega_M reduce to pure ones because log det(tI + ·) and S are concave and H is affine in each omega_M. The concavity argument works jointly over all M.
- Reduction to entropy (step 1). For eigenvalues lambda >= 0, int_0^T log(1+lambda/t) dt = (T+lambda)log(T+lambda) - T log T - lambda log lambda. Summing over the spectrum of H and of H0 gives int_0^T [log det(tI+H) - log det(tI+H0)] dt = S(H) - S(H0) + O(1/T). This uses the same dimension d^n and Tr H = Tr H0 = 1. The leftover term is sum (lambda^2 - lambda0^2)/(2T) + ... -> 0. The integrand is integrable at 0, so S(H) >= S(H0). The step is correct.
- Caveat on presentation, not on mathematics: the file's headline status is "open". The n <= 3 consequence is one sentence inside item 2. The file says it is "not a solution of the conjecture", which refers to general n. The author makes no priority claim.

## Step-by-step check

(2) Whitening by I⊗D. Fix site A. Let B = rest-of-system part of the erased-at-A terms, so they contribute Q⊗B. Let P = the retained-at-A terms that factor as a_i a_i^* ⊗ B_i. Let K_E = the terms that are entangled across A | rest. Put C = tI + Q⊗B + sum_P a_i a_i^*⊗B_i and D = tI + lambda_max B + sum_P B_i. Then C <= I⊗D, because Q <= lambda_max I and a_i a_i^* <= I. Next, det(C+K_E) = det C · det(I + K^{1/2}C^{-1}K^{1/2}). Since C^{-1} >= (I⊗D)^{-1}, this is >= det C · det(I + K_E'), with K_E' = (I⊗D^{-1/2})K_E(I⊗D^{-1/2}). The step is correct. D does not depend on the entangled variables, and I⊗D^{-1/2} is the identity on A. These are the two facts used later.

(3) Item 1, product terms. Write C = C0 + K with C0 = tI + Q⊗B and D0 = tI + lambda_max B. Write K' = sum a_i a_i^* ⊗ B_i' and B_i' = sum_k b_ik b_ik^*. The Gram of {a_i⊗b_ik} equals G0 ∘ R, where G0 is the Gram of {b_ik} (the Gram of Tr_A K') and R_{(ik),(jl)} = <a_i,a_j>. R is PSD with unit diagonal. So X ↦ X∘R is positive, unital and trace-preserving, and Ando's theorem gives lambda(G0∘R) ≺ lambda(G0). Schur-concavity of sum log(1+x) then gives det(I+K') >= det(I+Tr_A K'). Finally, det C0 · det(I + D0^{-1/2}(sum B_i)D0^{-1/2}) = prod_{q≠q_max} det(tI+qB) · det(tI + q_max B + sum B_i) = det(C_aligned), using block-diagonalisation in Q's eigenbasis with P0 the top eigenvector. The step is correct.

(4) Extreme-point step. Write psi_j = sum_a e_a ⊗ phi_{j,a}, with phi_{j,a} in R_j (the retained rest of branch j). Each entry of the Gram of K_E' is sum_a of a fixed sesquilinear form in (phi_{j,a}, phi_{j',a}). The whitening is trivial on A, so the Gram is L(X), where X = sum_a v_a v_a^*, v_a = ⊕_j phi_{j,a}, and L is a fixed positive linear map. The feasible set {X >= 0 : Tr X_jj = 1, j = 1..m} contains the actual X. It is convex. It is compact, since Tr X = m. The function X ↦ log det(I+L(X)) is concave and continuous, so its minimum is attained at an extreme point. Let an extreme point have the form X = V Y V^* with Y > 0 of size r×r. Hermitian perturbations Z of Y form a real space of dimension r^2, and the constraints are m real-linear equations. If r^2 > m, a nonzero Z exists and X is not extreme. Hence r^2 <= m.
- Constraint count: at n = 3, the branches that retain A and can be entangled across A are {AB}, {AC} and {ABC}. So m <= 3. The singleton {A} is always product, and the branches without A are erased terms. With m <= 3 we get r = 1.
- Rank 1 means X = vv^*, v = ⊕u_j, |u_j| = 1. This is exactly the Gram of psi_j = alpha⊗u_j. Then det(I + alpha alpha^* ⊗ M) = det(I+M) with M = D^{-1/2}(sum_j mu_j u_j u_j^*⊗Q^{rest})D^{-1/2}, and det(C_aligned)·det(I+M) = det(tI + H^{(A)}), where H^{(A)} has e0 at A in every A-retaining branch. Note that the rank-1 X only has to be a feasible point; it need not be realisable with rank <= d_A, so restricting X to rank <= d_A causes no problem.
- Strictly, the argument needs real dimension r^2 (complex Hermitian), not r(r+1)/2. That is legitimate because the psi are complex. (In the real-symmetric setting r = 2 would be allowed at m = 3. Nothing here forces that setting.)
- The minimiser u* depends on t. This is harmless: the chain is run separately for each fixed t, and the fully aligned end point H0 does not depend on t.
- The step is correct.

(5) Iteration A → B → C. After step A, every A-retaining branch has the form e0_A⊗(·). At B, branch {ABC} = e0_A⊗chi_BC is restricted to R' = span(e0_A)⊗C. The actual state lies in B⊗R'. The convex-set argument runs unchanged on the smaller space ⊕R_j' (L restricted is still positive linear, and the rank bound is the same), so the minimiser keeps e0_A. Branch {AB} = e0_A⊗u_B is a product at B, and item 1 sends it to e0_A⊗e0_B, keeping beta = e0_A. Branch {AC} is an erased term at B and is untouched. At C, every C-retaining branch is a product at C (R' is at most 1-dimensional on the processed sites, or the branch is {C} or {BC} → e0_B⊗u_C), so item 1 finishes the job. The final state is H0 exactly. At each step m <= 3 (it is in fact <= 2 at B and 0 at C). The step is correct.

## Numerical confirmation (independent implementation, numpy)

`compute/item2_step_check.py d trials seed` builds random n = 3 instances. All 8 subsets get Dirichlet weights. Pure psi_I are random complex. Q is random diagonal, and every fourth trial uses Q = I/d. The values t ∈ {1e-3, 1e-2, 0.1, 1} are used. The script runs the A, B, C procedure, finding the rank-1 minimiser by random-restart local search, and checks the following:
- whitening + item 1: log det(tI+H_k) - [log det C_al + log det(I+K_E')] >= 0. Minimum over all runs: +2e-7 (qutrits), +3e-6 (qubits).
- extreme-point step: log det(I+K_E') - min_rank1 >= 0. Minimum: +4.8e-4 (qubits, 12 trials), +1.3e-3 (qutrits, 3 trials).
- factorisation: log det C_al + min = log det(tI+H_{k+1}) holds to 7e-15.
- final configuration equals H0 to 2e-16, and det(tI+H) > det(tI+H0) at every tested t.
(While writing the script I fixed two bugs of my own: the product factor was taken from the wrong SVD side, and singleton terms were omitted from D. After the fixes, every check passed.) This is supporting evidence only. The proof is the argument above.

## Issues found

1. Item 2 text, "their Gram determinant is det(I+L(X)) ... X ... the Gram of all site-coordinate components". The wording is imprecise: X is sum_a v_a v_a^*, not a Gram matrix, and L is never written down. The step is fillable as above. MINOR.
2. Item 2, "support-preserving Hermitian perturbations give r^2 <= m". This is the complex Barvinok-Pataki bound, stated without proof. It is correct as shown above, and it relies on complex amplitudes being allowed. MINOR.
3. Item 2, the restriction to preserve sites where the state factors. This is stated in one sentence. For n = 3 it is needed only for branch {ABC} at step B, and it is valid. For general n with at most 3 entangled branches per site, the restricted space ⊗(e0 on processed sites) is enough. I did not audit the general-n claim beyond n = 3. MINOR, and outside the target.
4. Item 1 cites "unital trace-preserving positive map ⇒ majorization" without a reference. This is Ando's theorem (also elementary for Schur multipliers by correlation matrices). MINOR.
5. Presentation: the n = 3 consequence is not flagged in the file's status line, which says "open". This is not a mathematical issue, but it means the author may not regard it as a headline result. MINOR, but relevant to the ledger.

No FATAL issue and no GAP of substance was found.

## Counterexample

None. Searching numerically along the argument's own steps (above) and in the earlier lit-check hill-climbing (3 qubits and 3 qutrits) found no violation.

## Honest ledger verdict

The n = 3 entropy version (and its qudit generalisation (95)-(96)) is claimed publicly, dated 2026-12-03, by n1stal/conjecture-lab item 2. This independent adversarial review finds the argument correct. Recommended status: ALREADY_SOLVED (citation: n1stal/conjecture-lab research/spin-alignment.md item 2, unrefereed and AI-assisted, verified by this lab's review), with an explicit note that the source is unrefereed and not Lean-checked. If policy forbids ALREADY_SOLVED on an unrefereed source, use AMBIGUOUS-leaning-solved, not OPEN. In either case the lab must not claim novelty for an n = 3 proof by this route. The natural open frontier is n = 4, where a site can lie in up to 7 entangled branches, r^2 <= m no longer forces rank 1, and the author states that the abstract rank-removal fails for 4 or more blocks.

Limitations: the arXiv source could not be refetched (arxiv.org is not resolvable in this session), so statement fidelity relies on the scout/lit-check transcription of (89)-(96). I found no error, but my confidence is below 95% because the argument is new, short and unrefereed, and because the rank-1 minimiser in the numerics comes from local search.
