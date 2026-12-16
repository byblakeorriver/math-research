# Lehmer's totient question still stands after 94 years

No composite number n is known for which φ(n) divides n − 1, and nobody has proved that none exists: the question D. H. Lehmer asked in 1932 is **still open in December 2026**. What has been proved is how constrained a counterexample must be. It must be odd, a product of distinct primes and a Carmichael number; it needs **at least 14 prime factors** by the last refereed result (1980) and at least 15 by three unrefereed computations (1997, 2004, 2006); and it must exceed **10^30**. Counterexamples are also provably rare: at most x^(1/2)/(log x)^(1/2+o(1)) of them lie below x, and the exponent 1/2 has not moved since 1977. The newest work is three months old: self-published, AI-assisted projects from autumn 2026 claim **at least 16 prime factors** and no counterexample below **10^52**, and one reports a machine-checked Lean proof for 10^34; none of it has been refereed or independently repeated. For this project that changes the target: a search of 15 prime factors is no longer new ground, but it would be the first independent check of the only claim, while 16 prime factors is beyond every published method on a single machine.

Notation used below: φ is Euler's totient function, K is the number of different primes dividing n (papers write ω(n)), and k = (n − 1)/φ(n) is the quotient, which papers also call the index or M. The [README](../README.md#glossary) has a glossary. Survey date: 2026-12-16.

## Lehmer asked a question, and one line of algebra shapes every answer

Lehmer's paper "On Euler's totient function" studied the equation k·φ(n) = n − 1. Every prime satisfies it with k = 1. For composite n he wrote: "One is tempted to believe the stronger statement that (1) has no composite solutions … We have not been able to establish this, however. The proof of the nonexistence of composite solutions of (1) seems about as remote as the proof of the nonexistence of odd perfect numbers" ([Lehmer 1932](https://doi.org/10.1090/S0002-9904-1932-05521-5)). He **never used the word "conjecture"**; that label is a later convention, used by Guy's problem book and many papers, while Pomerance and the zbMATH reviews say he "asked". What he proved, by hand, is that a composite solution is a product of **at least seven distinct odd primes**.

Everything known about the shape of a counterexample follows from rewriting the equation as n − k·φ(n) = 1. Any number dividing both n and φ(n) would divide 1, so n and φ(n) share no factor. That makes n odd and squarefree, and it means no prime factor of n is one more than a multiple of another; papers call such a set of primes "normal". It also makes n a Carmichael number, a composite that passes Fermat's primality test for every base, which Lehmer noted using the example 561 = 3·11·17. Dividing the equation by φ(n) gives the form every search uses: the product of p/(p − 1) over the prime factors of n equals **k + 1/φ(n)**, so it must land above a whole number by an amount that is astronomically small.

