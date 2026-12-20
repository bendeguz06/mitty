VERDICT: HARD
T_ESTIMATE: 0.12
RESIDUAL_NARROWER: yes
INTENDED_READING: none — the literal statement (L_{n,m}) is the source's conjecture as written (Hägele 2611.00129, Introduction; OQP #40 right-hand inequality), and nothing in it falls to a trivial argument, so there is no sign of a misreading.

## Statement as read (verbatim, then your interpretation of every quantifier and definition)

Verbatim (statement.md, lines 10-13): "With A_{n,m}(A,B) := binom(n+m,m)^{-1} Tr S_{n+m,m}(A,B) [S_{p,m} = sum of all binom(p,m) words of length p with m letters B and p-m letters A] ... for Hermitian alpha, beta of any size d ... The lower bound, A_{n,m}(e^alpha, e^beta) >= Tr e^{n alpha + m beta} (L_{n,m}) is open as far as we know."

Interpretation:
- For all integers n, m >= 1, all d >= 1, and all Hermitian d x d alpha and beta: A_{n,m}(e^alpha, e^beta) >= Tr e^{n alpha + m beta}. Equivalently, for positive definite A and B: A_{n,m}(A,B) >= Tr exp(n log A + m log B).
- A_{n,m} is the uniform average of Tr(w) over all binom(n+m,m) words w. Equivalently (compute report, source Lemma 3) it is the average over the binom(n+m-1,m-1) weak compositions c of n into m parts of Tr(B A^{c_1} B A^{c_2} ... B A^{c_m}). It is real because each word appears together with its reversal, whose trace is the complex conjugate.
- A useful generating form (my rewriting, immediate): A_{n,m}(A,B) = binom(n+m-1,m-1)^{-1} [u^n] Tr((I - uA)^{-1} B)^m. In an eigenbasis of A this is A_{n,m} = sum_{i_1..i_m} hbar_n(a_{i_1},...,a_{i_m}) B_{i_1 i_2} ... B_{i_m i_1}, where hbar_n is the complete homogeneous symmetric polynomial h_n divided by its number of monomials.
- (L) is symmetric under (n, m, alpha, beta) -> (m, n, beta, alpha).

## Known results in the inputs (one line each, with where they appear)

- n = m = 1 is Golden–Thompson (lit_check "BEST KNOWN BOUNDS").
- (L_{n,m}) holds when min(n,m) <= 2, for any d (statement.md, Theorem 1(a); source 2611.00129, unrefereed and AI-written).
- (L_{n,m}) holds for d <= 2 and any n, m (Theorem 1(b)).
- (L_{n,m}) holds for d = 3 with n + m <= 7, i.e. (3,3), (4,3), (3,4) (Theorem 1(c)).
- (E_{n,m}): A_{n,m}(A,B) >= Tr(A^{n/m}B)^m implies (L_{n,m}) via ALT plus Lie–Trotter. (E) is proved for m <= 2 (any d), for d <= 2, and for d = 3, m = 3, n in {3,4} (statement.md, "Stronger sufficient statement").
- The upper bound A_{n,m} <= Tr(e^{n alpha} e^{m beta}) is false: Cha–Lee give a 3x3 counterexample at n = m = 5 (statement.md; lit_check).
- The pinching bound A_{n,m} >= Tr(A^n E_A(B)^m) is proved (Dinh et al.). It is a different inequality and does not imply (L) (statement.md, lit_check).
- Compute report, task 3 (evidence, not proof). It rests on the source's Prop 2 and Lemmas 5–6, re-read as n-independent, plus exact Bernstein certificates of P_n >= 0 for n = 3..10. On that basis (E_{n,3}), and hence (L_{n,3}) and (L_{3,n}), would hold for d = 3 and n <= 10.
- Compute report, tasks 1 and 2 (numerical evidence): no counterexample to (L) or (E) for (3,3) with d = 3..6, or for (5,3) and (4,4) with d = 3. The scale-free margin is rho_min ≈ 0.30 for (3,3) at every d tested, 0.139 for (5,3) and 0.108 for (4,4).
- Compute report, task 4: numerically, no degree-6 tracial SOHS certificate exists for (E_{3,3}) (residual 3.7e-4 against 1e-9 in the sanity run).

## Residual (exact open question you attacked; "empty" for ALREADY_SETTLED)

The residual is narrower than the original statement, so the orchestrator must re-scope.

