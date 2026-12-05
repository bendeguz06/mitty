Ancillary files for "On the lower bound of the refined Bessis--Moussa--Villani conjecture:
proof of the cases S_{6,3} and S_{7,3} for 3x3 matrices" (D. Haegele).

bmv_certificate.py   Exact certificate for Lemma 7 (Python 3, standard library only).
                       python3 bmv_certificate.py 3   -> case (n,m) = (3,3), word sum S_{6,3}  (< 1 s)
                       python3 bmv_certificate.py 4   -> case (n,m) = (4,3), word sum S_{7,3}  (~3 s)
                     Each run must end with the line CERTIFIED.
sympy_crosscheck.py  Independent rebuild of the certificate with SymPy (requires sympy).
                       python3 sympy_crosscheck.py 3  (~2 s),  python3 sympy_crosscheck.py 4  (~15 min)
                     Compares R_n with bmv_certificate.py (if in the same folder) and must end with
                     ALL BERNSTEIN COEFFICIENTS POSITIVE.
numerical_checks.py  Floating-point consistency checks (requires numpy); not part of the proof.
