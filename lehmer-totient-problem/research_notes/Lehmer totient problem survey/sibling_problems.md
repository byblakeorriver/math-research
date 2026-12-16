# Sibling problems of Lehmer's totient problem: open number-theory problems that a single explicit integer would settle

> Reviewer's note, 2026-12-16. These notes were read in full and spot-checked: the recent arXiv
> preprints cited here exist with the stated authors and titles; OEIS A050474, A203966 and
> A389878 say what is quoted; both solutions of Subbarao's congruence were recomputed.
>
> One correction. Section 8 says Deaconescu's problem has no bound beyond seven prime factors
> and no numerical frontier. A 2025 paper (S. Mandal, Annals of West University of Timisoara
> 61, [arXiv:2507.02930](https://arxiv.org/abs/2507.02930)) proves at least 17 prime factors
> and n > 5.86·10^22; see `variants_and_recent_work.md`, section 4. Read the tractability
> ranking for that problem (tier 1, item 4, and project D) with this in mind.
>
> One caution. In late 2026 several stale frontiers in this area were claimed by self-published
> projects on GitHub and Zenodo that an arXiv search does not find. Re-check any problem
> below on those sites before starting work on it.

Scope note. All web checks were made on 2026-12-13; "no newer record found" means my searches on that date found none. Every factual bullet carries a source link and one of three labels:

- **[P]** verified in primary source (I read the statement in the paper or preprint text, or on the computing project's own page or data file)
- **[A]** verified in review/abstract (an abstract, a survey, or a later paper quoting the result)
- **[S]** reported by secondary source only (Wikipedia, MathWorld, an OEIS comment relaying someone else's work, or a search-engine rendering of a page I could not open)

Preprints from 2025 and 2026 are labelled [P] when I read them, but they are unrefereed unless a journal is named.

## Key question 1: For each selected problem, what is the precise statement, the status as of December 2026, and the best verified search bound with its method and reference?

### Takeaway

Seventeen problems made the catalogue, and their frontiers span from very low (Grimm's conjecture at 1.9×10^10 since 2006, the converse of Wolstenholme's theorem at 10^9 since 1995) to hopeless (Carmichael at 10^(10^10), Erdős–Moser at 10^(10^9)). The field moved in 2024 to 2026: three problems of exactly this type were settled by one integer each (Subbarao's congruence, Ankeny–Artin–Chowla, Mordell's Pellian conjecture), and records moved for quasiperfect numbers (10^90), friends of 10 (at least 11 prime factors), and Gilbreath's conjecture (1.5×10^15).

### Cited Findings

#### Precedents: three problems of this type fell to a single integer in 2024 and 2025

- **Subbarao's problem (Guy B37, the same section as Lehmer's totient problem) is solved.** Subbarao (1974) asked whether any composite n > 4 satisfies φ(n)·τ(n) + 2 ≡ 0 (mod n), where τ counts divisors; he knew only n = 4 "up to 100,000" and proved any larger solution is squarefree. **[P]** — [Subbarao, Pacific J. Math. 52 (1974)](https://msp.org/pjm/1974/52-1/pjm-v52-n1-p26-p.pdf)
- Max Alekseyev entered the solution m = 25643985470955911102 = 2·61·67·6803·29027·15887233 in the OEIS on 2025-10-18, with 64·φ(m) + 2 = 31·m. The entry also records Robert Gerbicz's odd solution 2920753547351330241632880335 = 5·17·59·173·487·49363·140038472634953, and cites Guy section B37. **[P]** — [OEIS A389878](https://oeis.org/A389878)
- I re-verified both solutions myself by factoring and evaluating φ·τ + 2 modulo m (quotients 31 and 94). This is my own computation, not a published check. — [OEIS A389878](https://oeis.org/A389878)
- Subbarao's other congruence, nσ(n) ≡ 2 (mod φ(n)), was never open: his Theorem 1 proves the only composite solutions are 4, 6 and 22. **[P]** — [Subbarao 1974](https://msp.org/pjm/1974/52-1/pjm-v52-n1-p26-p.pdf); [OEIS A002270](https://oeis.org/A002270)
- **Ankeny–Artin–Chowla conjecture is false.** The prime p = 331914313984493 is a counterexample (p divides y in the fundamental unit x + y(1+√p)/2). The conjecture had been verified to 2×10^11 by 2003, then to 1.5×10^12 (2023) and 5.325×10^13 (2024) by Reinhart, without independent double check. **[P]** — [Reinhart, arXiv:2410.21864](https://arxiv.org/abs/2410.21864)
- **Mordell's Pellian equation conjecture is false**, with counterexample d = 39028039587479. **[P]** — [Reinhart, arXiv:2404.03038](https://arxiv.org/abs/2404.03038)

#### 1. Giuga's conjecture and the Agoh–Giuga conjecture

- (1) Statement: n is prime if and only if 1^(n−1) + 2^(n−1) + … + (n−1)^(n−1) ≡ −1 (mod n). Agoh's equivalent form is: p is prime if and only if p·B_(p−1) ≡ −1 (mod p). **[S]** — [Wikipedia, Agoh–Giuga conjecture](https://en.wikipedia.org/wiki/Agoh%E2%80%93Giuga_conjecture)
- (2) Posed by Giuseppe Giuga in 1950; the Bernoulli form is credited to Takashi Agoh (1995). **[S]** — [Wikipedia, Agoh–Giuga conjecture](https://en.wikipedia.org/wiki/Agoh%E2%80%93Giuga_conjecture)
- (3) Settling object: a composite n that is both a Carmichael number and a Giuga number, meaning every prime p | n satisfies p | (n/p − 1) and (p − 1) | (n/p − 1). **[P]** — [Borwein, Maitland, Skerritt 2013](https://carmamaths.org/jon/giuga2013.pdf)
- (4) Best bound: any counterexample is odd, squarefree, has at least 4,771 prime factors and exceeds 10^19,907 (so at least 19,908 digits), established 2013. The 1996 bound was 3,459 primes and more than 10^13,886. **[P]** — [Borwein, Maitland, Skerritt 2013](https://carmamaths.org/jon/giuga2013.pdf)
- (4, conflict) Wikipedia also reports a 2001 result of Sorini that a counterexample exceeds 10^36067. The 2013 paper presents its 19,908 digits as improving the 1996 bound and does not mention Sorini, so I treat 19,908 digits as the verified record. **[S]** — [Wikipedia, Agoh–Giuga conjecture](https://en.wikipedia.org/wiki/Agoh%E2%80%93Giuga_conjecture)
- (5) Constraints: Giuga numbers are squarefree; all known ones are even; an odd one needs at least 14 prime factors; thirteen are known and the list is complete for 8 or fewer prime factors. **[S]** — [Wikipedia, Giuga number](https://en.wikipedia.org/wiki/Giuga_number); the 8-factor completeness is Fred Schneider's own 2006 report **[P]** — [OEIS A007850](https://oeis.org/A007850)
- (6) Method: not exhaustive testing. A pruned tree over "normal" sets of primes yields j_d, the least number of primes a counterexample needs at depth d; the record is j_311 = 4,771. The tree grows exponentially. **[P]** — [Borwein, Maitland, Skerritt 2013](https://carmamaths.org/jon/giuga2013.pdf)
- (6) Cost: run on a 2.8 GHz quad-core i7 with 16 GB RAM; the last stretch took about six extra days and wrote a 120 GB file; memory trouble returned near depth 308. **[P]** — [Borwein, Maitland, Skerritt 2013](https://carmamaths.org/jon/giuga2013.pdf)
- (7) Tractability judgment (mine): the hardware class is modest, but exponential growth means a 4-core machine buys only a few more depths (roughly 30 digits per depth). Finding a counterexample by search is hopeless.
- (8) OEIS: [A007850](https://oeis.org/A007850) (Giuga numbers), [A002997](https://oeis.org/A002997) (Carmichael numbers). Guy section not verified in this pass.

#### 2. Carmichael's totient function conjecture

- (1) Statement: no value of φ is taken exactly once, i.e. the number A(f) of solutions of φ(x) = f is never 1. **[S]** — [Wikipedia](https://en.wikipedia.org/wiki/Carmichael%27s_totient_function_conjecture)
- (2) Carmichael, 1907 (as a claimed theorem) and 1922 (as a conjecture); Guy B39. **[S]** — [Wikipedia](https://en.wikipedia.org/wiki/Carmichael%27s_totient_function_conjecture)
- (3) Settling object: one n whose totient is shared by no other integer.
- (4) Best bound: if A(m) = 1 then m ≥ 10^(10^10) (Ford, published 1998). Earlier bounds were 10^37 (Carmichael), 10^400 (Klee) and 10^(10^7) (Schlafly and Wagon). **[P]** for Ford — [Ford, arXiv:1104.3264](https://arxiv.org/abs/1104.3264); **[S]** for the earlier ones — [Wikipedia](https://en.wikipedia.org/wiki/Carmichael%27s_totient_function_conjecture)
- (5) Constraints: a lemma of Carmichael and Klee forces a counterexample to be divisible by the squares of many primes; if one counterexample exists, a positive proportion of totients are counterexamples. **[P]** — [Ford, arXiv:1104.3264](https://arxiv.org/abs/1104.3264)
- (6) Method: repeatedly find and certify primes P with P² forced to divide a counterexample until the product of the P² exceeds the target. Ford found 126,520,174 and 104,942,148 primes in two cases, using 4,765 CPU hours on 200 MHz Pentium PCs in December 1996. **[P]** — [Ford, arXiv:1104.3264](https://arxiv.org/abs/1104.3264)
- (7) Tractability judgment (mine): a counterexample has more than 10^10 digits, so searching for one is hopeless. Raising the lower bound is a different matter (see key question 3).
- (8) OEIS: [A014197](https://oeis.org/A014197) (number of m with φ(m) = n).

#### 3. Quasiperfect numbers (and almost-perfect numbers that are not powers of 2)

- (1) Statement: is there n with σ(n) = 2n + 1? Companion: is there n with σ(n) = 2n − 1 other than a power of 2? Both are in Guy B2. **[P]** — [Alekseyev, arXiv:2601.17832](https://arxiv.org/abs/2601.17832)
- (2) Cattaneo (1951) showed a quasiperfect number must be an odd perfect square. **[A]** — [Toyohara, Tao, Yao, arXiv:2608.02066](https://arxiv.org/abs/2608.02066)
- (3) Settling object: one such n; given its factorization the check is one evaluation of σ.
- (4) Long-standing bound: n > 10^35 with at least 7 distinct prime factors (Hagis and Cohen, 1982). **[S]** — [Wikipedia, Quasiperfect number](https://en.wikipedia.org/wiki/Quasiperfect_number)
- (4) New size bound: n > 10^90, in about 2,858 core-hours (Alekseyev, preprint v2 dated October 2026). The same preprint finds no almost-perfect number other than powers of 2 below 10^45 (about 1,195 core-hours) and no odd almost-perfect number above 1 below 10^90 (about 826 core-hours). **[P]** — [Alekseyev, arXiv:2601.17832](https://arxiv.org/abs/2601.17832)
- (4, conflict) A later preprint cites Alekseyev's bound as 10^45, not 10^90; I read 10^90 in the v2 source, so the 10^45 citation presumably reflects an earlier version. **[P]** — [Toyohara, Tao, Yao, arXiv:2608.02066](https://arxiv.org/abs/2608.02066)
- (4) New factor bound, claimed: at least 8 distinct prime factors (August 2026 preprint, Lean-checked lemma layer). The authors say a 2023 viXra preprint by Zemann reached the same bound with a coverage gap of 35 exponents. Both are unrefereed. **[P]** — [Toyohara, Tao, Yao, arXiv:2608.02066](https://arxiv.org/abs/2608.02066)
- (5) Constraints: odd square; at least 8 prime factors if 3 ∤ n (Abbott et al., 1973); at least 15 if gcd(15, n) = 1 (Hagis and Cohen). **[A]** — [Toyohara, Tao, Yao, arXiv:2608.02066](https://arxiv.org/abs/2608.02066)
- (6) Method: Alekseyev solves aσ(n) = bn + c for all n ≤ U by a tree search over prime-power factors with "prime-wheel" pruning; when σ must be odd the residual is a square or twice a square, which is why 10^90 is reachable. Code is public (SageMath). **[P]** — [Alekseyev, arXiv:2601.17832](https://arxiv.org/abs/2601.17832)
- (7) Tractability judgment (mine): reproducing is feasible on 4 cores in weeks; beating 10^90 needs either months or a faster reimplementation.
- (8) OEIS: no quasiperfect sequence exists (none known); the related fixed-abundance sequences such as [A191363](https://oeis.org/A191363) were completed to 10^20 or beyond by the same method. **[P]** — [Alekseyev, arXiv:2601.17832](https://arxiv.org/abs/2601.17832)

#### 4. Odd weird numbers

- (1) Statement: is there an odd number that is abundant but not the sum of any subset of its proper divisors? **[P]** — [Fang, arXiv:2207.12906](https://arxiv.org/abs/2207.12906)
- (2) Benkoski asked "Are all weird numbers even?" in 1972; Benkoski and Erdős studied them in 1974. **[S]** — [MathWorld, Weird Number](https://mathworld.wolfram.com/WeirdNumber.html)
- (3) Settling object: one odd weird number; checking needs its divisors and a subset-sum computation.
- (4) Best bound: no odd weird number below 10^21; none below 10^28 with abundance under 10^14. Computed 2013 to 2015, written up 2022. **[P]** — [Fang, arXiv:2207.12906](https://arxiv.org/abs/2207.12906)
- (5) Constraints: a weird number times a prime larger than its divisor sum is weird, so the search is for primitive ones; primitive weird numbers with 16 prime factors and 14,712 digits are known (all even). **[S]** — [Wikipedia, Weird number](https://en.wikipedia.org/wiki/Weird_number)
- (5) A July 2026 preprint proves that a number whose divisor sum is large enough relative to itself is always a sum of distinct proper divisors, bounding the abundancy of any weird number. **[A]** — [Hisamoto, arXiv:2607.25278](https://arxiv.org/abs/2607.25278)
- (6) Method: reverse search that builds candidates by their factorization along the boundary of abundance, with a subset-sum test; run on the volunteer project yoyo@home. Cost: about 80 core-years for 10^21 and about 150 core-years for the 10^28 result. **[P]** — [Fang, arXiv:2207.12906](https://arxiv.org/abs/2207.12906)
- (7) Tractability judgment (mine): out of reach for 4 cores without a new idea.
- (8) OEIS: [A006037](https://oeis.org/A006037), [A002975](https://oeis.org/A002975) (primitive weird numbers).

#### 5. Odd harmonic (Ore) numbers

- (1) Statement (Ore's conjecture): 1 is the only odd number whose divisors have an integer harmonic mean. It would imply there are no odd perfect numbers. **[S]** — [Wikipedia, Harmonic divisor number](https://en.wikipedia.org/wiki/Harmonic_divisor_number)
- (2) Posed by Øystein Ore, who introduced these numbers. **[S]** — [Wikipedia, Harmonic divisor number](https://en.wikipedia.org/wiki/Harmonic_divisor_number)
- (3) Settling object: one odd harmonic number above 1; the check is a few arithmetic operations on its factorization.
- (4) Best bound: odd harmonic numbers exceed 10^24 (Cohen and Sorli, Math. Comp. 79 (2010), the result is the paper's title). **[A]** — [Cohen and Sorli 2010](https://doi.org/10.1090/S0025-5718-10-02337-9)
- (5) Constraints: a prime-power factor above 10^7 (Mills) and at least three distinct prime factors (Cohen). **[S]** — [Wikipedia, Harmonic divisor number](https://en.wikipedia.org/wiki/Harmonic_divisor_number)
- (6) Related exhaustive data: exactly 10,011 harmonic numbers (of either parity) lie at or below 64993935085135056000, per an exhaustive search posted in the OEIS. **[S]** — [OEIS A001599](https://oeis.org/A001599)
- (7) Tractability judgment (mine): the 2010 bound is already past any plain enumeration on 4 cores; progress needs the Cohen–Sorli method, which I could not read.
- (8) OEIS: [A001599](https://oeis.org/A001599).

#### 6. A friend of 10 (is 10 solitary?)

- (1) Statement: is there N ≠ 10 with σ(N)/N = 9/5? 10 is the smallest integer whose status is unknown. **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126)
- (2) A folklore conjecture says 10 is solitary. **[A]** — [Chatterjee, Mandal, Mandal, arXiv:2404.00624](https://arxiv.org/abs/2404.00624). Ward's 2008 paper "Does ten have a friend?" is the first structural study. **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126)
- (3) Settling object: one such N; the check is one evaluation of σ on its factorization.
- (4) Best bound: at least 11 distinct prime factors, hence N > 10^38 (Fifka, November 2026 preprint, computer-assisted). **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126)
- (4) Refereed predecessor: at least 10 distinct prime factors (Thackeray, Indag. Math. 35 (2024)). **[A]** — [Thackeray, arXiv:2310.15900](https://arxiv.org/abs/2310.15900)
- (5) Constraints: N is an odd square, its least prime factor is 5, and 3 ∤ N (Ward). **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126). Also F > 625·9^(ω(F)−3). **[A]** — [Mandal, arXiv:2504.08295](https://arxiv.org/abs/2504.08295)
- (6) Method: a recursive certifier in PARI/GP searches exhaustively over sets of primes, extending the open-source project caioross/solitary10; the paper also corrects a soundness gap in the earlier closure rule. The 10-factor certification visited 157,210,962 nodes in 11.4 hours on 12 threads, and all primes used are proved (ECPP for the largest). Code is public. **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126)
- (7) Tractability judgment (mine): the frontier is reachable and the code is public; this is the most active problem in the list (results in 2023, 2024, 2025, 2026).
- (8) OEIS: [A074902](https://oeis.org/A074902) (known friendly numbers).

#### 7. A sixth unitary perfect number

- (1) Statement: N is unitary perfect if the sum of its unitary divisors (d with gcd(d, N/d) = 1) is 2N. Five are known: 6, 60, 90, 87360 and 146361946186458562560000. Is there a sixth? **[P]** — [Wall 1988](https://www.fq.math.ca/Scanned/26-4/wall.pdf)
- (2) Subbarao and Warren found the first four; Wall found the fifth. **[P]** — [Wall 1988](https://www.fq.math.ca/Scanned/26-4/wall.pdf)
- (3) Settling object: one more such N; checking is immediate from its factorization.
- (4) Best bound: a new one N = 2^a·m has a > 10, more than 8 odd prime-power components (so at least nine), and an odd component larger than 2^15 (Wall, 1988). **[P]** — [Wall 1988](https://www.fq.math.ca/Scanned/26-4/wall.pdf)
- (5) Constraints: none are odd. **[S]** — [Wikipedia, Unitary perfect number](https://en.wikipedia.org/wiki/Unitary_perfect_number). If one is not divisible by 3 it has 2^144 as a divisor, at least 144 odd prime factors, and exceeds 10^440 (Frei). **[S]** — [OEIS A002827](https://oeis.org/A002827)
- (6) Method: hand case analysis bounding each successive component from the product ∏(1 + 1/p^e) = 2. **[P]** — [Wall 1988](https://www.fq.math.ca/Scanned/26-4/wall.pdf)
- (7) Tractability judgment (mine): no published computational frontier; a machine version of Wall's case analysis (ten or more odd components) looks like a feasible tree search, but that is untested.
- (8) OEIS: [A002827](https://oeis.org/A002827).

#### 8. Deaconescu's problem, and φ(n) | n + 1

- (1) Statement (Deaconescu): is there a composite n with S₂(n) | φ(n) − 1, where S₂ is Schemmel's totient (the number of units u of Z_n with 1 − u also a unit)? Every prime satisfies it. **[P]** — [Hasanalizade, arXiv:2206.10355](https://arxiv.org/abs/2206.10355)
- (2) Raised by Deaconescu in 2000. **[P]** — [Hasanalizade, arXiv:2206.10355](https://arxiv.org/abs/2206.10355)
- (3) Settling object: one composite n; the check is immediate from its factorization.
- (4) Best bound: such n is odd, squarefree, and has at least seven distinct prime factors; with exactly K prime factors, n < 2^(2^K+K) − 2^(2^(K−1)+K) (2022). **[P]** — [Hasanalizade, arXiv:2206.10355](https://arxiv.org/abs/2206.10355)
- (6) Method: a four-page adaptation of Lehmer's and Burek–Żmija's arguments, no large computation. **[P]** — [Hasanalizade, arXiv:2206.10355](https://arxiv.org/abs/2206.10355)
- (4, sibling) φ(n) | n + 1: known solutions are 1, 2, 3, 15, 255, 65535, 83623935, 4294967295, 6992962672132095. Any solution with quotient 3 exceeds 2.4×10^56 and has at least 33 prime factors; quotient 4 or more needs n ≥ 1.6×10^30 and 21 primes (Alekseyev, 2022). **[P]** — [OEIS A203966](https://oeis.org/A203966)
- (4, sibling) For quotient 2, i.e. 2φ(x) = x + 1, there are no other solutions below 10^31 (Alekseyev, March 2026). **[P]** — [OEIS A050474](https://oeis.org/A050474)
- (5, sibling) Lehmer found all solutions with fewer than 7 prime factors and Wong showed any further one has at least 8. **[S]** — [OEIS A050474](https://oeis.org/A050474)
- (6, sibling) Alekseyev states he has an efficient solver for linear equations in Euler's totient, with a manuscript in preparation. **[P]** — [Alekseyev, arXiv:2601.17832](https://arxiv.org/abs/2601.17832)
- (7) Tractability judgment (mine): Deaconescu's problem has no published numerical frontier at all and its structure copies Lehmer's problem, so any Lehmer search engine transfers directly.
- (8) OEIS: [A203966](https://oeis.org/A203966), [A050474](https://oeis.org/A050474); none found for Deaconescu. Lehmer's totient problem itself (one line, as instructed): any composite solution has at least 14 prime factors (Cohen and Hagis, 1980), and if 3 divides it then it exceeds 10^360,000,000 with at least 40,000,000 prime factors. **[S]** — [Wikipedia, Lehmer's totient problem](https://en.wikipedia.org/wiki/Lehmer%27s_totient_problem)

#### 9. The converse of Wolstenholme's theorem

- (1) Statement: if C(2n−1, n−1) ≡ 1 (mod n³) then n is prime. Wolstenholme's theorem gives the congruence for primes n ≥ 5. **[A]** — [Meštrović survey, arXiv:1111.3057](https://arxiv.org/abs/1111.3057)
- (2) Asked "for many years" by J. P. Jones; listed in Ribenboim and in Guy B31. **[A]** — [Meštrović survey, arXiv:1111.3057](https://arxiv.org/abs/1111.3057)
- (3) Settling object: one composite n satisfying the congruence.
- (4) Best bound: McIntosh (1995) verified to 10^9 that the only composite satisfying the congruence mod n² is 283686649 = 16843²; the only non-prime-power composites below 10^9 satisfying it mod n are 29·937 and 787·2543. No even n satisfies the mod n³ congruence (Trevisan and Weber, 2001). **[A]** — [Meštrović survey, arXiv:1111.3057](https://arxiv.org/abs/1111.3057)
- (4) OEIS lists a third non-prime-power solution of the mod n congruence, 16024189487, with keywords "hard, more" and no stated search limit. **[P]** (data) — [OEIS A228562](https://oeis.org/A228562)
- (5) Constraints: squares of Wolstenholme primes satisfy the congruence mod n²; composite solutions of the mod n congruence have density zero (Broughan, Luca, Shparlinski, 2010); the converse holds for several infinite families (Helou and Terjanian, 2008). **[A]** — [Meštrović survey, arXiv:1111.3057](https://arxiv.org/abs/1111.3057)
- (5) Only two Wolstenholme primes (16843 and 2124679) exist below 10^11 (2022, GPU search). **[A]** — [Booker, Hathi, Mossinghoff, Trudgian, arXiv:2101.11157](https://arxiv.org/abs/2101.11157)
- (7) Tractability judgment (mine): a 1995 frontier of 10^9 is very low by today's standards; this is one of the two most reachable frontiers in the list.
- (8) OEIS: [A228562](https://oeis.org/A228562), [A082180](https://oeis.org/A082180), [A088164](https://oeis.org/A088164), [A298946](https://oeis.org/A298946), [A099905](https://oeis.org/A099905).

#### 10. Kurepa's left-factorial conjecture

- (1) Statement: with !n = 0! + 1! + … + (n−1)!, gcd(!n, n!) = 2 for all n > 1; equivalently no odd prime p divides !p. **[P]** — [Andrejić and Tatarevic, arXiv:1409.0800](https://arxiv.org/abs/1409.0800)
- (2) Kurepa, 1971; Guy B44. **[P]** — [Andrejić and Tatarevic, arXiv:1409.0800](https://arxiv.org/abs/1409.0800)
- (3) Settling object: one odd prime p with p | !p.
- (4) Best bound: no such prime below 2^40 (about 1.1×10^12), final version December 2020. The previous record was 2^34 (2016, GPUs). **[P]** — [Andrejić, Bostan, Tatarevic, arXiv:1904.09196](https://arxiv.org/abs/1904.09196)
- (4, status) A 2022 arXiv "proof" was withdrawn in effect: the author's own comment reads "The idea itself was mistaken". **[P]** — [Abramov, arXiv:2209.12677](https://arxiv.org/abs/2209.12677). An earlier published proof (2004) was retracted in 2011. **[S]** — [OEIS A003422](https://oeis.org/A003422)
- (6) Method: product and remainder trees that produce !p mod p for all primes in an interval at once, with large integers via GMP and an NTT library. Hardware: one 6-core i7-6800K with 64 GB RAM and 16 TB of disk, about 33,000 core-hours. **[P]** — [Andrejić, Bostan, Tatarevic, arXiv:1904.09196](https://arxiv.org/abs/1904.09196)
- (7) Tractability judgment (mine): a single well-equipped desktop set the record, but it needs 64 GB of RAM, terabytes of disk and about a year of 4-core time to match, then the same again for the next power of two.
- (8) OEIS: [A003422](https://oeis.org/A003422).

#### 11. The Feit–Thompson conjecture

- (1) Statement: for distinct primes p and q, (p^q − 1)/(p − 1) never divides (q^p − 1)/(q − 1). **[S]** — [Wikipedia, Feit–Thompson conjecture](https://en.wikipedia.org/wiki/Feit%E2%80%93Thompson_conjecture)
- (2) Feit and Thompson, 1962; a proof would shorten the odd-order theorem. **[S]** — [Wikipedia, Feit–Thompson conjecture](https://en.wikipedia.org/wiki/Feit%E2%80%93Thompson_conjecture)
- (3) Settling object: one pair (p, q); the check is one modular exponentiation.
- (4) Status: open; known for q = 2 (Stephens, 1971) and q = 3 (Le, 2012). The stronger coprimality claim is false: p = 17, q = 3313 share the factor 2pq + 1 = 112643 (Stephens, 1971). **[S]** — [Wikipedia, Feit–Thompson conjecture](https://en.wikipedia.org/wiki/Feit%E2%80%93Thompson_conjecture)
- (4) Search bound: MathWorld describes Stephens's search as restricted (odd primes in a small range, common prime factors below 400,000) with that pair the only hit; ProofWiki says the exercise is believed not to have been reported on since. **[S]** — [MathWorld](https://mathworld.wolfram.com/Feit-ThompsonConjecture.html); [ProofWiki](https://www.proofwiki.org/wiki/Feit-Thompson_Conjecture/Stronger/Historical_Note)
- (7) Tractability judgment (mine): the published frontier I could verify is from 1971, which would make this very reachable, but see the gap below before trusting that.
- (8) OEIS: none found.

#### 12. The Erdős–Moser equation

- (1) Statement: the only solution of 1^k + 2^k + … + (m−1)^k = m^k in positive integers is 1 + 2 = 3. **[S]** — [Wikipedia, Erdős–Moser equation](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation)
- (2) Conjectured by Erdős; Moser proved m > 10^(10^6) in 1953; Guy D7. **[P]** — [Gallot, Moree, Zudilin, arXiv:0907.1356](https://arxiv.org/abs/0907.1356)
- (3) Settling object: a pair (m, k) with k ≥ 2.
- (4) Best bound: m > 10^(10^9) (Math. Comp. 80 (2011)); the exact figure is m > 2.7139×10^1,667,658,416. **[P]** for the first — [Gallot, Moree, Zudilin, arXiv:0907.1356](https://arxiv.org/abs/0907.1356); **[S]** for the exact figure — [Wikipedia](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation)
- (5) Constraints: 2k/(2m − 3) must be a convergent of log 2. **[P]** — [Gallot, Moree, Zudilin, arXiv:0907.1356](https://arxiv.org/abs/0907.1356). Also lcm(1..200) | k, and every prime factor of m is irregular and above 10,000. **[S]** — [Wikipedia](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation)
- (6) Method: compute billions of digits of log 2, then continued-fraction partial quotients of (log 2)/(2N); the bound is roughly 10^(0.515·r) for r convergents. The authors say quadratic continued-fraction algorithms would take centuries to reach 10^(10^10), and that 10^(10^12) might be hoped for "with a lot of effort". **[P]** — [Gallot, Moree, Zudilin, arXiv:0907.1356](https://arxiv.org/abs/0907.1356)
- (7) Tractability judgment (mine): no search for a solution is possible; improving the bound means a multi-billion-term continued fraction, which needs far more memory than a small machine has.
- (8) OEIS: none found.

#### 13. Brocard's problem

- (1) Statement: n! + 1 is a perfect square only for n = 4, 5, 7. Unsolved since 1876. **[S]** — [OEIS A085692](https://oeis.org/A085692)
- (3) Settling object: a fourth n.
- (4) Best bound: no further solution for n up to 10^15, computed January to May 2020 on a 32-core Threadripper 3970X; the nearest miss passed 49 of 50 residue tests at n = 602,723,832,772,967. **[P]** (self-published code repository) — [jhg023/brocard](https://github.com/jhg023/brocard); **[S]** — [MathWorld](https://mathworld.wolfram.com/BrocardsProblem.html)
- (4) Earlier: 10^9 (Berndt and Galway, 2000) and a claimed 10^12 (Matson). **[S]** — [OEIS A085692](https://oeis.org/A085692)
- (6) Method: test whether n! + 1 is a quadratic residue modulo a set of primes, following the Berndt–Galway approach with optimizations. **[P]** — [jhg023/brocard](https://github.com/jhg023/brocard)
- (7) Tractability judgment (mine): the record cost about 115,000 core-hours, so 4 cores cannot move it.
- (8) OEIS: [A146968](https://oeis.org/A146968), [A085692](https://oeis.org/A085692).

#### 14. Lehmer's conjecture on Ramanujan's tau function

- (1) Statement: τ(n) ≠ 0 for every n ≥ 1. Lehmer, 1947. **[S]** — [Wikipedia, Ramanujan tau function](https://en.wikipedia.org/wiki/Ramanujan_tau_function)
- (3) Settling object: one n (in practice a prime p) with τ(p) = 0.
- (4) Best bound: τ(n) ≠ 0 for all n < 816212624008487344127999 ≈ 8×10^23 (2013 preprint). Predecessors: 982149821766199295999 (Zeng and Yin) and 22798241520242687999 (Bosman). **[P]** — [Derickx, van Hoeij, Zeng, arXiv:1312.6819](https://arxiv.org/abs/1312.6819)
- (4) A 2015 paper still calls that figure the record. **[S]** (search summary of arXiv:1506.02098) — [arXiv:1506.02098](https://arxiv.org/abs/1506.02098v1). I found no later improvement.
- (6) Method: explicit polynomials for the mod-ℓ Galois representations of Δ for ℓ in {11, 13, 17, 19, 29, 31, 41} give τ(p) mod ℓ for huge p; the bound is the first prime meeting the classical congruence criteria and τ(p) ≡ 0 modulo all seven. **[P]** — [Derickx, van Hoeij, Zeng, arXiv:1312.6819](https://arxiv.org/abs/1312.6819)
- (7) Tractability judgment (mine): progress means computing a new Galois representation (the next ℓ), which is research-level arithmetic geometry, not a search.
- (8) OEIS: [A000594](https://oeis.org/A000594).

#### 15. Gilbreath's conjecture

- (1) Statement: write the primes, then repeatedly take absolute differences of neighbours; every row after the first begins with 1. **[S]** — [Wikipedia, Gilbreath's conjecture](https://en.wikipedia.org/wiki/Gilbreath%27s_conjecture)
- (2) Proth, 1878; Gilbreath, 1958. **[S]** — [Wikipedia, Gilbreath's conjecture](https://en.wikipedia.org/wiki/Gilbreath%27s_conjecture)
- (3) Settling object: one row index k whose first entry is not 1.
- (4) Best bound: verified for primes up to 1.5×10^15, reported 2026-03-18 on Colonna's own page (École polytechnique). It passed 10^14 on 2025-10-05 and 10^15 on 2026-01-23. This is self-published. **[P]** — [Colonna](https://www.lactamme.polytechnique.fr/Mosaic/descripteurs/GilbreathConjecture.01.Ang.html)
- (4) Independent confirmation exists only to 10^14 (Plouffe, October 2025 preprint, same value G = 693). Odlyzko's 1993 record was 10^13. **[P]** — [Plouffe, arXiv:2510.06688](https://arxiv.org/abs/2510.06688)
- (6) Method (Odlyzko): find a row that starts with 1 and then contains only 0s and 2s for N entries; the next N rows then begin with 1. He needed 635 rows at 10^13. **[S]** — [Wikipedia, Gilbreath's conjecture](https://en.wikipedia.org/wiki/Gilbreath%27s_conjecture)
- (6) Recent runs work in overlapping blocks of about 10^7 primes. Plouffe used numpy.diff with 16-bit integers on two desktops (8-core i9-9900KF and 4-core i7-6700K, 32 GB each) over 320,495 slices. The depth needed reached 811 rows by 1.2125×10^15. **[P]** — [Plouffe, arXiv:2510.06688](https://arxiv.org/abs/2510.06688); [Colonna](https://www.lactamme.polytechnique.fr/Mosaic/descripteurs/GilbreathConjecture.01.Ang.html)
- (7) Tractability judgment (mine): reproducing 10^13 or 10^14 is a desktop job; a new record means passing 1.5×10^15 against an active competitor.
- (8) OEIS: [A036262](https://oeis.org/A036262).

#### 16. Grimm's conjecture

- (1) Statement: if n+1, …, n+k are all composite, there are k distinct primes p_i with p_i | n + i. **[S]** — [Wikipedia, Grimm's conjecture](https://en.wikipedia.org/wiki/Grimm%27s_conjecture)
- (2) Carl Albert Grimm, 1969. **[S]** — [Wikipedia, Grimm's conjecture](https://en.wikipedia.org/wiki/Grimm%27s_conjecture)
- (3) Settling object: one run of consecutive composites admitting no such assignment (a failed bipartite matching).
- (4) Best bound: verified for all n < 1.9×10^10 (Laishram and Shorey, 2006). **[A]** — [Laishram and Murty, arXiv:1306.0765](https://arxiv.org/abs/1306.0765). A forum page gives the exact limit as n ≤ 19236701629. **[S]** — [primepuzzles.net](https://primepuzzles.net/puzzles/puzz_430.htm). My searches found no extension in twenty years.
- (5) Constraints: the conjecture holds whenever k ≪ (log n / log log n)³ (Ramachandra, Shorey, Tijdeman), so Cramér's conjecture would imply it for large n. **[P]** — [Laishram and Murty, arXiv:1306.0765](https://arxiv.org/abs/1306.0765). It implies prime gaps are ≪ (p/log p)^(1/2), beyond what the Riemann hypothesis gives. **[S]** — [Wikipedia](https://en.wikipedia.org/wiki/Grimm%27s_conjecture)
- (7) Tractability judgment (mine): the lowest frontier in the list relative to modern hardware; see key questions 3 and 4.
- (8) OEIS: not checked. Guy section not verified in this pass.

#### 17. Fortune's conjecture

- (1) Statement: for every n, the least m > 1 with p_n# + m prime is itself prime (p_n# is the product of the first n primes). **[P]** (definition and data) — [OEIS A005235](https://oeis.org/A005235)
- (2) Reo Fortune; first printed in Martin Gardner's column in 1980, named by Golomb in 1981. **[S]** — [OEIS A005235](https://oeis.org/A005235)
- (3) Settling object: one n with a composite Fortunate number.
- (4) Best bound: Wikipedia says checked to n = 3000 as of 2017. **[S]** — [Wikipedia, Fortunate number](https://en.wikipedia.org/wiki/Fortunate_number). The OEIS data file now runs to n = 5300 (terms 3001 to 4600 from Batalov, file by Pickl); the file does not say whether the large primes were proved or only tested. **[P]** (data) — [OEIS A005235](https://oeis.org/A005235)
- (5) Constraints: a composite Fortunate number must be at least p_(n+1)², so a counterexample needs a prime gap of that size after p_n# + 1. **[S]** — [Wikipedia, Fortunate number](https://en.wikipedia.org/wiki/Fortunate_number). The strong form of Cramér's conjecture implies no counterexample for n > 1618. **[S]** — [OEIS A005235](https://oeis.org/A005235)
- (7) Tractability judgment (mine): extending the table is easy; the chance of a counterexample is effectively zero.
- (8) OEIS: [A005235](https://oeis.org/A005235), [A046066](https://oeis.org/A046066). Guy (1994) pp. 7–8 per Wikipedia. **[S]** — [Wikipedia](https://en.wikipedia.org/wiki/Fortunate_number)

#### Also considered (shorter entries; kept off the main list because they are well known, need distributed computing, or fit the mould less well)

- **Wall–Sun–Sun primes and a third Wieferich prime.** PrimeGrid's joint search ran from November 2020 with a software limit of 2^64 = 18,446,744,073,709,551,616 and the administrator announced "And we're done" on 2022-12-15; nothing was found. **[P]** — [PrimeGrid forum](https://www.primegrid.com/forum_thread.php?id=10037). Both bounds are therefore 2^64 ≈ 1.8×10^19. **[S]** — [Wikipedia, Wall–Sun–Sun prime](https://en.wikipedia.org/wiki/Wall%E2%80%93Sun%E2%80%93Sun_prime); [Wikipedia, Wieferich prime](https://en.wikipedia.org/wiki/Wieferich_prime)
- The same thread quotes Yves Gallot: the expected number of primes of either kind in [2^64, 2^65] is about 0.0155 each, and that range would take about five years. **[P]** — [PrimeGrid forum](https://www.primegrid.com/forum_thread.php?id=10037). OEIS: [A001220](https://oeis.org/A001220), [A113650](https://oeis.org/A113650).
- **A fourth Wilson prime.** None below 2×10^13 beyond 5, 13, 563; the search used over 1.1 million CPU hours. **[P]** — [Costa, Gerbicz, Harvey, arXiv:1209.3436](https://arxiv.org/abs/1209.3436). OEIS: [A007540](https://oeis.org/A007540).
- **Prime-gap conjectures (Firoozbakht, Andrica, Oppermann, Legendre).** Firoozbakht's conjecture is verified for all primes below 2^64 from maximal-gap tables. **[A]** — [Visser, arXiv:1904.00499](https://arxiv.org/abs/1904.00499). It contradicts the Granville–Pintz heuristics, so it is expected to fail somewhere. **[S]** — [Wikipedia, Firoozbakht's conjecture](https://en.wikipedia.org/wiki/Firoozbakht%27s_conjecture). Andrica's is confirmed to about 2×10^19. **[S]** — [Wikipedia, Andrica's conjecture](https://en.wikipedia.org/wiki/Andrica%27s_conjecture)
- Oppermann's (hence Legendre's) conjecture is verified for n ≤ 3.33×10^13, i.e. 27-digit primes, in about half a year on 256 cores. **[A]** — [Sorenson and Webster, arXiv:2401.13753](https://arxiv.org/abs/2401.13753)
- **Erdős–Straus conjecture** (4/n as three unit fractions). Verified to 10^17 in about 16 hours on a typical computer (2014). **[A]** — [Salez, arXiv:1406.6307](https://arxiv.org/abs/1406.6307). Extended to 10^18 in August 2025 by adding one more modular filter and switching to GMP; code is public. **[P]** — [Mihnea and Dumitru, arXiv:2509.00128](https://arxiv.org/abs/2509.00128)
- **Singmaster-type questions and de Weger's conjecture** (no equal binomial coefficients beyond the known ones; 3003 is the only number known to occur eight times in Pascal's triangle). No unknown collision exists with n ≤ 10^6 or C(n,k) ≤ 10^60; the runs took 56 hours on an old 2 GHz PC and about 375 CPU hours respectively. **[P]** — [Blokhuis, Brouwer, de Weger, arXiv:1707.06893](https://arxiv.org/abs/1707.06893). OEIS: [A059233](https://oeis.org/A059233).
- **A Baillie–PSW pseudoprime.** No composite below 2^64 passes the test; a $30 prize covers a counterexample, and a separate $620 prize covers the weaker Selfridge (Fibonacci) test. **[S]** — [Wikipedia, Baillie–PSW primality test](https://en.wikipedia.org/wiki/Baillie%E2%80%93PSW_primality_test). A structured construction attempt in 2021 failed. **[A]** — [Lim, Mashalkar, Schaefer, arXiv:2105.13513](https://arxiv.org/abs/2105.13513)
- **Ideal Waring formula.** g(k) = 2^k + ⌊(3/2)^k⌋ − 2 holds whenever 2^k·frac((3/2)^k) + ⌊(3/2)^k⌋ ≤ 2^k; this is verified for k ≤ 471,600,000 (Kubina and Wunderlich, 1990) and no exception is known. **[S]** — [OEIS A002804](https://oeis.org/A002804). My searches found no extension since 1990.
- **Amicable pairs that are coprime or of opposite parity.** None known; a coprime pair has product above 10^67 (Hagis, 1969); an opposite-parity pair must be (square or twice a square, odd square). **[S]** — [Wikipedia, Amicable numbers](https://en.wikipedia.org/wiki/Amicable_numbers). For coprime opposite-parity pairs the product exceeds 10^121 with at least 21 prime factors (Hagis, 1970). **[S]** (search rendering of the AMS abstract) — [AMS](https://www.ams.org/mcom/1970-24-112/S0025-5718-1970-0276167-4/)
- All amicable pairs with smaller member below 10^20 are known, and a BOINC project targets 10^22. **[P]** — [Chernykh's amicable pairs list](https://sech.me/ap/). OEIS: [A063990](https://oeis.org/A063990).
- **Odd superperfect numbers** (σ(σ(n)) = 2n). None below 7×10^24, a 1975 bound (Hunsucker and Pomerance); an odd one must be a square. **[S]** — [OEIS A019279](https://oeis.org/A019279); [Wikipedia, Superperfect number](https://en.wikipedia.org/wiki/Superperfect_number)
- **Odd multiperfect numbers.** An odd triperfect number exceeds 10^128. **[S]** — [Wikipedia, Multiply perfect number](https://en.wikipedia.org/wiki/Multiply_perfect_number)
- **Odd perfect numbers** (one line, as instructed): N > 10^1500 (Ochem and Rao, 2012). **[S]** — [Wikipedia, Perfect number](https://en.wikipedia.org/wiki/Perfect_number)
- **Spoof odd perfect numbers.** Descartes's 198585576189 is the only classical example; allowing negative and repeated bases there are exactly 21 with fewer than seven bases. **[A]** — [BYU Computational Number Theory Group, arXiv:2006.10697](https://arxiv.org/abs/2006.10697)
- **Primary pseudoperfect numbers** (1/N + Σ 1/p = 1): eight known, none other below 10^24 (Alekseyev, August 2026); no odd one is known. **[P]** — [OEIS A054377](https://oeis.org/A054377)

### Inferences

- The problems split into two families with different search styles. "Multiplicative-structure" problems (Giuga, quasiperfect, weird, harmonic, friend of 10, unitary perfect, Deaconescu, φ(n) | n+1, Lehmer's own) are attacked by tree searches over sets of prime factors and by raising the number of prime factors. "One residue per prime" problems (Kurepa, Wilson, Wieferich, Wall–Sun–Sun, Wolstenholme, Ankeny–Artin–Chowla) are attacked by computing a residue for every prime in a range.
- The second family is where single-integer discoveries actually happen. A random-residue heuristic gives each prime p a 1/p chance, so the expected count in [a, b] grows like log(log b / log a); the Ankeny–Artin–Chowla counterexample at 3.3×10^14 appeared three orders of magnitude past a 2×10^11 frontier, exactly the pattern this predicts. The same heuristic suggests Kurepa's conjecture is false, with an expected 0.025 counterexamples between 2^40 and 2^41.
- The first family is where a Lehmer-totient search engine transfers. Subbarao's problem, in the same Guy section, was settled in 2025 by what is very probably the same totient-equation solver that gives the 10^31 bound for 2φ(x) = x + 1. Anyone working on Lehmer's problem should expect that solver's manuscript to change the landscape.
- Several "records" are old because nobody tried, not because they are hard: Grimm (2006), converse of Wolstenholme (1995), ideal Waring (1990), odd superperfect (1975), Feit–Thompson coprimality search (1971, if that really is the last).

### Gaps

- **Feit–Thompson search frontier.** I recall a paper by K. Dilcher and J. Knauer, "On a conjecture of Feit and Thompson" (Fields Institute Communications, 2004), that extended the search for common factors, but I could not open it or any abstract (zbMATH and the publisher blocked automated access). Its bounds are unverified here, and it may make the 1971 frontier above out of date.
- **Blocked primary sources.** AMS journal pages returned 403, so the Cohen–Sorli (2010), Hagis (1970) and Kubina–Wunderlich (1990) abstracts were not read directly. McIntosh's 1995 paper and the Laishram–Shorey 2006 paper were not accessible either, so their search methods are not described here.
- **Refereeing status of 2026 preprints.** The quasiperfect bounds (10^90; eight prime factors) and the friend-of-10 bound (eleven prime factors) are unrefereed as of this date. Colonna's Gilbreath record beyond 10^14 has no independent confirmation that I found.
- **Years not re-verified:** Ore's conjecture (commonly dated 1948), Subbarao–Warren's unitary perfect paper, and Lehmer's work on φ(n) | n + 1.
- **No numerical lower bound found** for a sixth unitary perfect number or for a composite Deaconescu number.
- **Guy section numbers** were confirmed only for B1, B2, B31, B37, B39, B44 and D7; the rest should be checked against the book.
- The date of the Fortune-conjecture data extension to n = 5300, and whether those primes are proved, is not stated in the OEIS file.

## Key question 2: Would a counterexample be finitely verifiable, and how large would the verification be?

### Takeaway

For fourteen of the seventeen main problems a witness could be checked in seconds to hours once its prime factorization (or the prime itself) is given. Three are different: a Carmichael counterexample, an Erdős–Moser solution and a new Brocard solution would each be too large to check by direct computation with today's machines.

### Cited Findings

- A Giuga counterexample has at least 4,771 prime factors and 19,908 digits; the defining test is two divisibility checks per prime factor. **[P]** — [Borwein, Maitland, Skerritt 2013](https://carmamaths.org/jon/giuga2013.pdf)
- A Carmichael counterexample has at least 10^10 digits. **[P]** — [Ford, arXiv:1104.3264](https://arxiv.org/abs/1104.3264)
- An Erdős–Moser solution has m above 10^(10^9), so the sum has that many terms. **[P]** — [Gallot, Moree, Zudilin, arXiv:0907.1356](https://arxiv.org/abs/0907.1356)
- A new Brocard solution has n > 10^15; the existing search never forms n! and only tests residues modulo 50 primes. **[P]** — [jhg023/brocard](https://github.com/jhg023/brocard)
- A Kurepa candidate p can be checked alone in time O(p^(0.5+ε)); the record computation used this for spot checks. **[P]** — [Andrejić, Bostan, Tatarevic, arXiv:1904.09196](https://arxiv.org/abs/1904.09196)
- τ(p) modulo 41 can be computed for a 1000-digit prime, but that is one residue, not the exact value. **[P]** — [Derickx, van Hoeij, Zeng, arXiv:1312.6819](https://arxiv.org/abs/1312.6819)
- The Ankeny–Artin–Chowla counterexample is checked by a one-line PARI/GP or Mathematica command. **[P]** — [Reinhart, arXiv:2410.21864](https://arxiv.org/abs/2410.21864)
- A non-existence proof needs more than a witness check: the friend-of-10 certificate relies on proved primes, the largest by ECPP certificates shipped with the code. **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126)
- For Fortune's conjecture at the current table edge (n = 5300) the primorial has 22,385 digits and a composite Fortunate number would be at least 51817² ≈ 2.7×10^9. This is my own computation from the definition. — [OEIS A005235](https://oeis.org/A005235)

### Inferences

Verification cost per problem, by my own analysis (none of this is from a source unless cited above):

| Problem | Witness | Size implied by current bound | Cost to verify |
|---|---|---|---|
| Giuga | factored n | ≥ 19,908 digits, ≥ 4,771 primes | seconds, plus primality proofs of the factors |
| Carmichael | n with unique totient | ≥ 10^10 digits | not practical: must rule out every other preimage |
| Quasiperfect / almost perfect | factored n | > 10^90 | seconds |
| Odd weird | factored n | > 10^21 | subset-sum over divisors; fast when abundance is small |
| Odd harmonic | factored n | > 10^24 | seconds |
| Friend of 10 | factored N | > 10^38, ≥ 11 primes | seconds |
| Unitary perfect | factored N | ≥ 10 prime powers | seconds |
| Deaconescu, φ(n) \| n+1 | factored n | ≥ 7 primes; > 10^31 | seconds |
| Converse of Wolstenholme | composite n | > 10^9 | minutes by direct product; faster with p-adic methods |
| Kurepa | prime p | > 2^40 | minutes to hours |
| Feit–Thompson | primes p, q | unknown | seconds (one modular power) |
| Erdős–Moser | (m, k) | > 10^(10^9) | not practical by direct summation |
| Brocard | n | > 10^15 | not practical exactly (n! has about 1.5×10^16 digits); residue tests only give evidence |
| Lehmer τ | prime p | > 8×10^23 | heavy: an exact τ(p) needs about √p work |
| Gilbreath | row index k | > 4×10^13 rows | feasible but large: the first k rows' leading entries |
| Grimm | interval of composites | n > 1.9×10^10 | seconds (factor the interval, run a matching) |
| Fortune | index n | n > 5300 | weeks: one primality proof of a number above 22,000 digits |

- "Finitely verifiable" is therefore not automatic. The three impractical cases are also the three with the most astronomically distant frontiers.
- For the tree-search problems the hard part is trusting a negative result, not checking a positive one. Two of the three newest results explicitly report fixing a soundness or coverage gap in earlier work, so an independent reimplementation has real value.

### Gaps

- I did not find a published algorithm for certifying a Gilbreath counterexample or an exact value of τ(p) at 10^24; the costs above are estimates.
- Whether an Erdős–Moser or Carmichael witness could be certified by a structural argument rather than brute force is not addressed in the sources I read.

## Key question 3: Which problems are most promising for a newcomer with a 4-core machine, and how do they rank?

### Takeaway

The best targets are Grimm's conjecture, the converse of Wolstenholme's theorem, the friend-of-10 problem and Deaconescu's problem: their frontiers are low or their record computations cost only tens to hundreds of core-hours. For nearly every problem a new record means a higher lower bound, not a discovery; the realistic exceptions are sequence extensions such as the next terms of A228562 and A389878.

### Cited Findings

Record costs, cheapest first:

- Friend of 10, ten-factor certificate: 11.4 hours on 12 threads. **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126)
- Giuga bound: one quad-core i7 with 16 GB, days, 120 GB of disk. **[P]** — [Borwein, Maitland, Skerritt 2013](https://carmamaths.org/jon/giuga2013.pdf)
- Binomial collisions: 56 hours on one old PC (n ≤ 10^6); about 375 CPU hours (10^60), with the dominant lists of length about M^(1/5). **[P]** — [Blokhuis, Brouwer, de Weger, arXiv:1707.06893](https://arxiv.org/abs/1707.06893)
- Erdős–Straus to 10^17: about 16 hours on a typical computer. **[A]** — [Salez, arXiv:1406.6307](https://arxiv.org/abs/1406.6307)
- Quasiperfect 10^90: 2,858 core-hours; almost perfect 10^45: 1,195; odd almost perfect 10^90: 826. Run time grows roughly as r^(log10 U) with r between 2 and 4, and the author says the SageMath code has had little low-level optimization. **[P]** — [Alekseyev, arXiv:2601.17832](https://arxiv.org/abs/2601.17832)
- Carmichael bound: 4,765 CPU hours on 200 MHz Pentiums (1996). **[P]** — [Ford, arXiv:1104.3264](https://arxiv.org/abs/1104.3264)
- Gilbreath to 10^14: two desktops; to 1.5×10^15: about five more months of server time. **[P]** — [Plouffe, arXiv:2510.06688](https://arxiv.org/abs/2510.06688); [Colonna](https://www.lactamme.polytechnique.fr/Mosaic/descripteurs/GilbreathConjecture.01.Ang.html)
- Kurepa to 2^40: about 33,000 core-hours, 64 GB RAM, 16 TB disk. **[P]** — [Andrejić, Bostan, Tatarevic, arXiv:1904.09196](https://arxiv.org/abs/1904.09196)
- Brocard to 10^15: about five months on 32 cores. **[P]** — [jhg023/brocard](https://github.com/jhg023/brocard)
- Wilson primes to 2×10^13: over 1.1 million CPU hours. **[P]** — [Costa, Gerbicz, Harvey, arXiv:1209.3436](https://arxiv.org/abs/1209.3436)
- Oppermann to 3.33×10^13: half a year on 256 cores. **[A]** — [Sorenson and Webster, arXiv:2401.13753](https://arxiv.org/abs/2401.13753)
- Odd weird numbers: about 80 and 150 core-years. **[P]** — [Fang, arXiv:2207.12906](https://arxiv.org/abs/2207.12906)
- Wieferich and Wall–Sun–Sun to 2^64: about two years of PrimeGrid; the next doubling is estimated at five years for a 3% chance. **[P]** — [PrimeGrid forum](https://www.primegrid.com/forum_thread.php?id=10037)
- Wolstenholme primes to 10^11: Tesla V100 GPUs, about 600 times faster per prime than a modern Xeon core near 10^9. **[P]** — [Booker, Hathi, Mossinghoff, Trudgian, arXiv:2101.11157](https://arxiv.org/abs/2101.11157)

Frontiers with no cost figure but an old date:

- Grimm: 1.9×10^10 (2006). **[A]** — [Laishram and Murty, arXiv:1306.0765](https://arxiv.org/abs/1306.0765)
- Converse of Wolstenholme: 10^9 (1995). **[A]** — [Meštrović survey, arXiv:1111.3057](https://arxiv.org/abs/1111.3057)
- Ideal Waring: k ≤ 471,600,000 (1990). **[S]** — [OEIS A002804](https://oeis.org/A002804)
- Fortune: n ≤ 5300. **[P]** (data) — [OEIS A005235](https://oeis.org/A005235)
- Deaconescu: seven prime factors, no size bound (2022). **[P]** — [Hasanalizade, arXiv:2206.10355](https://arxiv.org/abs/2206.10355)

### Inferences

All run-time figures below are my own rough estimates and should be treated as order-of-magnitude only.

**Tier 1: reachable frontier, clear record, small machine suffices**

1. **Grimm's conjecture.** The frontier is 1.9×10^10 and twenty years old. Only numbers whose prime factors are all smaller than the local prime gap can cause a failure, and such smooth numbers are rare, so a sieve plus a small matching per gap should reach 10^13 to 10^15 in days. A record by three to five orders of magnitude looks achievable. Chance of a counterexample: essentially nil.
2. **Converse of Wolstenholme (Jones).** The frontier is 10^9 from 1995. For n = pq the condition splits into conditions modulo powers of p and of q via Ljunggren-type congruences (C(np, mp) ≡ C(n, m) mod p³), so candidates can be enumerated by prime pairs rather than by n. The mod n sequence A228562 has only three terms and is flagged "more", so a fourth term is a real, findable object.
3. **A friend of 10.** Reproducing the ten-factor certificate should take one to three days on 4 cores, with public code. The next step (twelve prime factors) is of unknown cost, and the area is crowded, but an independent implementation is valuable in itself.
4. **Deaconescu's problem.** Closest in structure to Lehmer's totient problem, with one four-page paper and no numerical bound. A Lehmer-style search should lift the prime-factor bound well past seven and give the first size bound. This is the best fit if Lehmer machinery is already being built.
5. **Gilbreath's conjecture.** Reproducing Odlyzko's 10^13 is a matter of hours to a day with compiled code; a record needs to pass 1.5×10^15, which is months on 4 cores and competes with an active effort.

**Tier 2: reachable records of low mathematical risk and low reward ("bound-pushing")**

6. **Ideal Waring.** Tracking 3^k mod 2^k naively costs about k²/64 word operations, which is days on 4 cores at the 1990 frontier, and a blocked version is far cheaper. A record at 10^9 or beyond is realistic in days to weeks. The chance of an exception near k is about (3/4)^k.
7. **Fortune's conjecture.** Each new n costs a next-prime search on a number above 22,000 digits, perhaps an hour each. A counterexample would need a prime gap of about (ln N)² exactly at a primorial, so the probability is negligible.
8. **Carmichael's lower bound.** Ford's computation is perhaps 100 modern core-hours to reproduce; reaching 10^(10^11) needs roughly ten times as many certified primes of growing size, plausibly weeks to months on 4 cores.
9. **Binomial collisions.** Going from 10^60 to 10^65 multiplies the dominant lists by ten, perhaps one to two weeks on 4 cores; 10^70 is a hundredfold.

**Tier 3: reachable only with more hardware or a better implementation**

10. **Quasiperfect and almost-perfect numbers.** Matching 10^90 is about a month on 4 cores with the public code; the almost-perfect bound of 10^45 is under two weeks to match. The real opening is a compiled reimplementation of the solver.
11. **Kurepa.** Needs 64 GB of RAM and terabytes of disk, and about a year of 4-core time per doubling, for a 2.5% chance of a counterexample each time. It is the best "might actually find it" problem, but not on modest hardware.
12. **Giuga bound.** Same machine class as the record, but exponential growth; a marginal record at best.
13. **Erdős–Straus to 10^19.** Possible in principle with the public code, at a multiple of the 10^18 run whose time is not stated.

**Tier 4: out of reach without new ideas or distributed computing**

- Odd weird numbers, odd harmonic numbers, Brocard, Wilson, Wieferich and Wall–Sun–Sun, Wolstenholme primes, Lehmer's tau conjecture, Erdős–Moser, the prime-gap conjectures, a sixth unitary perfect number (no computational method on record), and a Carmichael counterexample.

**Unranked: Feit–Thompson.** If the 1971 search really is the last word, a search for common factors r ≡ 1 (mod 2pq) up to 10^12 is cheap and would be a record. I would not rank it until the Dilcher–Knauer paper has been read.

Two cross-cutting points:

- Discovery odds are near zero almost everywhere. The problems with a real chance of producing a new object are the 1/p-type ones (all expensive) and the sequence extensions (A228562, A389878, new Giuga or primary pseudoperfect numbers), which are affordable but do not settle a conjecture.
- For a Lehmer-totient project specifically, items 4 and 3 reuse the most machinery, and the solved Subbarao problem is the natural calibration target.

### Gaps

- I could not confirm that nobody has privately extended the Grimm, Wolstenholme-converse or Waring frontiers; "no extension found" rests on web and arXiv searches only.
- The cost of the eleven-factor step for friends of 10, and of the full eight-factor quasiperfect elimination, is not stated in the papers.
- My Grimm and Wolstenholme estimates assume the reductions described above work as sketched; neither original method was available to check against.

## Key question 4: For the top problems by tractability, what would a first computational project look like?

### Takeaway

Each of the top five has a concrete "reproduce this published number first" milestone and an unambiguous definition of a new record. A sensible warm-up before any of them is to re-find the 2025 solution of Subbarao's congruence, since it exercises the same totient-equation search that Lehmer's problem needs.

### Cited Findings

- Warm-up target: the composite solutions 25643985470955911102 and 2920753547351330241632880335 of φ(m)τ(m) + 2 ≡ 0 (mod m); the sequence is flagged "more", and solutions above 4 are squarefree with quotient of opposite parity. **[P]** — [OEIS A389878](https://oeis.org/A389878)
- Grimm reproduction target: all n < 1.9×10^10. **[A]** — [Laishram and Murty, arXiv:1306.0765](https://arxiv.org/abs/1306.0765)
- Wolstenholme reproduction targets below 10^9: 27173 = 29·937 and 2001341 = 787·2543 (mod n), and 283686649 = 16843² (mod n²). **[A]** — [Meštrović survey, arXiv:1111.3057](https://arxiv.org/abs/1111.3057). Next known term: 16024189487. **[P]** (data) — [OEIS A228562](https://oeis.org/A228562)
- Friend-of-10 reproduction target: the certifier `core/omega_k.gp`, 157,210,962 nodes for ten factors; code at elliptic.group/files/solitary10-gp.tar.bz2 and the Python project caioross/solitary10 (which eliminates eight or fewer factors). **[P]** — [Fifka, arXiv:2611.28126](https://arxiv.org/abs/2611.28126)
- Deaconescu reproduction target: odd, squarefree, at least seven prime factors, n < 2^(2^K+K) − 2^(2^(K−1)+K). **[P]** — [Hasanalizade, arXiv:2206.10355](https://arxiv.org/abs/2206.10355)
- Gilbreath reproduction targets: depth 635 at 10^13 and 693 at 10^14, with block size about 10^7 primes and overlap in the thousands. **[P]** — [Colonna](https://www.lactamme.polytechnique.fr/Mosaic/descripteurs/GilbreathConjecture.01.Ang.html); [Plouffe, arXiv:2510.06688](https://arxiv.org/abs/2510.06688)
- Quasiperfect tooling: function `res_solve_sigma_abc()` in `sigma_linear_eq.sage`, repository maxale/multiplicative_functions. **[P]** — [Alekseyev, arXiv:2601.17832](https://arxiv.org/abs/2601.17832)

### Inferences

**Warm-up (days): Subbarao's congruence.** For squarefree m with r prime factors the condition is 2^r·φ(m) + 2 = K·m. Re-find the 20-digit solution with a search over prime sets, then try to determine the next term of A389878. This is a Lehmer-type equation with a known answer, which makes it a good correctness test.

**Project A: Grimm's conjecture.**
- Reproduce first: confirm the conjecture for every prime gap below 1.9×10^10 by sieving, assigning each composite its largest prime factor, and running a bipartite matching only where two numbers in a gap collide.
- Then: restrict attention to numbers smooth relative to the gap length and push to 10^13, then 10^15.
- New record: any verified bound above 1.9×10^10 with published code and a log of the hardest intervals. A stretch goal is to combine with the maximal-gap tables to 2^64.

**Project B: converse of Wolstenholme.**
- Reproduce first: McIntosh's three small facts above, then the term 16024189487.
- Then: enumerate prime pairs (p, q) with the split congruences to cover all two-prime n up to 10^12, and extend to three primes.
- New record: Jones's question verified beyond 10^9, or a fourth term of A228562.

**Project C: a friend of 10.**
- Reproduce first: run the published certifier for eight, nine and ten factors and match the node counts.
- Then: write an independent implementation in a compiled language and compare; attempt eleven factors.
- New record: "at least twelve distinct prime factors", or a size bound above 10^38.

**Project D: Deaconescu's problem.**
- Reproduce first: the seven-factor bound, and a brute-force scan of odd squarefree n to 10^12.
- Then: adapt the Lehmer prime-set search (S₂(n) and φ(n) must be coprime, which prunes heavily) to raise the factor bound.
- New record: any factor bound above seven, and the first explicit size bound.

**Project E: Gilbreath's conjecture.**
- Reproduce first: Odlyzko's 10^13 with depth 635, using a fast prime generator and byte-wide difference rows.
- Then: 10^14 (depth 693).
- New record: beyond 1.5×10^15, which also supplies the independent confirmation that range currently lacks.

Quick side projects if a record is wanted for its own sake: ideal Waring past k = 4.716×10^8, Fortune past n = 5300, Carmichael's bound past 10^(10^10).

### Gaps

- None of these project sketches has been tested; the algorithms for A, B and D are my own outlines.
- I did not check the licences or the current state of the public code for projects C and the quasiperfect solver.
- Whether a compiled reimplementation of Alekseyev's solver is already under way (he lists it as future work) is unknown.
