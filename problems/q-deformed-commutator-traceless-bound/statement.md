# Statement: q-deformed-commutator-traceless-bound

Source: D. Chruscinski, G. Kimura, H. Ohno, T. Singal, "Bounding the Frobenius norm of a q-deformed commutator",
Linear Algebra Appl. 646 (2022) 95-106, arXiv:2202.11520 (v2, 18 Mar 2022).

## Definitions (verbatim from the source)
A, B in M_n(C) (complex n x n). [A,B]_q := AB - qBA, q in R (eq. (2)). ||.||_F is the Frobenius norm
sqrt(tr A A^dagger). Eq. (7): ||[A,B]_q||_F^2 <= (1+q^2) ||A||_F^2 ||B||_F^2.

## Conjecture 1 (Sect. 3, verbatim)
"Conjecture 1. For any q > 0, if A or B is traceless, the inequality (7) holds and is sharp."
(Summary [Case 2-2] in Sect. 1: "For q > 0: we conjecture that Eq. (7) gives the sharp upper bound.")

## Conjecture 2 (= scout's "Case 2-1"; Sect. 3, eq. (26), verbatim)
"Conjecture 2. For any q <= 0, if A or B is traceless, the sharp bound is
||[A,B]_q||_F^2 <= max[ g(n)(1-q)^2 , 1+q^2 ] ||A||_F^2 ||B||_F^2,  g(n) = (n^2-3n+3)/(n(n-1))."
g(2)=g(3)=1/2; for n>=4 g(n)>1/2 and the g-term wins for q in [q_min(n), q_max(n)] (eqs. (25a,b)).

## Interpretation
Complex square matrices, any fixed n >= 2 (n=2 proved in the source for all real q), Frobenius norm, one of A, B
traceless (the other arbitrary). Constants are the best constants over that class. (7) is a q-deformation of the
Boettcher-Wenzel inequality (q=1: ||[A,B]||^2 <= 2||A||^2||B||^2).

## Known partial results (in/after the source)
- Proved in the source: n=2 for all real q (Prop. 3); both A,B traceless and n=2 via su(2) (Remark 1); traceless A of
  rank one (Remark 2); A or B normal gives (7) with (1+q^2)||A||_(2),2^2 (Prop. 1) without any trace hypothesis;
  general A,B, q<=0: sharp bound (1-q)^2 (trivial).
- Nobori, arXiv:2608.03897 (LAA 2026): upper bounds for q>=0 with Ky Fan (2),2 norm and sigma_n(A); not the
  traceless statement.
- REFUTATION (see lit_check.md): D. Patil, Gemini, Claude, Zenodo 10.5281/zenodo.24736702 (2 Dec 2026, unrefereed,
  Lean-checked): Conjecture 1 is false for every q>0, q != 1, every n>=3. Explicit n=3, q=2 integer example
  A=[[0,15,0],[0,-1,0],[0,0,1]], B=[[-2,0,0],[-1,1,0],[0,0,0]]: ||AB-2BA||^2=6812 > 6810=5||A||^2||B||^2.
  (Independently re-verified by the lit-checker in exact integer arithmetic.) The same family also refutes
  Conjecture 2 at n=3 for q<0 (lit-checker's own check, not in the preprint).
