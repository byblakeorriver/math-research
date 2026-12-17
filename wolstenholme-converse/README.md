# The converse of Wolstenholme's theorem

**Is there a composite integer n with binomial(2n − 1, n − 1) ≡ 1 (mod n³)?**

Here binomial(a, b) is the number of ways to choose b things out of a, and x ≡ y (mod m)
means x and y leave the same remainder when divided by m. Other terms are in the
[Glossary](#glossary). Below, w(n) is short for binomial(2n − 1, n − 1): w(2) = 3, w(3) = 10,
w(5) = 126.

Wolstenholme proved in 1862 that every prime p ≥ 5 satisfies this congruence. For example
w(5) = 126 = 125 + 1. J. P. Jones conjectured that nothing else does: no composite n. No
composite example is known, and no proof that none exists. A single composite n with
w(n) ≡ 1 (mod n³) would settle the question.

The search in this directory works on a weaker congruence, **w(n) ≡ 1 (mod n)**. Any
counterexample must satisfy it as well. Unlike the conjecture, it has composite solutions that
are not prime powers. Three are known. They form [OEIS A228562](https://oeis.org/A228562), an
entry marked as wanting more terms. A fourth would be a new mathematical object, and the only
kind of number that could be a counterexample without being a prime power.

## Status of this directory (2026-12-16)

- **Frontier check: done.** It is a check of how far others have searched, not a full
  literature survey. The notes are in
  [`research_notes/Converse of Wolstenholme frontier check/sources.md`](research_notes/Converse%20of%20Wolstenholme%20frontier%20check/sources.md),
  where every claim carries a link and a label saying how it was checked.
- **Search program: written and tested.** It returns exactly the two solutions below 10^9
  that McIntosh published in 1995, and exactly the three below 2·10^10 that the OEIS records.
  See [The search](#the-search).
- **Search to 10^12: done on 2026-12-16, no new solution.** The three known solutions are the
  only ones below 10^12. See [Result](#result).
- **Chance model: tested.** By the model a new solution below 10^12 had a chance of about 7%.
  See [Odds of a new solution](#odds-of-a-new-solution).
- **Next step: not chosen.** The candidates are under [Open options](#open-options).

## Glossary

- **binomial(a, b).** The number of ways to choose b things out of a. binomial(4, 2) = 6.
  Papers write it as a over b in tall brackets.
- **w(n).** Short for binomial(2n − 1, n − 1). It is half of binomial(2n, n), the middle entry
  of row 2n of Pascal's triangle. Not standard notation everywhere, but several papers use it.
- **a ≡ b (mod m).** a and b leave the same remainder when divided by m.
- **Composite.** An integer greater than 1 that is not prime.
- **Prime power.** A prime multiplied by itself any number of times: 9 = 3², 125 = 5³.
- **Babbage's congruence.** w(p) ≡ 1 (mod p²) for every prime p ≥ 3 (1819).
- **Wolstenholme's theorem.** w(p) ≡ 1 (mod p³) for every prime p ≥ 5 (1862).
- **The converse, or Jones's conjecture.** If w(n) ≡ 1 (mod n³) then n is prime.
- **Wolstenholme prime.** A prime with w(p) ≡ 1 (mod p^4), one power more than the theorem
  gives. Only 16843 and 2124679 are known.
- **Base-p digits.** Writing a number with p symbols instead of ten. In base 29,
  937 = 1·29² + 3·29 + 9, so its digits are 1, 3 and 9.
- **Carry.** What happens in column addition when a column sums past the base. Adding n to
  itself in base p carries exactly when some digit of n is larger than (p − 1)/2.
- **Lucas's theorem.** binomial(a, b) modulo a prime p is the product of the binomials of the
  base-p digits of a and b, column by column.
- **Kummer's theorem.** The power of p dividing binomial(a + b, a) is the number of carries
  when a and b are added in base p.
- **Digit rule.** The two theorems combined, for w(n). See the next section.
- **G(p).** In the search, the set of m with w(m) ≡ 1 (mod p). Its elements are "members".
- **OEIS.** The On-Line Encyclopedia of Integer Sequences. Entries have numbers like A228562.
  Comments in it are signed and dated but not refereed.
- **Refereed.** Published in a journal after review by independent experts.
- **Chance model.** Treating a remainder as if it were picked at random, to estimate how many
  solutions to expect. It predicts counts. It proves nothing.

## Basic structure of a solution

- **A counterexample satisfies the weaker congruence.** If w(n) ≡ 1 (mod n³) then
  w(n) ≡ 1 (mod n). So a composite counterexample is either a prime power or a term of A228562.
- **It is odd.** w(n) is odd only when n is a power of 2. So an even n that is not a power of
  2 fails already modulo 2, and the powers of 2 are prime powers.
- **The digit rule.** Let p be an odd prime and write n in base p. Then w(n) ≡ 1 (mod p)
  exactly when every digit d is at most (p − 1)/2 and the product of binomial(2d, d) over the
  digits is ≡ 2 (mod p). A solution n must pass this for every prime p that divides it.
- **Prime powers pass for free.** The square of any odd prime and the cube of any prime ≥ 5
  satisfy w(n) ≡ 1 (mod n). That is why only the solutions that are not prime powers are of
  interest, and why A228562 leaves prime powers out.
- **Two primes.** n = p·q with p < q is a solution exactly when q divides w(p) − 1 and p
  divides w(q) − 1. The first forces q > 2p. The second is the digit rule for q in base p.
- **The three known solutions** all have two prime factors:

  | n | p · q | q in base p |
  |---|---|---|
  | 27173 | 29 · 937 | digits 1, 3, 9 |
  | 2001341 | 787 · 2543 | digits 3, 182 |
  | 16024189487 | 69239 · 231433 | digits 3, 23716 |

  None of them satisfies the congruence modulo n², let alone n³.

## What is known

The conjecture is open as of December 2026. Sources, and what was and was not checked, are
in the [notes](research_notes/Converse%20of%20Wolstenholme%20frontier%20check/sources.md).

### The conjecture itself: w(n) ≡ 1 (mod n³)

| Year | Who | Result | Standing |
|---|---|---|---|
| 1819 | Babbage | true modulo p² for every prime p ≥ 3 | classical |
| 1862 | Wolstenholme | true modulo p³ for every prime p ≥ 5 | classical |
| by 1995 | J. P. Jones | conjecture: no composite n | recorded in Guy's problem book (B31), per McIntosh |
| 1995 | McIntosh | no composite solution below 10^9 | refereed; still the figure quoted in 2010 and 2018 |
| 2001 | Trevisan, Weber | no even n | refereed; not read here |
| 2008 | Helou, Terjanian | no solution in many infinite families of composite n | refereed; not read here |
| 2018 | Hussein | no solution of the form m·p^k under a condition on m and p | preprint; abstract only |
| 2026 | this directory | no composite solution below 10^12 | not refereed; see [What the result means](#what-the-result-means-for-the-conjecture) |

### The weaker congruence: w(n) ≡ 1 (mod n), n not a prime power

| Year | Who | Result | Standing |
|---|---|---|---|
| 1995 | McIntosh | below 10^9 only 29·937 and 787·2543; "beyond this range" one more, 69239·231433 | refereed; reproduced here |
| 2010 | Broughan, Luca, Shparlinski | such n are rare: at most x·exp(−(0.707… + o(1))·√(log x · log log x)) of them up to x | refereed |
| 2013 | Fröhlich | OEIS A228562 lists the three | OEIS record |
| 2022 | Wikipedia | "only three … up to 10^12" | no source given |
| 2023 | Alekseyev | no other term below 2·10^10 | signed OEIS comment; reproduced here |
| 2026 | this directory | no other term below 10^12 | not refereed; code, tests and output are here |

Whether there are infinitely many such pairs of primes is an open question. Hussein (2018)
attributes it to Helou and Terjanian's paper.

### Modulo n²

| Year | Who | Result | Standing |
|---|---|---|---|
| 1995 | McIntosh | p² is a solution exactly when p is a Wolstenholme prime; below 10^9 the only composite solution is 16843² | refereed |
| 1995 | McIntosh | conjecture: the solutions are the odd primes and the squares of Wolstenholme primes | conjecture |
| 2007 | McIntosh, Roettger | no third Wolstenholme prime below 10^9 | refereed; not read here |
| 2021 | Booker, Hathi, Mossinghoff, Trudgian | none up to 10^11 | abstract only |

McIntosh's chance argument predicts about ln ln x Wolstenholme primes up to x, so infinitely
many, but very thinly spread.

## The search

Code and output are in [`search/`](search/).

| File | What it is |
|---|---|
| `wolstenholme.py` | Exact arithmetic: the digit rule, w(n) modulo prime powers, and the final yes-or-no on any n. Written to be easy to check, not fast. |
| `solution_search.py` | The search. |
| `chance_model.py` | The chance model and a test of it. |
| `test_*.py` | 58 tests. Run them with `python3 -m unittest` inside `search/`. |
| `results/` | Output of the runs quoted below. |

Everything is plain Python 3 with no outside packages.

### Method

Testing every n up to 10^12 one at a time is out of reach. The search lists candidates
directly instead.

1. For an odd prime p, the digit rule says exactly which m have w(m) ≡ 1 (mod p). Call that
   set G(p). Its members can be written down digit by digit: choose all digits but the last,
   and a table lookup gives the last digits that make the product come out to 2.
2. Every solution n lies in G(p) for each prime p dividing it. Sort the prime factors of n,
   with repeats, from the smallest up.
   - **Two prime factors, n = p·q.** Then q is a member of G(p), and q divides w(p) − 1. The
     program keeps w(p) as an exact integer and tests each member with one division.
   - **Three or more.** Let s be the smallest and p the next. Then m = n/p is a member of
     G(p) and s divides it, with s ≤ p and s·p² ≤ n. The program looks for such an s by trial
     division.
3. In both cases m > 2p, so only primes p up to about √(N/2) are needed for a bound N.
4. Every test on the way is a necessary condition, so no solution is lost. Each survivor
   then gets an exact verdict from `wolstenholme.is_solution`, which factors n completely and
   checks the congruence modulo every prime power in it.

The cost is the tables: about p/2 steps for each prime p, which adds up to roughly N/(4·ln N).

### Checks

- **Against exact integers.** For every n ≤ 30,000 the verdict equals the one from computing
  w(n) outright. The digit rule, the prime-power arithmetic and the member lists are each
  tested against brute force as well.
- **Against published results.** The search returns exactly McIntosh's two solutions below
  10^9 and exactly the OEIS's three below 2·10^10.
- **Every route exercised.** All known solutions have two prime factors, so they test only
  the first case of step 2. To test the second, the program can search for a weaker
  property: w(n) ≡ 1 modulo each prime factor of n, ignoring repeats. Below 2,100,000 that has
  seven examples, among them 333 = 3²·37, 30899 = 11·53² and 61479 = 3^5·11·23. The search
  finds exactly the seven that brute force finds.
- **Nothing guessed.** If the exact arithmetic cannot decide a case, the run reports it as
  undecided instead of dropping it. The first run to 2·10^10 reported two (n = 37^4·4567 and
  n = 11^6·7283). Both are now decided by testing a smaller power of the prime first, and a
  test keeps them decided.
- **A tally.** See [Chance tally](#chance-tally).

### Result

Runs of 2026-12-16, on three cores of a four-core machine. The output is in
[`search/results/`](search/results/).

| Bound N | Primes p examined | Members listed | Exact verdicts | Undecided | Solutions found | Time |
|---|---|---|---|---|---|---|
| 10^9 | 2,501 | 1,761,993 | 125,382 | 0 | 2 | 2 s |
| 2·10^10 | 9,591 | 18,692,150 | 1,058,820 | 0 | 3 | 33 s |
| 10^12 | 57,083 | 461,091,933 | 16,176,556 | 0 | 3 | 24 min |

**Below 10^12 the only solutions are the three already known:**

- 27173 = 29 · 937
- 2001341 = 787 · 2543
- 16024189487 = 69239 · 231433

So a fourth term of A228562, if there is one, is larger than 10^12.

What stands behind this, and what does not:

- Up to 2·10^10 the answer equals the published one, which comes from two earlier searches by
  other people.
- From 2·10^10 to 10^12 there is nothing in print to compare with, except the unsourced
  Wikipedia sentence, which says the same. For that stretch the result rests on this one
  program, its tests and the tally below.
- It is one run of one program, and it has not been refereed.

### What the result means for the conjecture

A composite counterexample n ≤ 10^12 would be one of two kinds.

- **Not a prime power.** Then it is one of the three solutions above, and none of them
  satisfies the congruence even modulo n².
- **A prime power p^k with k ≥ 2.** The search skips these, so they are covered separately:
  - p ≥ 5. Jacobsthal's congruence gives w(p^k) ≡ w(p^(k−1)) (mod p^(3k)). Applied step by
    step, a counterexample p^k forces w(p) ≡ 1 (mod p^6). Then p is a Wolstenholme prime, and
    p < 10^6. McIntosh found only 16843 in that range, and w(16843) is not 1 modulo 16843^5
    (recomputed here, along with the same fact for 2124679).
  - p = 3 and p = 2. Checked directly: w(3^k) ≡ 10 (mod 243) for every 3^k from 9 up to
    10^12, and w(2^k) ≡ 35 (mod 64) for every 2^k from 4 up to 10^12.

So the converse of Wolstenholme's theorem holds for every n ≤ 10^12. The published figure is
10^9, from 1995. Putting the pieces together this way is my own step, not taken from a paper.
It leans on Jacobsthal's congruence as stated in Meštrović's survey and on McIntosh's list of
Wolstenholme primes below 2·10^8. The same argument applied to Alekseyev's bound already gives
2·10^10, though I found nobody who says so.

### Chance tally

If the product in the digit rule behaves like a random remainder, the number of members of
G(p) in a range is the number of m with allowed digits divided by p − 1. That count is exact
and cheap, so the run prints it next to the number of members it found. A search that skipped
part of its work would show a shortfall here.

From the run to 10^12:

| Digits of p | Primes | Members found | Model | Ratio |
|---|---|---|---|---|
| 1 | 3 | 51,952,557 | 51,840,085.8 | 1.0022 |
| 2 | 21 | 244,276,220 | 245,178,566.5 | 0.9963 |
| 3 | 143 | 132,389,639 | 132,352,472.9 | 1.0003 |
| 4 | 1,061 | 27,971,174 | 27,966,959.9 | 1.0002 |
| 5 | 8,363 | 4,192,450 | 4,187,842.1 | 1.0011 |
| 6 | 47,492 | 309,893 | 310,480.8 | 0.9981 |
| all | 57,083 | 461,091,933 | 461,836,408.0 | 0.9984 |

Every row is within half a percent. The model is not exact, least of all for small p, where
the product takes few different values, so small differences are expected.

The run also counts "hits": odd members m, prime to p, that divide w(p) − 1. The model gives
each a chance of 1/m. It expects 3.27 hits below 10^12, and the run found 3. They are the
three solutions.

## Odds of a new solution

Before starting I estimated the chance of a fourth solution below 10^12 at about 1 in 3.
That estimate was too high. It gave each pair of primes p < q a chance of 1/(p·q). The digit
rule changes that: q must exceed 2p, and p divides w(q) − 1 only if every base-p digit of q
is small, which already fails for three quarters or more of the candidates.

The corrected model, for n = p·q:

- q divides w(p) − 1 with chance 1/q, for q > 2p;
- p divides w(q) − 1 with chance 1/(p − 1), once the digits of q allow it.

Each half was tested on all 23.5 million pairs of primes with 5 ≤ p ≤ 2000 and
2p < q ≤ 10^6 (`results/chance_model.txt`):

| Condition | Found | Model |
|---|---|---|
| q divides w(p) − 1 | 203 | 202.1 |
| p divides w(q) − 1 | 16,954 | 16,402.5 |

What the model then predicts for solutions with two prime factors:

| Range of n | Expected number | Chance of at least one |
|---|---|---|
| up to 2·10^10 | 0.61 | three are known |
| 2·10^10 to 10^12 | 0.069 | 6.6% (none found) |
| 10^12 to 10^13 | 0.037 | 3.6% |
| 10^12 to 10^14 | 0.071 | 6.8% |
| 10^12 to 10^15 | 0.103 | 9.8% |
| 10^12 to 10^16 | 0.133 | 12.5% |

Two cautions.

- **The model undercounts the known solutions.** It expects 0.61 below 2·10^10 and there are
  three. If the model is right, that much luck has a chance of about 1 in 40. So either the
  three were lucky, or the two conditions are linked in some way the model misses, and the
  true odds are higher than the table says. Three data points cannot tell these apart. If the
  known count is the better guide, the chances in the table could be up to five times larger.
- **Solutions with three or more prime factors** are not in the table. My rough estimate, done
  by hand and not computed in this directory, puts them well below the two-prime ones. The
  search covers them all the same.

## Open options

Nothing here has been started.

- **Search further with the same program.** 10^13 would take about 3 to 4 hours on three
  cores, estimated from the run above and not measured. By the model the chance of a new
  solution in that stretch is 3.6%.
- **Move the inner loop to C.** Nearly all the time goes into building one table per prime.
  My estimate, not yet tested, is that C would run that loop on the order of a hundred times
  faster, which would put 10^14 within an hour or so and 10^15 or 10^16 within a night or a
  few days. The Python version would stay as the reference the C is checked against. Chance
  by the model: 6.8% to 10^14, 12.5% to 10^16.
- **Settle small primes for good.** For a small prime p, w(p) − 1 can be factored completely,
  which gives every solution p·q for that p with no bound on n. For p ≤ 17 this is immediate,
  since p·(w(p) − 1) is below 2·10^10.
- **The even neighbours.** OEIS A328497 also has the even term 418 = 2·11·19, which satisfies
  binomial(2n, n) ≡ 2 (mod n). The same method would search for more of those.
- **Report the bound.** A328497 carries the 2·10^10 comment. A note that nothing new exists
  below 10^12 could be offered to the OEIS, which also asks for the program behind it.
- **Stop here.** The three known solutions stand, and the bound is 50 times further out than
  the one in print.