Two further facts cut the problem down to one case. If 3 divides n then k leaves remainder 1 when divided by 3, so k is at least 4; this is due to Schuh in 1944 ([zbMATH review](https://zbmath.org/?q=an:0028.34401)). And a quotient of 3 or more needs a great many primes: more than 32 by Lehmer, and at least 1,991 by Hagis in 1988, as reported in [Grytczuk and Wójtowicz 2003](https://doi.org/10.3792/pjaa.79.136). So **any counterexample with fewer than 1,991 prime factors has k = 2 and is not divisible by 3**: it satisfies n = 2·φ(n) + 1 with smallest prime factor at least 5. That is the only case the unconditional searches need to treat.

## The prime-factor bound reached 14 in 1980 and 15 without a referee

The lower bound on the number of prime factors moved in two phases. Hand arguments took it from 7 to 11. Computers took it to 13, 14 and 15, and the last step was never published in a refereed journal.

| Year | Who | Prime factors | Size of n | How | Standing |
|---|---|---|---|---|---|
| 1932 | Lehmer | at least 7 | | by hand | refereed; paper read |
| 1944 | Schuh | at least 11 | | by hand | proof faulty according to Lieuwens; the zbMATH review says 12 |
| 1970 | Lieuwens | at least 11 | | by hand | first correct proof; read in his 1971 thesis |
| 1977 | Kishore | at least 13 | | computation | refereed; zbMATH review only |
| 1980 | Cohen, Hagis | at least 14 | above 10^20 | computer | refereed; zbMATH reviews only |
| 1997 | Wong | at least 15 | | Maple, under 3 days | examined MSc thesis; read |
| 2004 | Renze | at least 15 | above 10^26 | Mathematica notebook | unrefereed; read |
| 2006 | Pinch | at least 15 | above 10^30 | his Carmichael-number code | conference poster; read |
| 2026 | Bhattacharjee | at least 16 | above 10^35 | C programs, AI-assisted | self-published; no replication |
| 2026 | repository irreg/lehmer-bound | at least 15 | above 10^34 (Lean), 10^52 (C) | AI agents | self-published; unreviewed |

Sources for the table: [Lehmer 1932](https://doi.org/10.1090/S0002-9904-1932-05521-5); [Schuh, zbMATH](https://zbmath.org/?q=an:0028.34401); [Lieuwens, thesis pp. 31–35](https://repository.tudelft.nl/file/File_f16ed759-85d8-4fac-bb6a-cd8d6f7feb7a); [Kishore, zbMATH](https://zbmath.org/?q=an:0342.10006); [Cohen–Hagis, zbMATH](https://zbmath.org/?q=an:0436.10002) with the size bound in [Hagis's own review of a later paper](https://zbmath.org/?q=an:0585.10004); [Wong 1997](https://summit.sfu.ca/_flysystem/fedora/sfu_migrate/7394/b18771816.pdf); [Renze 2004](https://library.wolfram.com/infocenter/MathSource/5483/); [Pinch 2006](https://antsmath.org/ANTSVII/Poster/Pinch_Poster3.pdf); [Bhattacharjee 2026](https://github.com/anaxia-research/eLhmr/releases/download/v1.11.0/lehmer-totient.pdf); [irreg/lehmer-bound](https://github.com/irreg/lehmer-bound).

The hand era stopped at 11 for a reason that a short computation makes visible. Using only "the primes form a normal set" and "the product of p/(p − 1) must exceed 2", the best ten admissible primes starting from 5 reach 1.9933 and the best eleven reach 2.0176. So the inequality alone can never prove more than 11; this repository's [`search/conditional_bounds.py`](../search/conditional_bounds.py) reproduces that limit. Going further means solving the exact equation, prime set by prime set, which is what Kishore, Cohen and Hagis, and everyone after them did by machine.

The three sources for 15 deserve separate weight. **Wong's 1997 thesis is the earliest and best documented**: it describes the method, prints the Maple code, and reports the run (29,631 sets of twelve primes, under three days on 1997 workstations), yet the later papers we read credit Renze or Pinch, not Wong. Renze's notebook reports 5,610 seconds for 14 primes; one of our researchers read its code as skipping 733 of those 29,631 sets through an off-by-one in a prime range, an analysis made without running Mathematica. Pinch's note exists only as a one-page abstract saying 10^28 and a poster saying 10^30, with no method details or timings ([abstract](https://antsmath.org/ANTSVII/Poster/Pinch_3_Abstract.pdf), [poster](https://antsmath.org/ANTSVII/Poster/Pinch_Poster3.pdf)). The bound itself is well supported: it has now been found at least five times with different code, including by the pure-Python search in this repository, which covers every case up to 14 prime factors in 4.6 seconds.

Side conditions give far larger bounds, because they thin out the primes that are allowed.

| If… | Then n has | Who | Recomputed here |
|---|---|---|---|
| 3 divides n | more than 212 prime factors, n > 5.5·10^570 | Lieuwens 1970 | his method gives 214 |
| 3 divides n | at least 1,850 | Subbarao, Siva Rama Prasad 1985 | the printed proof supports 915 |
| 3 divides n | at least 298,848, n > 10^1,937,042 | Hagis 1988 | **yes, exactly** |
| 3 divides n | at least 40,000,000, n > 10^360,000,000 | Burcsi, Czirbusz, Farkas 2011 | no |
| k ≥ 3 | at least 1,991, n > 10^8,171 | Hagis 1988 | **yes, exactly** |
| smallest prime factor ≥ 7 | at least 26 | Wall 1980 | **yes, exactly** |

Sources: [Lieuwens, thesis](https://repository.tudelft.nl/file/File_f16ed759-85d8-4fac-bb6a-cd8d6f7feb7a); [Subbarao and Siva Rama Prasad 1985](https://doi.org/10.1216/RMJ-1985-15-2-609); [Hagis 1988, zbMATH](https://zbmath.org/?q=an:0668.10006) and [Grytczuk–Wójtowicz 2003](https://doi.org/10.3792/pjaa.79.136); [Burcsi, Czirbusz and Farkas 2011](https://ac.inf.elte.hu/Vol_035_2011/doi/043_35.pdf); [Wall 1980](https://www.fq.math.ca/Books/Collection/wall.pdf). The mechanism is the same in every row. When 3 divides n, every other prime factor must be 2 more than a multiple of 3 and the product of p/(p − 1) has to exceed 4, and over so thin a set of primes that product grows very slowly. Branching on whether 5 also divides n gives Hagis's 298,848 to the last digit.

Recomputing the old figures turned up four slips, none of which changes the current bounds. Lieuwens's inequality first holds one step later than he states, and the product he displays is 5.6·10^569 rather than 5.5·10^570. The 1985 proof of 1,850 counts terms it skips; the product it describes contains 915 numbers. Wall's congruences for the cases 5 | n and 7 | n have the wrong sign. And MathWorld states Wall's hypothesis as "30 does not divide n", which is true of every odd number; the condition meant is that n is coprime to 30 ([MathWorld](https://mathworld.wolfram.com/LehmersTotientProblem.html)). I re-ran the first two computations and checked the third against Wall's printed page; the details are in [`classical_results.md`](../research_notes/Lehmer%20totient%20problem%20survey/classical_results.md).

## Autumn 2026: AI-assisted searches claim 16 prime factors and 10^52

Between 2011 and 2026 no computational paper on the problem appeared. Then several projects arrived within three months, all self-published and most built with AI coding tools.

The largest is Deep Bhattacharjee's. Its paper (version 1.11.0, 30 October 2026) states: "Let n be composite with φ(n) | n − 1. Then ω(n) ≥ 16. If (n − 1)/φ(n) ≥ 3, then ω(n) ≥ 20001, and if 3 | n, then ω(n) > 10^9", and separately n > 10^35 ([paper](https://github.com/anaxia-research/eLhmr/releases/download/v1.11.0/lehmer-totient.pdf)). Its declarations say "The programs were written and run, and the text was prepared, with the assistance of AI tools (Claude, Anthropic, and Codex, OpenAI); the author checked the proofs and takes responsibility for the content", and its archive record says "No journal submission, acceptance or full closure is asserted" ([Zenodo record](https://zenodo.org/records/23795673)). The second is the repository irreg/lehmer-bound, public since 6 December 2026. Its README reports a Lean 4 theorem, checked by the Lean kernel, that a counterexample exceeds **10^34**, a Lean theorem for 15 prime factors, and a C search finding nothing up to **10^52** in about 8.9 CPU-hours. It says of itself: "Produced by AI agents … Not yet reviewed by a human expert" and "The computation is not a formal proof; the Lean bound (10^34) is" ([README](https://github.com/irreg/lehmer-bound)). Further records claim much larger conditional bounds, for example an "exact minimum" of 100,470 primes when k ≥ 3 and more than 1.5·10^16 primes when 3 divides n ([Cornacchia](https://zenodo.org/records/24753839)), and at least 5,370 primes when k ≥ 3 ([Sulaiman](https://zenodo.org/records/24982370)). These efforts do not cite one another consistently and their figures have not been reconciled.

How far to trust the 16-prime claim can be stated precisely. **The outline of the search is confirmed three ways.** Wong's 1997 counts (730 prime sets for 13 prime factors, 29,631 for 14) reappear in the 2026 paper and in this repository's own search. One of our researchers rebuilt the 15-prime search tree from the rules in the paper and obtained its figures exactly: 55,125 sets of twelve primes and **33,865,004 final subproblems**. What no outside party has checked is the solving of those 33,865,004 subproblems, the programs, or the Lean files. Reference pages have not caught up either: Wikipedia and MathWorld (updated 15 December 2026) still give 14 ([Wikipedia](https://en.wikipedia.org/wiki/Lehmer%27s_totient_problem), [MathWorld](https://mathworld.wolfram.com/LehmersTotientProblem.html)).

All the searches share one design. They build normal sets of primes in increasing order and abandon a set as soon as the product of p/(p − 1) can no longer land just above 2. When two primes remain, the equation turns into (A·p − B)(A·q − B) = C for known integers A, B, C, so the last two primes come from the divisors of one number. Lehmer used that identity by hand in 1932, and Wong used it in 1997, factoring numbers such as one of 39 digits. The 2026 paper's advance is to find the relevant divisors without factoring, using the fact that they must lie in a known residue class; that is what turned 15 prime factors from Wong's estimate of "several decades" into a quarter of an hour. Searches bounded by size instead of by the number of primes are cheaper still, which is why the size bound has moved further than the prime-factor bound.

| Prime factors | Final subproblems | Reported cost |
|---|---|---|
| 13 | 730 | under 10 minutes on a 1997 server (Wong) |
| 14 | 29,631 | under 3 days in 1997 (Wong); 5,610 s in 2004 (Renze); 4.6 s here in 2026 |
| 15 | 33,865,004 | 13 to 45 minutes of processor time (Bhattacharjee, 2026) |
| 16 | about 9·10^13 (the paper's estimate) | not attempted |

The growth is not smooth: each step multiplies the work by about 40, then 1,100, then 2.7 million. Nearly all of it sits under a handful of "near miss" prime sets whose product of p/(p − 1) falls just short of 2. For 14 prime factors, eleven of the fifteen widest cases share the single prefix 5, 7, 13, 17, 19, 23, 37, 59, 67, 89, 173, whose product is within 8·10^−5 of 2 ([Bhattacharjee 2026](https://github.com/anaxia-research/eLhmr/releases/download/v1.11.0/lehmer-totient.pdf)). Extrapolating the 15-prime rate to 9·10^13 subproblems gives tens of CPU-years before allowing for larger numbers; that is our researcher's estimate, not a published one.

This repository's prototype fits into that picture as follows. It finds no solution with 14 or fewer prime factors. Its counts of prime sets (59, 716 and 29,395 for 12, 13 and 14 prime factors) are smaller than the published ones (61, 725 and 29,549) only because it prunes with a sharper bound: every set it examines is one of theirs, and each set it skips has at most two candidates and no solution. That comparison is now a unit test, [`search/test_against_published_searches.py`](../search/test_against_published_searches.py).

## Counting bounds have been stuck at the square root since 1977

The other line of work asks how many counterexamples there can be below x. Pomerance proved at most a constant times x^(2/3)(log log x)^(1/3) in 1976 and x^(1/2)(log x)^(3/4) in 1977 ([part I](https://math.dartmouth.edu/~carlp/PDF/paper12.pdf), [part II](https://math.dartmouth.edu/~carlp/PDF/paper15.pdf)). Thirty-four years of refinements changed only the power of the logarithm, ending with Luca and Pomerance in 2011: **at most x^(1/2)/(log x)^(1/2+o(1))** ([Luca–Pomerance](https://math.dartmouth.edu/~carlp/Lehmer0.5.pdf)). It took until 2008 to show that counterexamples are even rarer than perfect squares ([Banks, Güloğlu and Nevans](https://math.colgate.edu/~integers/i59/i59.pdf)). The conjectured truth is far smaller, at most x^(o(1)), but in Luca and Pomerance's words "we seem to be a long way from improving the exponent 1/2". These theorems have a built-in limit: they hold equally for φ(n) | n + 1, which does have solutions, so this family of methods cannot show that the set is empty.

The same 1977 paper gave the first bound in the other direction: a counterexample with K prime factors is less than K^(2^K). Burek and Żmija improved this in 2019 to n ≤ 2^(2^K) − 2^(2^(K−1)) ([arXiv:1806.11280](https://arxiv.org/abs/1806.11280)). So for each K the problem is finite, which is what makes an exhaustive search for a fixed K possible, but the window is hopeless to enumerate directly: for K = 15 it is 2^32768.

Every counterexample is a Carmichael number, and Carmichael numbers are now tabulated completely up to 10^25 ([OEIS A055553](https://oeis.org/A055553)). The tables add nothing here, because the smallest Carmichael number with 15 prime factors is already 6.55·10^24 ([OEIS A006931](https://oeis.org/A006931)). The Carmichael numbers produced by the standard construction can never be counterexamples, since their value of n/φ(n) stays below 2 ([Banks, Nevans and Pomerance 2009](https://math.dartmouth.edu/~carlp/Carmichael_giuga.pdf)), although a 2025 preprint shows Carmichael numbers exist with φ(n)/n as small as desired ([Larsen](https://arxiv.org/abs/2504.09056)). What no construction addresses is the exact requirement that n/φ(n) exceed an integer by 1/φ(n).

There is no published estimate of how many counterexamples to expect. Most authors expect none, but McNew and Wright wrote in 2015 that "there is currently some disagreement as to whether one should expect Lehmer numbers to exist at all" ([arXiv:1508.05547](https://arxiv.org/abs/1508.05547)). One structural fact is certain: any proof must use the primality of the factors. If the factors are allowed to be composite, solutions exist, for example 3·5·17·285·2507 ([Molnar and Singh](https://arxiv.org/abs/2409.17076)).

## Easier relatives have answers, and they go both ways

Changing the problem slightly produces solved cases, some with solutions and some without. The companion equation φ(n) | n + 1 has six composite solutions, 15, 255, 65535, 83623935, 4294967295 and 6992962672132095, all found by Lehmer in 1932, and **no further solution of 2·φ(n) = n + 1 exists below 10^31** ([OEIS A050474](https://oeis.org/A050474)). Weakening the condition to φ(n) | (n − 1)^2 gives solutions starting 561, 1105, 1729 ([OEIS A173703](https://oeis.org/A173703)); whether there are infinitely many is open, although for every exponent 3 or more it is proved ([McNew and Wright](https://arxiv.org/abs/1508.05547)).

Moving the question to other settings also splits. For polynomials over a finite field with q elements the analogue is completely solved: non-irreducible solutions exist exactly when q is 2 or 3 ([Ji and Qin](https://arxiv.org/abs/1312.3107)). For the Jordan totient, a higher-power version of φ, only primes work ([zbMATH review](https://zbmath.org/?q=an:0585.10004)). A version for finite groups turns out to be equivalent to the original problem ([Tărnăuceanu](https://arxiv.org/abs/2110.13318)). The unitary-totient version, which would imply Lehmer's, is open ([Subbarao 1998](https://publi.math.unideb.hu/paper/451/download/10_5486_PMD_1998_2029.pdf)), and so is Deaconescu's variant, where a 2025 paper raised the bound to at least 17 prime factors ([Mandal](https://arxiv.org/abs/2507.02930)).

Within the original problem, whole families of numbers have been excluded: no Fibonacci number ([Luca 2007](https://zbmath.org/?q=an:1112.11007)), no Lucas or Pell number (Faye and Luca, [Lucas](https://arxiv.org/abs/1508.05709) and [Pell](https://arxiv.org/abs/1510.00638)), no Cullen number ([Grau Ribas and Luca](https://arxiv.org/abs/1103.3578)), and no repunit in any base up to 1000 ([Cilleruelo and Luca](https://zbmath.org/?q=an:1266.11095)) is a counterexample.

Claimed solutions should be read with care. Our researcher found eight claimed proofs and one claimed disproof between 2016 and 2026. None appeared in a journal, and four were withdrawn by their authors for errors, including [Xiao 2017](https://arxiv.org/abs/1711.08313) and [Zriaa 2023](https://arxiv.org/abs/2302.07368). The claimed disproof asserts that a composite solution exists without exhibiting one, and by our researchers' check its key lemma contradicts the Luca–Pomerance theorem ([Agama](https://arxiv.org/abs/2003.13055)). Wikipedia, MathWorld and the Erdős Problems site all still list the problem as open ([Erdős Problem 828](https://www.erdosproblems.com/828)).

## What is settled, what is only claimed, and what nobody has done

| Statement | Standing in December 2026 |
|---|---|
| A counterexample exists, or does not | open |
| At least 14 prime factors | proved in a refereed paper (1980) |
| At least 15 prime factors | found by three unrefereed searches, repeated in 2026 and in this repository; a Lean proof is claimed |
| At least 16 prime factors | one self-published search (October 2026); never repeated |
| At least 17 prime factors | not attempted; about 9·10^13 subproblems |
| n > 10^30 | a 2006 poster with no write-up |
| n > 10^34 | Lean proof claimed (December 2026); unreviewed |
| n > 10^35 and n > 10^52 | two self-published computations with different methods; unreviewed |
| 3 divides n: at least 4·10^7 prime factors | refereed (2011); much larger 2026 claims are unreviewed |
| k ≥ 3: at least 1,991 prime factors | Hagis 1988, recomputed here; larger 2026 claims are unreviewed |
| Number of counterexamples below x | at most x^(1/2)/(log x)^(1/2+o(1)) (2011) |

This survey has limits that bear on the table. Five classical papers are not online (Schuh 1944, Lieuwens's 1970 article, Kishore 1977, Cohen and Hagis 1980, Hagis 1988), so their results rest on zbMATH reviews, Lieuwens's thesis and later papers. MathSciNet was not available. The 2026 projects were read, not run: nobody on this project has executed their programs or checked their Lean files.

## Conclusion

The state of the problem changed in 2026 in a way that matters more for a newcomer than any single bound. For fifteen years the computational frontier sat untouched; then, within three months, AI-assisted projects claimed every target a single machine can reach: 15 prime factors, the size bound up to 10^52, and the conditional bounds. What is scarce now is verification. The 16-prime claim rests on one project's programs, yet its search outline can be regenerated in seconds and compared number for number, so an independent implementation has a clear checkpoint (33,865,004 subproblems) and a clear result: the first outside confirmation, or a discrepancy.

New ground, by contrast, needs a new idea. Sixteen prime factors is out of reach because of a few explicit near-miss prime sets, not because of the bulk of the search, so the opening is a method for those sets and not more hardware. A counterexample with exactly 16 prime factors, if the 2026 paper's own bounds hold, would lie between 10^35 and 2^512. The same lesson applies to the seventeen neighbouring problems in [`sibling_problems.md`](../research_notes/Lehmer%20totient%20problem%20survey/sibling_problems.md): their frontiers should be re-checked on GitHub and Zenodo, not only arXiv, before any is chosen, because that is where this year's work appeared and an ordinary search by name misses it. One of them has already moved: Deaconescu's problem went from 7 to 17 prime factors in 2025.
