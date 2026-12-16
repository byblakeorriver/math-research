# Lehmer's totient problem

**Is there a composite integer n with φ(n) | n − 1?**

Here φ(n) is Euler's totient function: the number of integers from 1 to n that share no
common factor with n. For example φ(10) = 4, counting 1, 3, 7 and 9. The bar means
"divides". Other terms are in the [Glossary](#glossary).

For a prime p, φ(p) = p − 1, so the divisibility holds trivially. D. H. Lehmer asked in 1932
whether it can hold for a composite n. No example is known, and no proof that none exists.
A single composite n with φ(n) | n − 1 would settle the question.

## Status of this directory (2026-12-16)

- **Literature survey: done.** The report is
  [`reports/Lehmer totient problem survey.md`](reports/Lehmer%20totient%20problem%20survey.md).
  It rests on five sets of notes in `research_notes/Lehmer totient problem survey/`, where
  every claim carries a link and a label saying how it was checked:
  - `classical_results.md`: the problem as posed, and every bound published 1932–1988.
  - `computational_searches.md`: the searches from 1989 to December 2026 and how they work.
  - `variants_and_recent_work.md`: related problems, recent papers, claimed proofs.
  - `analytic_results.md`: counting bounds, size bounds, heuristics, nearby equations.
  - `sibling_problems.md`: 17 other open problems that one integer would settle.
- **Search prototype: done and tested through 14 prime factors**, and checked against two
  published searches. See [Search prototype](#search-prototype).
- **Next step: not chosen.** The candidates are under [Open options](#open-options).

The `interrupted/` folder next to the notes holds raw search logs from an earlier session
that was cut off. The notes supersede them.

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
  so a composite solution has k ≥ 2. Papers also call it the index, or M.
- **Normal set of primes.** A set of primes in which none is 1 more than a multiple of
  another. The prime factors of a solution form one. Papers also say C-sequence,
  G-sequence or S-set.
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
- **Refereed.** Published in a journal after review by independent experts. A thesis, a
  poster, a preprint or a self-published record is not.
- **Lean.** A proof assistant: a program that checks every step of a formal proof.

## Basic structure of a solution

Write n − 1 = k·φ(n) with k ≥ 2. Then:

- n is odd and squarefree.
- If primes p and q both divide n, then p does not divide q − 1. (Otherwise p | φ(n) | n − 1
  and p | n.) So the prime factors of n form a normal set.
- n/φ(n) = k + 1/φ(n): the product of p/(p − 1) over the primes of n lands just above an integer.
- Every proper divisor d of n has d/φ(d) < k.
- gcd(k, n) = 1.
- If 3 | n then k ≡ 1 (mod 3), so k ≥ 4. Every other prime of n is then 2 mod 3, and the
  product of p/(p − 1) over such primes grows so slowly that n needs a huge number of prime factors.
- n is a Carmichael number, since λ(n) | φ(n) | n − 1.
- A solution with fewer than 1,991 prime factors has k = 2 and is not divisible by 3, so its
  smallest prime factor is at least 5. This follows from the two Hagis bounds below.

## What is known

The problem is open as of December 2026. The full account, with sources and with what was
and was not checked, is in the
[survey report](reports/Lehmer%20totient%20problem%20survey.md). In brief:

Lehmer posed this as a question, writing only that "one is tempted to believe" there is no
composite solution. Calling it a conjecture is a later convention.

### Lower bounds on a composite solution n

| Year | Who | Result | Standing |
|---|---|---|---|
| 1932 | Lehmer | odd, squarefree, at least 7 prime factors | refereed |
| 1944, 1970 | Schuh; Lieuwens | at least 11 prime factors | Schuh's proof was faulty; Lieuwens gave the first correct one |
| 1977 | Kishore | at least 13 prime factors | refereed |
| 1980 | Cohen, Hagis | at least 14 prime factors, n > 10^20 | refereed; the last refereed bound without a side condition |
| 1997 | Wong | at least 15 prime factors | MSc thesis |
| 2004 | Renze | at least 15 prime factors, n > 10^26 | unrefereed notebook |
| 2006 | Pinch | at least 15 prime factors, n > 10^30 | conference poster; its abstract says 10^28 |
| 2026 | Bhattacharjee | at least 16 prime factors, n > 10^35 | self-published, AI-assisted, never repeated |
| 2026 | repository irreg/lehmer-bound | n > 10^34 (Lean proof), n > 10^52 (C search) | self-published by AI agents, unreviewed |

With a side condition:

| If… | Then n has | Who | Recomputed here |
|---|---|---|---|
| 3 divides n | at least 298,848 prime factors, n > 10^1,937,042 | Hagis 1988 | yes, exactly |
| 3 divides n | at least 40,000,000 prime factors, n > 10^360,000,000 | Burcsi, Czirbusz, Farkas 2011 | no |
| k ≥ 3 | at least 1,991 prime factors, n > 10^8,171 | Hagis 1988 | yes, exactly |
| smallest prime factor ≥ 7 | at least 26 prime factors | Wall 1980 | yes, exactly |

Several self-published records from late 2026 claim much larger conditional bounds. None
has been reviewed.

### Counting and size bounds

L(x) is the number of composite solutions up to x, and K is the number of prime factors of
a solution n.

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

### Related results

- φ(n) | n + 1 has six composite solutions, all found by Lehmer: 15, 255, 65535, 83623935,
  4294967295 and 6992962672132095. No other solution of 2·φ(n) = n + 1 exists below 10^31.
- φ(n) | (n − 1)^2 has solutions (561, 1105, 1729, …). These are the 2-Lehmer numbers.
- No Fibonacci, Lucas, Pell or Cullen number, and no repunit in a base up to 1000, is a solution.
- The same question for polynomials over a finite field is solved, and there composite
  solutions do exist, but only over the fields with 2 or 3 elements.
- Eight claimed proofs and one claimed disproof appeared between 2016 and 2026. None is
  accepted, and four were withdrawn by their authors.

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

### Checked against published work

- **Prime-set counts.** Wong (1997) and Bhattacharjee (2026) report how many prime sets their
  searches reach: 730 and 29,631 for 13 and 14 prime factors, of which 725 and 29,549 leave
  room for another prime. `search/test_against_published_searches.py` rebuilds their tree
  from their rules and gets those numbers exactly. Our engine prunes with a sharper bound
  and examines 716 and 29,395 sets. The test confirms that each of those is one of theirs,
  and that each set we skip has at most two candidates and no solution.
- **Conditional bounds.** `search/conditional_bounds.py` recomputes, from the structure facts
  alone, how many prime factors a solution needs under a side condition. It reproduces the
  three results marked "yes, exactly" in the table above, and the limit of 11 that hand
  arguments reached. Each figure is confirmed in exact integer arithmetic. Output:
  [`search/results/conditional_bounds.txt`](search/results/conditional_bounds.txt).
- **Two old hand computations.** `search/test_classical_arithmetic.py` re-runs a 1970 and a
  1985 computation exactly. Each has a small slip, described in the survey report. Neither
  affects a current bound.

Commands:

    cd search
    python3 -m unittest          # 29 tests, about 25 s
    python3 lehmer.py tree --max-k 14
    python3 lehmer.py tree --max-k 6 --sign -1
    python3 lehmer.py brute --limit 10000000
    python3 conditional_bounds.py --exact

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

This agrees with the published bound of at least 15 prime factors. The pruning rules are
proved in the comments of `lehmer.py` and tested as described, but nobody outside this
project has reviewed them.

### Cost of the next case

| Prime factors | Final prime sets, published rules | What it took |
|---|---|---|
| 13 | 730 | under 10 minutes in 1997 (Wong) |
| 14 | 29,631 | under 3 days in 1997 (Wong); 4.6 s here |
| 15 | 33,865,004 | 13 to 45 processor-minutes in C (Bhattacharjee 2026) |
| 16 | about 9·10^13, an estimate | not attempted |

Our engine finishes each prime set by testing every candidate for the next prime. That is
fine through 14 prime factors and not beyond: `search/estimate_workload.py` puts 15 prime
factors at roughly 2.6·10^14 such tests, 95% of them under ten near-miss prime sets. The
2026 search finds the last two primes without scanning or factoring, by using the fact that
the divisors it needs lie in a known residue class. A run of 15 prime factors here would
need that method, or fast factoring.

## Open options

Nothing here is started. These are listed for a decision.

- **Repeat the 15-prime search independently.** It would be the first outside check of the
  2026 claim of at least 16 prime factors. It needs a residue-class or factoring solver for
  the last two primes, and compiled code. Checkpoint: 33,865,004 final prime sets.
- **Repeat a size bound** (10^35 or 10^52) with a search bounded by size. Those claims are
  also unchecked.
- **Sixteen prime factors.** This is new ground, but it has about 9·10^13 final prime sets.
  It needs a new idea for the few near-miss sets, not more hardware.
- **A different problem.** `sibling_problems.md` ranks 17 candidates. Their frontiers need
  re-checking on GitHub and Zenodo first, because that is where the 2026 work appeared.
  Deaconescu's problem, for one, moved from 7 to 17 prime factors in 2025.
- **Smaller items for the engine.** Write the pruning proofs as a document. Add the test bed
  φ(n) | D·(n − s), which has dozens of solutions below 10^6 for D = 8, 16, 24, 48, 120.
