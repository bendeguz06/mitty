# Literature check: euclid-infinitude-of-primes-claude

Date: 2026-12-04. Checked by the lit-checker subagent, working independently (it did not read problems/euclid-infinitude-of-primes/).

```
VERDICT: SOLVED (classical theorem; KNOWN_RESULT). Confidence: certain.
```

## Citation(s)
- **Primary:** Euclid, *Elements*, Book IX, Proposition 20 (c. 300 BC): "Prime numbers are more than any assigned multitude of prime numbers." D. E. Joyce's edition: https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html
- **Survey:** R. Meštrović, "Euclid's theorem on the infinitude of primes: a historical survey of its proofs (300 B.C.--2022) and another new proof", arXiv:1202.3670 (v4, 25 Jul 2023). It surveys about 200 distinct proofs.
- **Textbook:** Hardy & Wright, *An Introduction to the Theory of Numbers*, Thm 4 ("Euclid's second theorem"), §2.1.
- **Strengthenings:** Dirichlet's theorem on primes in arithmetic progressions; Euler's proof that the sum of 1/p over primes diverges; the Prime Number Theorem (Hadamard and de la Vallée Poussin, 1896).

## Statement match
Euclid's wording says that for any finite ("assigned") collection of primes, there is a prime outside it. Our interpretation states this same claim: for every finite set of primes there is a prime not in it. The modern phrase "infinitely many" is anachronistic for Euclid, but the content is identical. There is no statement drift.

## Proof sketch (matching Euclid IX.20)
1. Let p_1, ..., p_k be any finite list of primes. Let N = lcm(p_1, ..., p_k) + 1. Euclid takes the least number measured by all of them. Using the product instead also works.
2. N > 1, so some prime q divides N. If N is prime, take q = N. Otherwise Euclid VII.31 says every composite number is measured by some prime. In modern terms, the least divisor of N that is greater than 1 is prime.
3. If q = p_i for some i, then q divides both lcm(...) and N, so q divides their difference, which is 1. That is absurd.
4. So q is a prime not in the list, and no finite list contains all primes.

The proof is fully elementary. Lean/Mathlib already has it as `Nat.exists_infinite_primes` and `Nat.infinite_setOf_prime`.

## What remains open
Nothing about this statement is open. Related questions that are still open (for example twin primes, primes of the form n^2+1, or whether there are infinitely many Euclid primes p_1...p_k + 1) are different problems.

## Best known bounds/partial results
Not applicable, because the statement is fully proved. Quantitative forms include Euler's divergent sum of 1/p, Bertrand's postulate (Chebyshev 1852), and the PNT: pi(x) ~ x/log x.

## Queries run
1. WebSearch (standard), 2026-12-04: "Euclid Elements Book IX Proposition 20 prime numbers are more than any assigned multitude"
2. WebSearch (standard), 2026-12-04: "Euclid's theorem infinitely many primes proofs"
3. WebFetch, 2026-12-04: Joyce's Elements IX.20 page (statement and proof structure)
4. WebFetch, 2026-12-04: arXiv abs page for 1202.3670 (survey metadata)

I deliberately skipped forward-citation tracing, AI-claim searches, and tracker checks (erdosproblems, OPG, MathOverflow). For a 2300-year-old textbook theorem they add nothing. No other "open" status could apply.

## Sources checked
- https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html: primary text of IX.20. The proof uses lcm+1 and cites VII.31. The page notes that IX.20 is not used elsewhere in the Elements.
- https://www.proofwiki.org/wiki/Euclid:Proposition/IX/20: transcription of the same statement (search-result snippet only).
- https://arxiv.org/abs/1202.3670: Meštrović survey, v4 from 2023, about 200 proofs.
- https://en.wikipedia.org/wiki/Euclid%27s_theorem: corroborates the statement and the standard proofs (Euler, Furstenberg, Erdős). Search-result snippet only, not fetched.
- https://primes.utm.edu/notes/proofs/infinite/euclids.html: Caldwell's PrimePages. Corroborates and gives Kummer's variant (search-result snippet only).
- https://www.claymath.org/library/historical/euclid/files/commentary/elem.9.20.jc.html: commentary on the "assigned multitude" wording (search-result snippet only).

## Notes
- Notability: this is a canonical theorem. The project's novelty score should be about 0, since the result is known.
- Tractability is trivial. The only value of a run here is as a pipeline or formalization sanity test, for example checking a Lean proof against Mathlib's `Nat.exists_infinite_primes`.