Residual R: for all integers n, m >= 3 and all d >= 3, excluding the proved cases (d = 3, n + m <= 7), and for all Hermitian d x d alpha and beta:
binom(n+m,m)^{-1} Tr S_{n+m,m}(e^alpha, e^beta) >= Tr e^{n alpha + m beta}.

Sub-residuals:
- R1 (d = 3, m = 3 or n = 3, n >= 5). The compute report covers n <= 10 conditionally, as evidence. The only gap there is an independent check of the source's lemmas. For n >= 11 nothing is known.
- R2 (d = 3, min(n,m) >= 4). The smallest case is (4,4). No method is in hand: m = 4 needs 4-cycle kernels.
- R3 (d >= 4, min(n,m) >= 3). The smallest case is (3,3) at d = 4. The sufficient pure trace-polynomial form is (E_{3,3}): Tr A^3B^3 + 2 Re Tr A^2BAB^2 >= 3 Tr(AB)^3 for PSD A, B of any size (derivation below).

I attacked R3 through (E_{3,3}), which would settle (L_{3,3}) in every dimension. I also looked for a uniform argument for all (n, m, d).

## Argument / sketch (complete for TRIVIAL; crux and plan for TRACTABLE; best attempt for HARD)

**1. Kernel form of (E_{n,3}).** Write a_i for the eigenvalues of A and T_{ijk} = B_{ij} B_{jk} B_{ki}. Then
A_{n,3} - Tr(A^{n/3}B)^3 = sum_{ijk} K_n(a_i,a_j,a_k) T_{ijk}, with K_n(x,y,z) = hbar_n(x,y,z) - (xyz)^{n/3}.

- K_n >= 0 pointwise (AM-GM over monomials), and K_n(a,a,a) = 0.
- Splitting by index pattern gives
  (E_{n,3}) ⟺ 3 sum_{i≠k} K_n(a_i,a_i,a_k) B_ii |B_ik|^2 + sum_{i,j,k distinct} K_n(a_i,a_j,a_k) T_{ijk} >= 0.
- The first sum is >= 0 term by term. Only the "triangle" terms, which carry the phase of B, can be negative.
- For d = 2 there are no triangles, which recovers Theorem 1(b) for m = 3.
- For d = 3 there is one triangle, which is Hägele's pairing setting.
- For d >= 4, each edge {i,k} lies in d - 2 triangles. Splitting the pair terms among triangles costs a factor 1/(d - 2), so the d = 3 argument does not transfer.

**2. Exact reduction of (E_{3,3}) to one word inequality (all d).** Put Q = Tr A^3B^3, R = Re Tr A^2BAB^2 and P = Tr(AB)^3. The ten compositions of 3 into 3 parts give A_{3,3} = (3Q + 6R + P)/10. So:

(E_{3,3}) ⟺ Q + 2R >= 3P ⟺ (Q - P) + 2(R - P) >= 0.

- Q >= P is Lieb–Thirring/ALT.
- So R >= P, i.e. Re Tr(A^2BAB^2) >= Tr(ABABAB), would suffice. This is the "per-composition" version of (E) for the composition (2,1,0).
- The kernel of R - P is (1/6)[x(y-z)^2 + y(z-x)^2 + z(x-y)^2]. It has no triangle-free certificate.
- Commutator identity (checked by expansion): with C = [A,B], Tr(A C B C*) = Q + P - 2R >= 0.
- Hence (E_{3,3}) ⟺ 3 Tr(A C B C*) + 12 (R - P) >= 0. The standard commutator certificate bounds R from above, which is the wrong direction.
- Hermitian squares W = A^{1/2}(alpha AB + beta BA)B^{1/2} give only [[Q,R],[R,P]] ⪰ 0, i.e. |R| <= sqrt(QP). The resulting bound Q - 2 sqrt(QP) - 3P >= 0 needs Q >= 9P, so it fails.
- This matches compute task 4: the low-degree tracial SOHS class cannot see the needed lower bound on R.

**3. A certificate class beyond tracial SOHS (the plan I would push).** Suppose a function M(x,y,z) satisfies:
- (i) M(x,y,z) + M(y,z,x) + M(z,x,y) = 3 K_n(x,y,z);
- (ii) for every y > 0, the kernel (x,z) -> M(x,y,z) is positive semidefinite on (0,∞).

