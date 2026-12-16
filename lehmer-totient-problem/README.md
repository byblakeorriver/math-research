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
- **15 prime factors: searched on 2026-12-16, no solution.** A second program, written
  separately, repeats the 2026 search behind the claim of at least 16 prime factors. Its
  counts equal the published ones exactly. See [Fifteen prime factors](#fifteen-prime-factors).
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
| 2026 | Bhattacharjee | at least 16 prime factors, n > 10^35 | self-published, AI-assisted; the 16-prime-factor part is repeated [here](#fifteen-prime-factors), the size bound is not |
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
    python3 -m unittest          # 64 tests, about 30 s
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
| 15 | 33,865,004 | 13 to 45 processor-minutes in C (Bhattacharjee 2026); about 2 minutes on 3 cores here, in Python |
| 16 | about 9·10^13, an estimate | not attempted |

`lehmer.py` finishes each prime set by testing every candidate for the next prime. That is
fine through 14 prime factors and not beyond: `search/estimate_workload.py` puts 15 prime
factors at roughly 2.6·10^14 such tests, 95% of them under ten near-miss prime sets. The
2026 search finds the last two primes without scanning or factoring, by using the fact that
the divisors it needs lie in a known residue class. `frontier_search.py` does the same, and
that is what makes 15 prime factors a two-minute job.

## Fifteen prime factors

`search/frontier_search.py` repeats the one search that nobody had checked: every n with
exactly 15 prime factors. It was written from the published description of the method. We
have not read or run the 2026 project's programs.

### Method

1. **The quotient is 2.** With 15 prime factors, (n − 1)/φ(n) must be 2 and 3 cannot
   divide n. The program confirms this in exact arithmetic. It holds up to 32 prime factors.
2. **The tree stops at 12 primes.** 55,125 sets of 12 primes pass the classical rules, and
   54,985 of them leave room for a 13th prime.
3. **The 13th prime is sieved.** The ranges hold 1,005,384,428 integers, of which
   33,865,004 are admissible primes.
4. **The last two primes are found without factoring.** Each set of 13 primes gives one
   equation (a·p − b)(a·q − b) = c, where c has up to 58 digits. Both factors on the left
   leave the same remainder modulo a, so their sum is known modulo a.
   `search/residue_class.py` uses that to list every whole-number pair (p, q), prime or
   not. Its docstring has the derivation. For 99.8% of the sets (those with a³ > c) this
   takes one division and at most a couple of perfect-square tests.

A set with no whole-number pair cannot be completed, so a negative answer rests on no
primality test and no factoring.

### Checks

The expected answer is "nothing found", which a broken program would also give. So:

- **Known answers.** Pointed at φ(n) | n + 1, the same program finds all five solutions
  with 3 to 6 prime factors, and the two cases where the last factor is whole but not prime.
- **Published counts.** The four counts in the table below equal the published ones.
- **Planted pairs.** For about one set in 1,000 the solver is also given a made-up c with a
  known pair. It returned 30,410 of 30,410.
- **Direct division.** 1,757,216 sets with a short range were solved a second time by
  dividing c by every candidate. No disagreement.
- **Tests.** The solver agrees with trial division on every small input. Two tests confirm
  that a solver which finds nothing is caught by the planted pairs and by the direct division.

### Result

| Count | Here | Bhattacharjee 2026 |
|---|---|---|
| Sets of 12 primes | 55,125 | 55,125 |
| … with room for a 13th prime | 54,985 | 54,985 |
| Sets of 13 primes (two-prime problems) | 33,865,004 | 33,865,004 |
| … with a³ > c | 33,786,783 | 33,786,783 |
| Whole-number pairs (p, q) above the 13th prime | 0 | 0 |

**No composite n with φ(n) | n − 1 has exactly 15 prime factors.** With the searches
through 14, a composite solution has at least 16 prime factors.

This confirms the 2026 computation with a second program. It uses the same mathematical
idea for the last two primes, so it is not a check by a different method. Nobody outside
this project has reviewed either program, and the result is still unrefereed.

The run took 134 seconds on 3 cores. Full output, with the validation runs:
[`search/results/frontier_search.txt`](search/results/frontier_search.txt).

    cd search
    python3 frontier_search.py --primes 15 --workers 3
    python3 frontier_search.py --primes 6 --sign -1 --exact-span 100000

### Chance tally

With all primes but the last fixed, the equation forces the last factor. It is a whole
number only if a certain number t divides another, which happens about once in t tries if
nothing special is going on. "Predicted" is the sum of 1/t over every case, a case being a
set of all primes but the last. "Found" counts the cases where the last factor did come out
whole, prime or not.

| Equation | Prime factors | Cases | Predicted | Found |
|---|---|---|---|---|
| φ(n) \| n + 1 | 3 to 6 | 3,370 | 6.25 | 7 |
| φ(n) \| n − 1 | 12 | 217 | 1.7·10^−11 | 0 |
| φ(n) \| n − 1 | 13 | 11,936 | 1.1·10^−11 | 0 |
| φ(n) \| n − 1 | 14 | about 1.6·10^7 | 7.6·10^−12 | 0 |
| φ(n) \| n − 1 | 15 | about 4.3·10^13 | 4.9·10^−12 | 0 |

Of the 7 found for φ(n) | n + 1, five are the known solutions and two have a last factor
that is not prime.

For φ(n) | n − 1 the smallest t met with 15 prime factors is 5.8·10^12, for the primes 5, 7,
13, 17, 19, 23, 37, 59, 67, 73, 317, 9533, 12893 and 438124185013. So the closest call was
still a 1-in-5.8-trillion chance.

Cautions. The model is ours, it is crude, and it is neither published nor reviewed. For 14
and 15 prime factors only the cases with t below 10^17 are looked at one by one. The rest
are counted from the density of admissible primes, which a test holds to within 10% of the
exact count on the 13-prime case. The tally says nothing about solutions with more than 15
prime factors.

## Open options

Nothing here is started. These are listed for a decision.

- **Repeat a size bound** (10^35 or 10^52) with a search bounded by size. Those claims are
  also unchecked.
- **Sixteen prime factors.** This is new ground, with about 9·10^13 sets of 14 primes
  against 3.4·10^7 sets of 13 here. At the speed measured here that is tens of
  processor-years, and for the tightest sets the solver's shortcut no longer applies. By
  our estimate one set of twelve primes holds about two thirds of the work, spread over
  some 4 million sets of thirteen. It needs a cluster, or a method that solves for three
  primes at once.
- **Extend or write up the chance tally.** Our survey found no published estimate of this
  kind.
- **A different problem.** `sibling_problems.md` ranks 17 candidates. Their frontiers need
  re-checking on GitHub and Zenodo first, because that is where the 2026 work appeared.
  Deaconescu's problem, for one, moved from 7 to 17 prime factors in 2025.
- **Smaller items for the engine.** Write the pruning proofs as a document. Add the test bed
  φ(n) | D·(n − s), which has dozens of solutions below 10^6 for D = 8, 16, 24, 48, 120.
