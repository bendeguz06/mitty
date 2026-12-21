# Verification report (fidelity review)

Inputs read: `scripts/statement_view.py kerr-de-sitter-global-entropy-estimate --original` (original statement) and `problems/kerr-de-sitter-global-entropy-estimate/writeup.tex` (draft). No other files in `problems/`, `examples/`, `history/` or attempts were read. In particular I did **not** read `examples/algebra/entropy/verify.py`, which the draft cites for its exact checks. I re-derived the checks myself in scratch scripts that live outside the repository.

Sources fetched from arxiv.org and read as text (pdftotext):
- Lu–Lü, arXiv:2507.17812v1: eqs. (2)–(4), (19), (54)–(59) and the paragraph between them.
- Dolan–Kastor–Kubizňák–Mann–Traschen, arXiv:1301.5926v2: eqs. (5.7)–(5.19).

Not fetched or checked: Lu–Lü–Yang arXiv:2610.35264 (eq. (1.7)), Mariani–Toldo arXiv:2505.02674, Anninos–Anous arXiv:1002.1717 and the GitHub note. These appear only in the draft's "Relation to earlier work" and are not part of the theorem.

## Statement fidelity: MATCHES

I compared the theorem statement with the original phrase by phrase.

| Item | Original | Draft | Match |
|---|---|---|---|
| Dimension, Λ | 4D, Λ = 3g² ≥ 0 | same | yes |
| r | r = r₊ > 0 | same | yes |
| a | "rotation parameter a" (no sign given) | a ≥ 0 | yes. S, T and U depend only on a², and a → −a sends J → −J, so (∂T/∂S)\_J is unchanged. The draft never says this (Issue 1). |
| Ξ | 1 + a²g² | X = Ξ = 1 + zh = 1 + a²g² | yes |
| Δ | (r²+a²)(1−g²r²) − 2mr | same | yes |
| S | π(r²+a²)/Ξ | πr²V/X | yes (SymPy: difference 0) |
| T | [1 − a²/r² − (3+a²/r²)g²r²]/(4πr(1+a²/r²)) | [1−z−(3+z)h]/(4πrV) | yes (SymPy: difference 0) |
| J | ma/Ξ², DKKMT (5.16) | ma/X² = Ma, M = m/Ξ², DKKMT (5.16) | yes |
| U | (∂T/∂S)\_{J,g} | same | yes |
| α | 1/(2√(2π)) | same | yes |
| B, τ, u | S^{3/2}U/α, √S T/α, g²S/π | same | yes |
| Domain | event-horizon branch, T > 0, plus the T = 0 boundary at positive area by continuity | same wording. The proof works on {n > 0}, i.e. T > 0, shows that this set is exactly the event-horizon branch for g > 0, and extends to the whole closed boundary n = 0 by continuity | yes |
| Inequality | B + (3/2)τ + (3/8)τ² + (17/4)u ≤ 1 | identical | yes |
| Equality | only at extremal flat Kerr (g = 0, T = 0) | identical | yes |
| Optimality | each coefficient optimal with the other two fixed, even with tests restricted to g > 0, T > 0 | identical, and both test paths have u > 0 and n > 0 | yes |

The theorem in the draft is word for word the original claim. The proof proves that claim, not a special case: it covers g = 0 (u = 0) and a = 0 through the same identity.

**Interpretation note.** In the draft's coordinates the zero-temperature set n = 0 is exactly Δ′(r₊) = 0. That set contains both the extremal degeneration (r₋ = r₊) and the Nariai-type degeneration (r₊ = r_c). The draft proves the bound on all of n = 0, so it is enough under either reading of "its zero-temperature boundary". This reading should be recorded in the statement's Interpretation section.

### Source agreement