Then sum_{ijk} K_n T_{ijk} = sum_j sum_{i,k} M(a_i,a_j,a_k) B_ki B_ij B_jk. For fixed j, set v_i = B_ij. The inner sum is a Hermitian form in v with matrix M_j ∘ B^T, and M_j ∘ B^T ⪰ 0 by the Schur product theorem. So the inner sum is >= 0, and (E_{n,3}) holds in every dimension.

Properties of this class:
- (ii) together with M(y,y,y) = 0 forces M(y,y,z) = 0. Then (i) fixes the diagonal M(x,y,x) = 3 K_n(x,x,y).
- Example: M = rho(y)(phi(x) - phi(y))(phi(z) - phi(y)) gives Tr(rho(A)[phi(A),B] B [phi(A),B]*) >= 0. For n = 3, rho(y) = y and phi(x) = x is the commutator identity above.
- With fractional exponents (x = X^3), parametrize M = y^n sum_{p,r} G_pr (x/y)^{alpha_p} (z/y)^{alpha_r}, with G ⪰ 0 and G·1 = 0. Then (i) is a finite linear system, and the search is a finite SDP.
- Known-true inequalities that are not Schur-certified can be added as extra multipliers, e.g. lambda (Q - P) with lambda >= 0 from ALT.
- Integer exponents essentially reproduce tracial SOHS, which compute showed infeasible at degree 6. Fractional exponents, i.e. fractional powers of A, and the ALT multiplier make the class strictly larger.

Crux (for the partial result (L_{3,3}) in all d): does (i)+(ii), allowing the extra ALT term, admit a solution for K_3? A yes gives a dimension-free proof. A clean no, from the dual, says the inequality needs non-Schur information about B.

**4. A natural general route is blocked.** Lie–Trotter monotonicity fails. Let f_{n,m}(k) = A_{kn,km}(e^{alpha/k}, e^{beta/k}). Then f(k) -> Tr e^{n alpha + m beta} as k -> ∞, and (L) for all (n,m) is the statement f_{n,m}(k) >= f_{n,m}(∞) for all k. The natural strategy is to prove that f is monotone, e.g. f(1) >= f(k). That is false. Take Cha–Lee's 3x3 pair (A,B) with A_{5,5}(A,B) > Tr A^5B^5, and set alpha = 5 log A, beta = 5 log B. Then f_{1,1}(1) = Tr A^5B^5 < A_{5,5}(A,B) = f_{1,1}(5). So any proof of (L) must compare finite resolution with the limit directly. It cannot pass through intermediate resolutions.

**5. Why no uniform argument appears.**
- (L) and (E) are tight on the whole commuting variety.
- The scale-free margin shrinks with n + m (0.30, 0.14, 0.11).
- The sibling upper bound is false at (5,5) in d = 3.
- All known d = 3 proofs are case-by-case exact certificates, and m = 4 brings 4-cycle phase terms with no pairing lemma.

I found no plan that covers all (n, m, d). The whole residual is HARD.

## Trivial parts (sub-questions settled in this pass, each with its argument; or "none")

None of the residual is settled. These by-products are reductions and obstructions, not new cases:
- **Exact reduction (all d):** (E_{3,3}) ⟺ Q + 2R >= 3P, with Q, R, P as above. Argument: count the compositions of 3 into 3 parts, 3 of type (3,0,0), 6 of type (2,1,0) and 1 of type (1,1,1), and use reversal symmetry to take real parts. Sufficient: R >= P.
- **Identity:** Q + P - 2R = Tr(A [A,B] B [A,B]*) >= 0. Argument: expand Tr(ACBC) with C = AB - BA. It gives Tr A^2B^2AB - Q - P + Tr A^2BAB^2 = 2R - Q - P, and Tr(ACBC*) = -Tr(ACBC).
- **Monotonicity fails:** k -> A_{k,k}(e^{alpha/k}, e^{beta/k}) is not monotone (argument in section 4, from Cha–Lee).
- **Schur-product criterion:** (i)+(ii) imply (E_{n,3}) for all d (argument in section 3).

For the record, the m = 2 case re-derives in one line. c -> Tr(B A^c B A^{n-c}) = sum |B_ij|^2 a_i^c a_j^{n-c} is symmetric and convex in c, so the average over c is >= Tr(BA^{n/2})^2 >= Tr e^{n alpha + 2 beta}. This is Theorem 1(a), already known, and not a probe result.

## Why trivial / where it gets hard

