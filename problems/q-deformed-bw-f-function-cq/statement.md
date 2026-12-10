# Statement: q-deformed-bw-f-function-cq

Source: D. Chruscinski, G. Kimura, H. Ohno, T. Singal, "One-parameter generalization of the Boettcher-Wenzel
inequality and its application to open quantum dynamics", Linear Algebra Appl. 656 (2023) 158-166, arXiv:2208.10005.

## Definitions (from the source)
A, B in M_n(C) complex n x n; <A,B> = tr(A^* B); ||.|| Frobenius norm; [A,B]_q := AB - qBA, q in R.
f(A,B;q) := Re<[B,A],[B,A]_q> = tr( A^*B^*BA + q B^*A^*AB - ((1+q)/2)(A^*B^*AB + B^*A^*BA) ).
c(q) := ((1+q) + sqrt(2(1+q^2)))/2.

## Theorem 1 (proved in the source) and the Conjecture
Theorem 1. A, B in M_n(C). If A is normal or n=2, then f(A,B;q) <= c(q) ||A||^2 ||B||^2 (eq. (7)), sharp.
Conjecture (verbatim): "We conjecture that the theorem is also true for any matrices A, B in M_n(C)." Numerically
supported by the authors for n up to 15. (q=1: f = ||[A,B]||^2, c(1)=2: Boettcher-Wenzel. q=-1: easy. q=0: c=(1+sqrt2)/2.)
Equivalent rephrasing: sup_{A,B != 0} f(A,B;q)/(||A||^2||B||^2) = c(q) for every n.

## Interpretation
No trace condition. Real parameter q, complex matrices, any n. NOTE: this is a statement about the functional f, not
about ||[A,B]_q||^2, so it is NOT affected by the Patil-Gemini-Claude refutation of the traceless ||[A,B]_q||^2
conjecture (arXiv:2202.11520, Conjecture 1).

## Known partial results
n=2 and A normal (any n): proved (source). q=1 BW (proved 2008-2011), q=-1 trivial.
Lit-checker local numerics (2026-12-10): BFGS ascent, 30 random starts, n=3, q in {-3,-1,-0.5,0,0.3,0.5,2}: max ratio
f/(c(q)||A||^2||B||^2) = 1 - 2e-9 (no violation). n=4 / q=3,10 run did not finish. Not a proof.