- **Lu–Lü (3)–(4), (19):** U ≡ (∂T/∂S)\_{Qᵢ}, the upper bound U ≤ αS^{−3/2}, and α = 1/(2√(2π)) for rotating black holes. So B ≤ 1 is exactly Y₂ ≤ 0, as the draft says.
- **Lu–Lü (55), (58):** the dS case replaces g² by −g² in (55). That gives Ξ = 1 + a²g² and Δ = (r²+a²)(1−g²r²) − 2mr. Eq. (58) gives T = r₊(1 − a²g² − a²r₊⁻² − 3g²r₊²)/(4π(a²+r₊²)) and S = π(r₊²+a²)/(1+a²g²). Both agree with the draft and with the original. SymPy also confirms T = Δ′(r₊)/(4π(r₊²+a²)), the standard Hawking temperature, and the draft's Δ′(r) = 4πr²VT.
- **J in Lu–Lü:** the text after (56) prints "M = m/Ξ² and J = Ma/Ξ²", which would mean J = ma/Ξ⁴. I recomputed their Kerr-AdS Y₁ (eq. (57)) both ways. With J = ma/Ξ² I get (1−a²g²)/(8π²r(a²+r²)³)·[a⁶g²(g²r²+1) + 2a⁴(3g⁴r⁴+7g²r²+1) + 3a²r²(3g⁴r⁴+9g²r²+2) + 6g²r⁶]. Its brackets match the legible fragments of (57). J = ma/Ξ⁴ gives a different polynomial. So Lu–Lü in fact use J = ma/Ξ² = Ma, and the printed "J = Ma/Ξ²" is a typo. The draft's convention is therefore consistent with both sources.
- **DKKMT (5.15)–(5.19):** M = m/Ξ², J = am/Ξ² (5.16), Ξ = 1 + a²g² (5.10), S_h = π(r_h²+a²)/Ξ (5.18), and T_h (5.19) at ẑ = 0. All agree.
- **Event-horizon branch:** Lu–Lü (after (58)) say r₊ is the outer event horizon and must not be so large that it becomes the cosmological horizon. The draft's root-count argument picks out the same branch: the inner root has Δ′ < 0, the event root Δ′ > 0 (equivalent to T > 0), and the cosmological root Δ′ < 0.

## Issues found

1. **Setting, "a ≥ 0" (MINOR).** The original allows any sign of a. The restriction loses nothing because a → −a, J → −J leaves S, T and U unchanged, but the draft does not say so.
2. **Proof, "Domain and horizon branch", Descartes sign pattern (−,0,+,−,+) (MINOR).** The "+" coefficient of ρ² is 1 − a²g² = 1 − zh. That it is positive needs zh < 1, which holds on the domain because z ≤ (1−3h)/(1+h) and h ≤ 1/3. The draft does not state this.
3. **Setting, attribution of (data) (MINOR, citation precision).** The draft says that Lu–Lü (55) and (58) "give" m, J, S and T. Those equations contain no J. In Lu–Lü the J formula appears only in the AdS paragraph and is misprinted there (see above). The draft does separately cite DKKMT (5.16) for J, which is correct. The cleaner wording is to attribute J to DKKMT only.
4. **"Exact checks" paragraph (MINOR).** This paragraph points to a script outside the problem directory, which I was not allowed to read. I replaced it with independent SymPy checks:
   - (data) agrees with the original definitions.
   - Δ′(r) = 4πr²VT.
   - τ = n/(2x) and (intrinsic) hold. Numerically, from the full (r,a)-Jacobian U, residuals are about 1e-16. Symbolically, via the chain rule in (w,u), the residual is exactly 0.
   - (cert) is an exact identity (residual 0).
   - P ≥ 7.5 on [1/√2, 1]; P(1/√2) ≈ 10.72.
   - On both sharpness paths, the remainder divided by τ, τ² or u tends exactly to 0, with n > 0 and u > 0.
   - The T = 0 slice formula B = (1−6h−3h²)/[(1+h)√(1+3h)] with u = 2h/(1+3h) agrees with (intrinsic).
   - Random sampling of 20 000 points with T > 0 gave max LHS ≈ 0.99999977 < 1.
5. **Sharpness wording (MINOR, presentation).** "(1−B)/τ → 3/2" is true, but the quantity that matters is (R − (3/8)τ² − (17/4)u)/τ → 0. That is what the computation shows and what proves optimality of 3/2.
6. **Interpretation not recorded (MINOR).** The n = 0 boundary includes the Nariai-type degeneration as well as the extremal one. The draft covers both, but the statement's Interpretation section does not record which reading is intended.

I found no mismatch in definitions, quantifiers, domain, equality case or optimality restriction.

## Verdict: CORRECT (fidelity: MATCHES; minor presentation and citation issues only)

My assignment was fidelity. Even so, I re-verified every algebraic step of the proof independently, and each one holds. The nonnegativity argument covers all cases: u ∈ [0,1), n ≥ 0 and x ∈ [1/√2, 1]. The equality case follows from the strict positivity of (1−x)³(3x²+9x+4) for x < 1. The realisability claim (any u > 0, w ≥ 0, n > 0 comes from a regular event horizon) is correct, and it makes the g > 0, T > 0 optimality tests legitimate.

This is not an independent promotion of the result. It is one reviewer's check, and the status should follow the project's rules.

## Confidence in verdict

High for fidelity: definitions were checked symbolically against both fetched sources, and the theorem text is identical to the original. Medium-high for overall correctness: every identity was reproduced exactly in SymPy. The remaining uncertainty is about whether (S,J) are valid coordinates at fixed g. I checked this by hand: (S,J,g) ↦ (u,w) ↦ (h,z) ↦ (r,a) is a bijection on the domain, so the fixed-J derivative is well defined, including on n = 0. I did not check the published claims in "Relation to earlier work" (MT, AA, LLY, GitHub note).
