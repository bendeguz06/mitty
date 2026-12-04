# Infinitude of primes

VERDICT: KNOWN_RESULT

CITATION(S): Euclid, *Elements*, Book IX, Proposition 20 (c. 300 BCE). “Prime numbers are more than any assigned multitude of prime numbers.” This is precisely the statement that every finite list of primes omits a prime. [Greek text and English translation, Clay Mathematics Institute](https://www.claymath.org/library/historical/euclid/files/elem.9.20.html)

**Argument.** Let a finite list of primes be given, and let \(P\) be their product, taking the empty product to be 1. Choose the smallest divisor \(q>1\) of \(P+1\). It exists because \(P+1\ge 2\) divides itself. If \(q\) were composite, a proper factor of \(q\) greater than 1 would be a smaller divisor of \(P+1\). Thus \(q\) is prime. Every listed prime divides \(P\). If \(q\) appeared in the list, it would divide \((P+1)-P=1\), which is impossible. The list therefore omits \(q\). Since the list was arbitrary, infinitely many primes exist.

BEST KNOWN BOUNDS/PARTIAL RESULTS: The proof establishes the full assertion.

NOTES: Euclid uses the least common multiple of the assigned primes. For a list of distinct primes this equals the product. He treats a prime successor directly and invokes VII.31 to obtain a prime divisor of a composite successor. [Book VII, Proposition 31](https://www.claymath.org/library/historical/euclid/files/elem.7.31.html)

## Sources checked

- Euclid IX.20 and VII.31, linked above, supply the theorem and its prime-divisor lemma. David Joyce’s edition explains how Euclid uses three letters to represent an arbitrary finite collection. [Joyce’s commentary on IX.20](https://mathcs.clarku.edu/~djoyce/java/elements/bookIX/propIX20.html)
- Romeo Meštrović surveys 200 proofs in the fourth version of his historical review, dated July 25, 2023. [arXiv:1202.3670v4](https://arxiv.org/abs/1202.3670v4)
- Meštrović’s 2014 paper explicitly cites both Euclid’s *Elements* (reference 6) and the earlier survey (reference 9). This supplies a verifiable forward citation for both. [Notes on Number Theory and Discrete Mathematics 20(4), 33–36](https://nntdm.net/volume-20-2014/number-4/33-36/)
- Christoph Spiegel gives a Lean formalization in exactly the finite-set form used here. [Formal Proofs from THE BOOK, February 16, 2024](https://thebook.zib.de/number%20theory/2024/02/16/infinitude-primes-euclid.html)
- Secondary checks included the encyclopedia article and its revision history, and a MathOverflow search result on Gegenbauer’s alternative proof. [Euclid’s theorem](https://en.wikipedia.org/wiki/Euclid%27s_theorem) · [Revision history](https://en.wikipedia.org/w/index.php?title=Euclid%27s_theorem&action=history) · [MathOverflow discussion](https://mathoverflow.net/questions/362252/)
- Searches for recent AI work surfaced an AlphaProof presentation using the theorem as a Lean example. [AlphaProof presentation, slide 9](https://rdi.berkeley.edu/adv-llm-agents/slides/alphaproof.pdf#page=9)
- The web tool could not retrieve the arXiv listing, Google Scholar search, Semantic Scholar search or citation API, zbMATH search, or the attempted LibreTexts page. Erdős Problems blocked the crawler. The primary text and the published forward citation were accessible.

## Queries run

All searches were run December 4, 2026. The following are the web search queries.

1. `Euclid Elements Book IX Proposition 20 "Prime numbers are more than any assigned multitude" Heath prime numbers`
2. `site:arxiv.org Euclid theorem infinitude of primes infinitely many prime numbers Euclid numbers elementary proofs`
3. `site:semanticscholar.org Euclid Elements proofs of the infinitude of primes Ribenboim Meštrović`
4. `site:zbmath.org Euclid infinitude of primes proofs Ribenboim`
5. `site:scholar.google.com Euclid theorem infinitely many primes proof Meštrović cited by`
6. `Euclid theorem infinitude of primes overview revision Wikipedia Euclid's theorem MathOverflow`
7. `infinitude of primes Euclid proof site:erdosproblems.com OR site:openproblemgarden.org OR Kourovka notebook`
8. `infinitude of primes Euclid proof blogs Tao Kalai Gowers Aaronson Trevisan Lipton Regan`
9. `after:2023-01-01 AlphaProof AlphaEvolve GPT Claude Gemini Tao Erdős infinitude of primes Euclid proof AI`
10. `"there are infinitely many prime numbers" site:mathoverflow.net Euclid Furstenberg`
11. `"infinitude of primes" site:terrytao.wordpress.com OR site:gowers.wordpress.com OR site:gilkalai.wordpress.com OR site:scottaaronson.blog OR site:lucatrevisan.wordpress.com OR site:rjlipton.wordpress.com`
12. `"Euclid’s theorem on the infinitude of primes" "Meštrović" citations semantic scholar paper`

Direct index queries on the same date used `infinitude of primes` in arXiv (all fields) and zbMATH, `Euclid's theorem on the infinitude of primes Mestrovic` in Google Scholar, `Euclid's theorem on the infinitude of primes` in Semantic Scholar, and the Semantic Scholar citations endpoint for `ARXIV:1202.3670`. The journal reference list was checked for `Euclid`.
