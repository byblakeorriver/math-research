# Converse of Wolstenholme's theorem: frontier check

Written 2026-12-16. This is a check of how far the problem has been taken, done in one evening
by direct searching (web search, the OEIS, arXiv, the papers' own pages). It is not a full
literature survey. Section 4 lists what was not checked.

Notation: w(n) = binomial(2n − 1, n − 1) = (1/2)·binomial(2n, n).

## 1. How each claim was checked

| Label | Meaning |
|---|---|
| **read** | The statement was read in the source itself on 2026-12-16. |
| **record** | Taken from an abstract or an OEIS record, not from the body of a paper. |
| **via** | Reported by another source that was read. The original was not read. |
| **recomputed** | Reproduced by the code in [`../../search/`](../../search/). |
| **unsourced** | Found stated somewhere without a source. |

## 2. Sources

| Key | Source | How far it was read |
|---|---|---|
| McI95 | R. J. McIntosh, "On the converse of Wolstenholme's Theorem", Acta Arithmetica 71 (1995), 381–389. [PDF](http://matwbn.icm.edu.pl/ksiazki/aa/aa71/aa7144.pdf) | Whole paper, as text extracted from the PDF |
| A228562 | [OEIS A228562](https://oeis.org/A228562), composite non-prime-powers k with w(k) ≡ 1 (mod k) | Whole record |
| A328497 | [OEIS A328497](https://oeis.org/A328497), terms of A082180 that are not squares or cubes of primes | Whole record |
| A082180 | [OEIS A082180](https://oeis.org/A082180), composite k with binomial(2k, k) ≡ 2 (mod k) | Name, data, comments |
| A136327 | [OEIS A136327](https://oeis.org/A136327), k > 1 with w(k) ≡ 1 (mod k) | Name, data, comments |
| A267824 | [OEIS A267824](https://oeis.org/A267824), composite n with w(n) ≡ 1 (mod n²) | Name, data, comments |
| A088164 | [OEIS A088164](https://oeis.org/A088164), Wolstenholme primes | Name, data, comments |
| A014233 | [OEIS A014233](https://oeis.org/A014233), smallest strong pseudoprime to the first n prime bases | Name, data, first comments |
| Meš11 | R. Meštrović, "Wolstenholme's theorem: its generalizations and extensions in the last hundred and fifty years (1862–2012)", [arXiv:1111.3057](https://arxiv.org/abs/1111.3057) | The passages on the converse and on Ljunggren's and Jacobsthal's congruences |
| Hus18a | S. Hussein, "New conjecture related to a conjecture of McIntosh", [arXiv:1802.01909](https://arxiv.org/abs/1802.01909) | Introduction and section 2 |
| Hus18b | S. Hussein, "A note on the converse of Wolstenholme's Theorem", [arXiv:1806.05459](https://arxiv.org/abs/1806.05459) | Abstract only |
| BLS10 | K. A. Broughan, F. Luca, I. E. Shparlinski, "Some divisibility properties of binomial coefficients and the converse of Wolstenholme's theorem", Integers 10 (2010), A41, 485–495. [PDF](http://math.colgate.edu/~integers/k41/k41.pdf) | Abstract, introduction, statements of the theorems |
| HT08 | C. Helou, G. Terjanian, "On Wolstenholme's theorem and its converse", J. Number Theory 128 (2008), 475–499 | **Not read** (behind a paywall). Known here only through Meš11, Hus18a and BLS10 |
| TW01 | V. Trevisan, K. E. Weber, "Testing the converse of Wolstenholme's theorem", Matemática Contemporânea 21 (2001), 275–286 | **Not read**. Known here only through Meš11 |
| MR07 | R. J. McIntosh, E. L. Roettger, "A search for Fibonacci–Wieferich and Wolstenholme primes", Math. Comp. 76 (2007), 2087–2094 | **Not read**. Known through A088164 and Meš11 |
| BHMT21 | A. R. Booker, S. Hathi, M. J. Mossinghoff, T. S. Trudgian, "Wolstenholme and Vandiver primes", [arXiv:2101.11157](https://arxiv.org/abs/2101.11157) | Abstract only |
| AC15 | C. Aebi, G. Cairns, "Wolstenholme again", [arXiv:1502.05750](https://arxiv.org/abs/1502.05750) | Abstract only |
| Wiki | English Wikipedia, "Wolstenholme's theorem", revision of 2026-11-27, and five older revisions | The section "The converse as a conjecture" |

## 3. Claims

### 3.1 The theorem and the conjecture

| Claim | Source | Check |
|---|---|---|
| Babbage (1819): w(p) ≡ 1 (mod p²) for every prime p ≥ 3. | McI95, p. 381 | read; recomputed for p = 3 |
| Wolstenholme (1862): w(p) ≡ 1 (mod p³) for every prime p ≥ 5. | McI95, p. 381 | read; recomputed for every prime below 300 |
| J. P. Jones conjectured that w(n) ≡ 1 (mod n³) has no composite solution. McIntosh cites Guy's *Unsolved Problems in Number Theory* (B31) and Ribenboim for it. | McI95, p. 381 | read |
| If the conjecture is true, there is a polynomial in 7 variables whose positive values are exactly the primes. The best known has 10. | McI95, p. 382 | read |
| "In view of the numerical and probabilistic evidence the converse of Wolstenholme's Theorem is undoubtedly true, but a rigorous proof has not yet been obtained." | McI95, p. 388 | read |

### 3.2 How far the conjecture itself has been checked

| Claim | Source | Check |
|---|---|---|
| w(n) ≡ 1 (mod n³) has no composite solution n < 10^9. | McI95, p. 381 | read |
| 10^9 is still the figure quoted in 2010 and in 2018. | BLS10, p. 485; Hus18a, section 1 | read |
| A web search on 2026-12-16 found no later paper that extends 10^9. One 2026 preprint, arXiv:2609.03091, is reported to cite McIntosh's 10^9 as the state of the check. | search engine summary | via; that preprint was not read |
| No even n satisfies w(n) ≡ 1 (mod n³). | TW01, Theorem 1 | via Meš11 |
| "Jones' conjecture is true for even integers, powers of primes ≤ 10^9", citing TW01 and HT08. The wording leaves open whether the bound is on the prime or on its power. | Hus18a, section 1 | read |
| The converse holds for many infinite families of composite n. | HT08, section 5 | via Meš11 and BLS10 |
| It holds for m·p^k, k ≥ 1, when m and the prime p satisfy a certain inequality. | Hus18b | record |
| If n = p² is a counterexample then w(p) ≡ 1 (mod p^6), "a rather unlikely event". | McI95, p. 387 | read |

### 3.3 The weaker congruence w(n) ≡ 1 (mod n)

This is the congruence the search in this directory works on. Any counterexample to the
conjecture also satisfies it.

| Claim | Source | Check |
|---|---|---|
| It holds for primes, squares of odd primes and cubes of primes ≥ 5. | McI95, section 3 | read; recomputed for every n ≤ 30,000 |
| The numbers n ≤ 251 that satisfy it are as listed in A136327. | A136327 | record; recomputed |
| For an odd prime p, w(n) ≡ 1 (mod p) forces every base-p digit of n to be at most (p − 1)/2 (Lucas and Kummer). | McI95, pp. 384–385 | read; recomputed for n < 2,500 and primes below 60 |
| "The only solutions n < 10^9 of (3) that are not prime powers are 29 × 937 and 787 × 2543. Beyond this range we found one more solution: 69239 × 231433. None of these satisfy Wolstenholme's congruence." | McI95, p. 385 | read; recomputed: the search to 10^9 returns exactly those two, and all three fail modulo n² |
| How far beyond 10^9 McIntosh looked is not stated. | McI95 | read |
| A228562 lists 27173, 2001341, 16024189487 and carries the keyword "more". The entry itself states no search bound. | A228562 | record |
| "No other terms below 2*10^10. - Max Alekseyev, Dec 15 2023." This is in A328497, which contains A228562 as its odd terms. | A328497 | record; recomputed: the search to 2·10^10 returns exactly the three |
| A328497 also has the even term 418 = 2·11·19. It satisfies binomial(2k, k) ≡ 2 (mod k), which for even k is weaker than w(k) ≡ 1 (mod k). | A328497, A082180 | record |
| Up to 30,946,969 the only terms of A082180 that are neither squares nor cubes are 418, 27173 and 2001341 (G. Resta, 2018). | A082180 | record |
| "The constant 499712 follows from the existence of only three Wolstenholme pseudoprimes up to 10^12." No source is given. The sentence has been in the article since the revision of 2022-08-21. The same paragraph claims a counting bound O(x^(1/2) (log log x)^499712) that appears in none of the papers read here. | Wiki | **unsourced**; see the run to 10^12 in the README |
| Wikipedia's list of "Wolstenholme pseudoprimes" adds 16843^4 and 2124679^4 to the three. Those are prime powers, so they are not terms of A228562. | Wiki; McI95, p. 385 for p^4 | read |
| The composite solutions have density zero: their number up to x is at most x·exp(−(1/√2 + o(1))·√(log x · log log x)). | BLS10, Theorem 1 | read |
| For distinct primes p, q ≥ 5 and k = 3: w(pq) ≡ 1 (mod (pq)^k) exactly when w(p) ≡ 1 (mod q^k) and w(q) ≡ 1 (mod p^k). Attributed to HT08. The same holds for k = 1 and k = 2. | Hus18a, Proposition 2.1 and Remark 2.2 | read; recomputed for k = 1 on the three known pairs |
| "The only known examples of distinct primes p and q such that w(pq) ≡ 1 (mod pq) are (29, 937), (787, 2543), and (69239, 231433). In [7] we ask if there are actually infinitely many examples of such pairs of primes." His reference [7] is HT08. | Hus18a, Remark 2.2 | read |

### 3.4 The congruence modulo n²

| Claim | Source | Check |
|---|---|---|
| n = p² satisfies w(n) ≡ 1 (mod n²) exactly when p is a Wolstenholme prime, meaning w(p) ≡ 1 (mod p^4). | McI95, section 4 | read |
| The only composite solution below 10^9 is 283686649 = 16843². McIntosh conjectures the solutions are the odd primes and the squares of Wolstenholme primes. | McI95, p. 385 | read |
| A267824 lists 283686649 and 4514260853041 = 2124679². | A267824 | record |
| The Wolstenholme primes below 2·10^8 are 16843 and 2124679. | McI95, p. 387 | read |
| None other below 10^9. | MR07 | via A088164 and Meš11 |
| None other up to 10^11. The OEIS comment that cites the same paper says 6·10^10. | BHMT21 abstract; A088164 | record |
| Heuristic: about ln ln x Wolstenholme primes up to x, so infinitely many; and no prime with w(p) ≡ 1 (mod p^5). | McI95, p. 387 | read |

### 3.5 Tools the code relies on

| Claim | Source | Check |
|---|---|---|
| Lucas's theorem for binomial coefficients modulo p, and Kummer's theorem on carries. | McI95, pp. 384–385 | read; recomputed against exact binomials |
| Ljunggren (1952): binomial(np, mp) ≡ binomial(n, m) (mod p³) for a prime p ≥ 5. Jacobsthal refined the modulus. | Meš11, section 6 | read; recomputed on two cases with n near 10^10 |
| Miller–Rabin with the first twelve primes as bases proves primality below 318,665,857,834,031,151,167,461. | A014233 | record |

## 4. What was not checked

- HT08 and TW01 were not read. Every statement about them above is second-hand.
- No search of MathSciNet, zbMATH or Google Scholar citation lists was made, so a paper that
  extends the 10^9 or 2·10^10 bounds could exist and have been missed. Two targeted web
  searches found none.
- Whether anyone holds an unpublished search beyond 2·10^10. The unsourced Wikipedia sentence
  about 10^12 suggests someone may. Max Alekseyev's bound is the only one found in print.
- The Wikipedia sentence was not traced to its author or to any computation.