- The pair terms are positive term by term. The difficulty is entirely in the cycle terms B_{i1 i2} ... B_{im i1} over distinct indices, which carry phase.
- In d = 3 there is a single triangle, and an exact two-variable certificate works for m = 3.
- In d >= 4 the triangles share edges, so a dimension-free mechanism is needed. Tracial SOHS of degree 6 is already ruled out numerically. The commutator certificates point the wrong way (they bound R above). Simple Cauchy–Schwarz loses a factor of d - 2.
- For m >= 4, even at d = 3, longer cycles appear. The source has no pairing lemma for them.
- The margin shrinks with n + m, so certificates get tighter. For R1 at n = 10, the minimum Bernstein coefficient is 5e-5.
- There is no all-n mechanism, and the natural Lie–Trotter monotonicity is false.

## Suggested solver strategies (3–5, genuinely different)

1. **Schur-kernel certificate for (E_{3,3}) in all d (R3, cleanest partial target).** Solve the finite SDP of section 3: fractional exponents alpha_p in (1/3)Z ∩ [0,3], G ⪰ 0, G·1 = 0, plus a lambda(Q - P) ALT term, possibly with several M-families. Rationalize the solution to an exact certificate. A positive outcome proves (L_{3,3}) for all d. Try the same for general n with K_n, using the substitution x = X^3.
2. **Word inequality R >= P.** First test it numerically (see below). If it holds, attack Re Tr A^2BAB^2 >= Tr(AB)^3 directly: log-majorization or ALT-type interpolation, or complex interpolation in the composition c along (1,1,1) -> (2,1,0). If it fails, the full Q + 2R >= 3P is needed and the Q - P slack must be used.
3. **Edge-splitting with optimal weights (R3 at d = 4).** Distribute each pair term K(a_i,a_i,a_k) B_ii |B_ik|^2 among the two triangles containing {i,k}, with weights depending on the eigenvalues (not the uniform 1/2). Then reduce to a strengthened d = 3 inequality with pair terms partly scaled down, and check whether Hägele's Delta/P_n machinery has slack for this. The frustrated example B = I - (J - I)/(d - 1) shows roughly a factor-2 slack in d = 3, which is suggestive but not a proof.
4. **(L_{4,4}) at d = 3 (R2) via the kernel form for m = 4.** Write A_{4,4} - Tr(AB)^4 = sum K_4(a_i,a_j,a_k,a_l) B_ij B_jk B_kl B_li, with K_4 = hbar_4 - (product)^1. Classify index patterns in d = 3 (pair terms, triangle-with-a-repeat terms, 4-cycles i j i k). Reduce to a polynomial inequality in the eigenvalue ratios and the B-phase, then Bernstein-certify as the compute report did for P_n.
5. **Route avoiding (E).** Prove (L) directly by interpolation between A_{n,m} and Tr e^{n alpha + m beta}, e.g. a multivariate Golden–Thompson average (Sutter–Berta–Tomamichel style) over the Dirichlet-weighted continuous compositions. Use the representation hbar_n = E_{s ~ Unif(simplex)} (s·a)^n (Hermite–Genocchi) to write A_{n,m} as an average over s, and compare termwise with Tr exp of a sum. This is speculative but structurally different.

## Suggested computations (small cases, counterexample searches, lemma tests)

- **Test R >= P,** i.e. Re Tr(A^2BAB^2) >= Tr(ABABAB) for PSD A, B, with d = 3..6, real and complex, using the same hunt modes as compute (including scale-free rho). This decides whether strategy 2 is viable.
- **Run the Schur-kernel SDP (strategy 1) for K_3,** with fractional exponents of denominator 1, 2, 3 and 6, with and without the ALT multiplier. Report the dual if infeasible. Repeat for K_4 and K_5 (m = 3).
- **Edge-splitting test at d = 4:** minimize the single-triangle inequality with pair terms scaled by w in [1/2, 1] over 3x3 data. If the minimum stays >= 0 at w = 1/2, (E_{3,3}) at d = 4 follows by summation. Also try eigenvalue-dependent w.
- **Independently re-verify the source's d = 3 certificates and Lemmas 5–6** (the lit_check note). This turns R1 (n <= 10) from evidence into a candidate proof. Then extend P_n Bernstein checks beyond n = 10 to locate where single-box certificates first fail.
- **For (4,4) at d = 3:** a targeted hunt of the 4-cycle-only part (B with zero diagonal contribution), to see whether (E_{4,4}) is far from tight in the worst phase configuration. The compute margin is 0.108.
