# Lehmer's totient problem

**Is there a composite integer n with φ(n) | n − 1?**

Here φ(n) is Euler's totient function: the number of integers from 1 to n that share no
common factor with n. For example φ(10) = 4, counting 1, 3, 7 and 9. The bar means
"divides". Other terms are in the [Glossary](#glossary).

For a prime p, φ(p) = p − 1, so the divisibility holds trivially. D. H. Lehmer asked in 1932
whether it can hold for a composite n. No example is known, and no proof that none exists.
A single composite n with φ(n) | n − 1 would settle the question.

## Status of this directory (2026-12-13)

- **Search prototype: done and tested.** See [Search prototype](#search-prototype).
- **Literature survey: partly done.** Five research threads were started and all were cut off
  by a usage limit. No final report yet.
  - Finished notes, in `research_notes/Lehmer totient problem survey/`, not yet reviewed:
    `analytic_results.md` (counting bounds, size bounds, heuristics, nearby equations) and
    `sibling_problems.md` (17 other open problems that one integer would settle, ranked by
    how reachable a search is).
  - Cut off before writing notes: classical results 1932–1988, computational records,
    variants and recent work. Their web searches, the search answers and the URLs they
    downloaded are in the `interrupted/` folder next to the notes. Raw leads only.

## Glossary

- **Euler's totient function, φ(n).** The number of integers from 1 to n that share no
  common factor with n. φ(10) = 4, counting 1, 3, 7 and 9. For a prime p, φ(p) = p − 1.
  For a product of distinct primes, φ(p·q·r…) = (p − 1)(q − 1)(r − 1)…, so φ(15) = 2·4 = 8.
- **a | b, "a divides b".** b is a whole-number multiple of a. 4 | 12, but 4 does not divide 14.
- **Composite.** An integer greater than 1 that is not prime.
- **Squarefree.** Not divisible by the square of any prime, so every prime factor appears
  once. 30 = 2·3·5 is squarefree; 12 = 2²·3 is not.
- **Number of prime factors, K.** How many different primes divide n. Papers write ω(n).
- **gcd(a, b).** The greatest common divisor of a and b. They are coprime when it is 1.
- **a ≡ b (mod m).** a and b leave the same remainder when divided by m.
- **k.** For a solution n, the whole number (n − 1)/φ(n). It is 1 exactly when n is prime,
  so a composite solution has k ≥ 2.
- **Carmichael number.** A composite n that passes Fermat's primality test for every base:
  a^(n−1) ≡ 1 (mod n) whenever gcd(a, n) = 1. The smallest is 561 = 3·11·17. Equivalently,
  n is squarefree and p − 1 divides n − 1 for each prime p of n. Lehmer's condition asks for
  more: the product of all the p − 1 must divide n − 1.
- **Carmichael's function, λ(n).** The smallest exponent e with a^e ≡ 1 (mod n) for every a
  coprime to n. It always divides φ(n).
- **L(x).** The number of composite solutions up to x.
- **O(…) and o(1).** Growth-rate shorthand. f = O(g) means f is at most a constant times g
  for large x. o(1) stands for a quantity that shrinks to 0 as x grows.
- **k-Lehmer number.** A composite n with φ(n) | (n − 1)^k, a weaker condition that does have
  examples, such as 561 for k = 2. This k is an exponent, not the quotient above.
- **Repunit.** A number whose digits are all 1, such as 111.
- **Near miss.** A set of primes whose product m has m/φ(m) just below 2, so that 2·φ(m) − m
  is tiny compared with m. These are where the search spends its time.
- **Sieve.** Skipping candidates whose remainders modulo small primes show they cannot be a
  prime factor of a solution.

## Basic structure of a solution

Write n − 1 = k·φ(n) with k ≥ 2. Then:

- n is odd and squarefree.
- If primes p and q both divide n, then p does not divide q − 1. (Otherwise p | φ(n) | n − 1 and p | n.)
- n/φ(n) = k + 1/φ(n): the product of p/(p − 1) over the primes of n lands just above an integer.
- Every proper divisor d of n has d/φ(d) < k.
- gcd(k, n) = 1.
- If 3 | n then k ≡ 1 (mod 3), so k ≥ 4. Every other prime of n is then 2 mod 3, and the
  product of p/(p − 1) over such primes grows so slowly that n needs a huge number of prime factors.
- n is a Carmichael number, since λ(n) | φ(n) | n − 1.

## What is known

Lehmer posed this as a question, writing only that "one is tempted to believe" there is no
composite solution. Calling it a conjecture is a later convention.

### Counting and size bounds

From `analytic_results.md`, which cites its sources. L(x) is the number of composite
solutions up to x, and K is the number of prime factors of a solution n.

| Year | Who | Result |
|---|---|---|
| 1976 | Pomerance | L(x) = O(x^(2/3) (log log x)^(1/3)) |
| 1977 | Pomerance | L(x) = O(x^(1/2) (log x)^(3/4)); n < K^(2^K) |
| 1985 | Subbarao, Siva Rama Prasad | n < (K − 1)^(2^(K−1)) |
| 1985–2008 | Shan; Banks, Luca; Banks, Güloğlu, Nevans | successive improvements of L(x), see the notes |
| 2011 | Luca, Pomerance | L(x) ≤ x^(1/2) / (log x)^(1/2 + o(1)); no improvement found through 2026 |
| 2019 | Burek, Żmija | n ≤ 2^(2^K) − 2^(2^(K−1)) |

So for each K there are only finitely many candidates, which is what makes an exhaustive
search for a fixed K possible.

### Lower bounds on the number of prime factors (unchecked)

From memory and from search-engine summaries in the interrupted logs. Not yet checked
against the papers. Treat every figure and attribution as a lead.

| Year | Who | Result for a composite solution n |
|---|---|---|
| 1932 | Lehmer | odd, squarefree, at least 7 prime factors |
| 1944 | Schuh | at least 11 prime factors |
| 1970 | Lieuwens | if 3 divides n: at least 212 or 213 prime factors (sources differ), n > 5.5·10^570 |
| 1977 | Kishore | at least 13 prime factors |
| 1980 | Cohen, Hagis | at least 14 prime factors, n > 10^20 (MathWorld says 10^22) |
| 1980 | Wall | if gcd(n, 30) = 1: at least 26 prime factors |
| 1988 | Hagis | if 3 divides n: at least 298,848 prime factors, n > 10^1,937,042 |
| ? | Hagis (attribution to check) | if k ≥ 3: at least 1991 prime factors, n > 10^8171 |
| 1994 | Wong (thesis) | reportedly checked up to 14 prime factors |
| 2004 | Renze | Mathematica notebook extending the Cohen–Hagis bounds; exact figures unconfirmed |
| 2006 | Pinch | at least 15 prime factors; n > 10^28 (abstract) or 10^30 (poster) |
| 2011 | Burcsi, Czirbusz, Farkas | if 3 divides n: at least 40,000,000 prime factors, n > 10^360,000,000 |

Related work, also unchecked: k-Lehmer numbers, φ(n) | (n − 1)^k (Grau, Oller-Marcén 2012);
proofs that no Fibonacci number (Luca 2007) and no base-10 repunit (Cilleruelo, Luca 2011)
is a solution.

## Search prototype

`search/lehmer.py` is a pure-Python exhaustive search. For a fixed number K of prime factors
it enumerates every set of primes p1 < … < pK that survives the conditions above and solves
for the last two primes exactly, using

    (A·p − B)(A·q − B) = B·m − A,   with m = p1…p(K−2), f = φ(m), B = k·f, A = B − m.

The search is finite for each K and has no upper limit on n.

### How it is checked

The Lehmer search is expected to find nothing, so its output cannot confirm that it works.
The engine therefore takes a sign s and solves φ(n) | n − s. The sibling equation
φ(n) | n + 1 has composite solutions, and the tests require the engine to find all of them:

| Prime factors | Solutions of φ(n) \| n + 1 found |
|---|---|
| 2 | 15 |
| 3 | 255 |
| 4 | 65535 |
| 5 | 83623935 and 4294967295 |
| 6 | 6992962672132095 |
| 7 | none |

Other tests: agreement with a brute-force sieve up to 10^6 for both signs; agreement between
the fast mode and a slow mode that enumerates all but the last prime; the last-two-primes
solver against an independent linear solve on 3,000 random inputs; the sieved scan against
the plain scan.

    cd search
    python3 -m unittest          # 18 tests, about 20 s
    python3 lehmer.py tree --max-k 14
    python3 lehmer.py tree --max-k 6 --sign -1
    python3 lehmer.py brute --limit 10000000

### Results

No composite n with φ(n) | n − 1 and 14 or fewer prime factors. Full table in
[`search/results/tree_K2-14.txt`](search/results/tree_K2-14.txt). The last rows:

| K | Solutions | Prime sets of size K − 2 solved | Values of p tested | Seconds |
|---|---|---|---|---|
| 12 | 0 | 59 | 382 | 0.00 |
| 13 | 0 | 716 | 21,173 | 0.01 |
| 14 | 0 | 29,395 | 51,845,849 | 4.59 |

No factoring and no probable-prime test was needed for any K up to 14: every candidate was
tested by direct division.

This is a prototype. The pruning rules are proved in the comments of `lehmer.py` and tested
as described, but nobody else has reviewed them. The result agrees with the best published
bound found so far (at least 15 prime factors), which still has to be confirmed from the papers.

### Cost of the next case

`search/estimate_workload.py` walks the tree exactly to prime sets of size K − 3 and counts
the level below without visiting it. It reproduces the exact figures for K = 13 and K = 14.

| K | Prime sets of size K − 2 | Values of p in range, before sieving |
|---|---|---|
| 13 | 769 | 1.9·10^5 |
| 14 | 35,929 | 4.7·10^8 |
| 15 (estimate) | 4.7·10^7 | 2.3·10^15 |

About 11% of those values survive the sieve, so K = 15 needs roughly 2.6·10^14 divisibility
tests done this way. 95% of that work sits under ten prime sets of size 12, all of them
near misses where 2·φ(m) − m is tiny.

## Not done yet

- Turn the three interrupted logs into notes, review the two finished notes, write the report.
- Confirm the current published record for the number of prime factors before calling K = 15 new ground.
- K = 15 needs compiled code, and probably a better last-two-primes step than scanning
  (for example Lenstra's algorithm for divisors in a residue class).
- A richer test bed: φ(n) | D·(n − s) has dozens of solutions below 10^6 for D = 8, 16, 24, 48, 120.
  The engine does not take D yet.
