# Maeda's conjecture: frontier check

Written 2026-12-17. This is a check of how far the problem has been taken, done in one session
by direct reading: the original paper, Maeda's survey, the 2012 computation and its public
data, and a listing of arXiv papers. It is not a full literature survey. Section 4 lists what
was not checked.

Notation: S_k is the space of cusp forms of level one and weight k, d its dimension, T_n the
n-th Hecke operator, and "the statement for T_n at weight k" means that the characteristic
polynomial of T_n on S_k is irreducible over Q with Galois group the symmetric group S_d.

## 1. How each claim was checked

| Label | Meaning |
|---|---|
| **read** | The statement was read in the source itself on 2026-12-17. |
| **via** | Reported by another source that was read. The original was not read. |
| **counted** | Counted here from the record headers of the public data (source "Data"). |
| **recomputed** | Arithmetic done here. |
| **simulated** | From a simulation run here with random permutations. It is a model, not the real computation. |
| **memory** | Stated from memory and not re-read on this date. |

The scripts behind "counted" and "simulated", and copies of the papers, are kept in the
working copy under `.local/maeda/`, which is not part of the repository.

## 2. Sources

| Key | Source | How far it was read |
|---|---|---|
| HM97 | H. Hida, Y. Maeda, "Non-abelian base change for totally real fields", Pacific J. Math. 181 (1997), no. 3, 189–217. [PDF](https://msp.org/pjm/1997/181-3/pjm-v181-n3-p09-s.pdf) | Introduction and Section 5 |
| Mae15 | Y. Maeda, "Maeda's conjecture and related topics", RIMS Kôkyûroku Bessatsu B53 (2015), 305–324. [Kyoto repository](https://hdl.handle.net/2433/241290) | Sections 1 and 2, the headings of Section 3, the start of Section 4. Read as extracted text, in which some formulas are garbled |
| GM12 | A. Ghitza, A. McAndrew, "Experimental evidence for Maeda's conjecture on modular forms", [arXiv:1207.3480v2](https://arxiv.org/abs/1207.3480) (3 November 2012); published in Tbilisi Math. J. 5(2) (2012), 55–69 | The arXiv version in full. Of the published version only the abstract, from the Crossref record; the publisher's page refused automated access |
| Data | [github.com/aghitza/maeda](https://github.com/aghitza/maeda): the paper's code and one record per weight. Last commit 2013-02-19, last push 2014-07-18 | The file list, the header of every record, three records opened |
| Ben | P. Bengoechea, "Irreducibility and Galois group of Hecke polynomials", [arXiv:1703.02840](https://arxiv.org/abs/1703.02840), version 4 of 29 May 2020 | Abstract |
| Mar19 | K. Martin, "An on-average Maeda-type conjecture in the level aspect", [arXiv:1912.06911](https://arxiv.org/abs/1912.06911) | Abstract and introduction |
| Tsa12 | P. Tsaknias, "A possible generalization of Maeda's conjecture", [arXiv:1205.3420](https://arxiv.org/abs/1205.3420) | Abstract |
| DT16 | L. Dieulefait, P. Tsaknias, "Possible connection between a generalized Maeda's conjecture and local types", [arXiv:1608.05285](https://arxiv.org/abs/1608.05285) | Abstract |
| DPT18 | L. Dieulefait, A. Pacetti, P. Tsaknias, "On the number of Galois orbits of newforms", [arXiv:1805.10361](https://arxiv.org/abs/1805.10361) | Abstract |
| Ban26 | D. Banerjee and others, "Towards a generalized Maeda conjecture for modular forms with quadratic nebentypus", [arXiv:2605.26771](https://arxiv.org/abs/2605.26771), version 2, first posted 26 May 2026 | Abstract |
| BPR18 | S. Bettin, C. Perret-Gentil, M. Radziwiłł, "A note on the dimension of the largest simple Hecke submodule", [arXiv:1810.02006](https://arxiv.org/abs/1810.02006) | Abstract |
| Wie12 | G. Wiese, "An application of Maeda's conjecture to the inverse Galois problem", [arXiv:1210.7157](https://arxiv.org/abs/1210.7157) | Abstract |
| BGP21 | G. Böckle, P. M. Graef, R. Perkins, on Drinfeld cusp forms, [arXiv:2103.13126](https://arxiv.org/abs/2103.13126) | Abstract |
| NX25 | T. Ni, H. Xue, "Twisted periods of modular forms", [arXiv:2507.17041](https://arxiv.org/abs/2507.17041) | Abstract |
| Listing | Two queries of the arXiv search interface on 2026-12-17: the phrase "Maeda's conjecture" in any field (15 papers), and "Maeda" with "Hecke", "eigenform" or "modular forms" in the abstract (9 papers) | Titles and abstracts |
| Searches | Two web searches on 2026-12-17 for a verification beyond weight 14,000 | Result summaries |

## 3. Claims

### 3.1 The statement and where it comes from

| Claim | Source | Check |
|---|---|---|
| "Conjecture 1.2 (Y. Maeda). The Hecke algebra over Q of S_k(SL_2(Z)) is simple (that is, a single number field) whose Galois closure over Q has Galois group isomorphic to a symmetric group S_n (with n = dim S_k(SL_2(Z)))." | HM97, p. 191 | read |
| "If we could prove the following conjecture of Maeda, we could have substantially generalized our result". "If f ∈ S_k(SL_2(Z)) is liftable to F, then each Galois conjugate of f is F-liftable. Thus if the conjecture holds for k, to prove the proposition, we only need to find one form of weight k liftable to F." | HM97, pp. 191–192 | read |
| Base change was first studied by Doi and Naganuma for quadratic extensions, and its existence was proved by Langlands "for relative prime cyclic cases (so eventually covering all solvable cases)". Hida and Maeda call their approach one to "Langlands' functoriality" from the Galois side. | HM97, introduction | read |
| "About 20 years ago, Maeda observed that φ_k(x) are irreducible over Q for all the cases where dim S_k ≤ 12 and later checked the fact up to k ≤ 468". Lee and Hung and then Buzzard observed the symmetric Galois group in several cases. "This is the origin of Conjecture 1.2." The polynomials were computed with the Eichler–Selberg trace formula. | HM97, Section 5 | read |
| Three primes with patterns (irreducible; one quadratic factor and odd degrees otherwise; a linear factor times an irreducible factor) prove irreducibility and Galois group S_n. The fact was pointed out to Maeda by K. Kubo. | HM97, Proposition 5.1 | read |
| For k = 24 the polynomial of T(2) is x² − 1080x − 20468736, with discriminant 2^6 · 3^2 · 144169. | HM97, Table 1 | read |
| 1080² + 4 · 20468736 = 83,041,344 = 2^6 · 3^2 · 144169. | | recomputed |
| The Hecke fields of degree 2 occur for k = 24, 28, 30, 32, 34, 38; the first is the field of √144169. | Mae15, Section 1 | read |
| H(k) means: S_k is non-splitting (the conjugates of one eigenform span it) and the Galois group of the Hecke field is the symmetric group of degree dim S_k. "Conjecture 1.1. H(k) holds for any k." If the statement holds for T_n for some n ≥ 2, then H(k) holds. | Mae15, Section 1, Lemma 1.2 | read |
| The statement for every T_n "also seems to be called Maeda's conjecture. But it is probably done by Buzzard, not by Maeda". It is stated as "Conjecture 2.1 (Buzzard)". | Mae15, Section 2 | read |
| dim S_k is the whole part of k/12, or one less when k ≡ 2 (mod 12). | GM12, Section 1; Mae15 | read |
| So d = 1 for k = 12, 16, 18, 20, 22, 26 and d = 2 first at k = 24. | | recomputed |
| The conjecture "indicates a behavior that seems to be specific to modular forms of level one on GL_2". | GM12, introduction | read |

### 3.2 Weights checked

| Claim | Source | Check |
|---|---|---|
| Lee–Hung 1995: k ≤ 62, k ≠ 60. Buzzard 1996: k = 12ℓ, ℓ prime, 2 ≤ ℓ ≤ 19. Maeda (HM97): k ≤ 468. Conrey–Farmer 1999: k ≤ 500, k ≡ 0 (mod 4). Farmer–James 2002: k ≤ 2,000. Buzzard–Stein and Kleinerman 2004: k ≤ 3,000. Lim 2005: k ≤ 6,000. | GM12, Table 1 | via |
| The arXiv version of GM12 covers "all weights less than 12 000" (Theorem 1.5: k ≤ 12,000). | GM12 | read |
| The published abstract says "all weights less than 14000". | Crossref record of GM12 | read |
| "Theorem 1.4. H(k) holds for k ≤ 14000." | Mae15 | read |
| "recent work verifies Maeda's conjecture for k ≤ 14000". | Mar19, introduction | read |
| The public data hold 7,092 records, all dated 2012: every even weight from 24 to 14,000 except 26 (6,988 records), and 104 records from 14,784 to 15,000. In that last stretch 14,786, 14,794, 14,802, 14,962 and 14,964 are absent. Weights 14,002 to 14,782 are absent. | Data | counted |
| A record gives the times, the number of primes tried for each type, and for each type the prime found and the polynomial reduced modulo it. | Data (records for weights 24, 13,998 and 15,000) | read |
| No computation beyond these was found: the newest papers in the listing (May 2026, July 2025, 2022) are not computations of this kind, the searches found none, and the repository has no commit after 2013. | Listing; Searches; Data | read |

### 3.3 How GM12 checks a weight, and what it cost

| Claim | Source | Check |
|---|---|---|
| Type I: irreducible modulo p. Type II: distinct factors, one of degree 2, the others of odd degree. Type III: distinct factors, one of prime degree greater than d/2. One prime of each type proves irreducibility and Galois group S_d. | GM12, Lemma 3.4 (Buzzard; Conrey–Farmer) | read |
| The densities of the three types are 1/d, more than 1/(4√d), and more than 1/(3 log d). | GM12, Propositions 3.6, 3.7, 3.10 | read |
| Steps: Victor Miller basis to precision 2(d + 2); matrix of T_2; random primes below 2^20; characteristic polynomial modulo p; factorization. Written in Sage, using FLINT and LinBox. | GM12, Section 4 | read |
| "For weight k = 12 000, the entire verification took about 46 hours. The majority (93%) of the time was spent looking for a prime of type I; this required testing 1 783 primes, and each test took about 87 seconds." | GM12, Section 4 | read |
| Small primes suit the method badly; the discriminant of T_2 "tends to be highly divisible by a lot of small primes". | GM12, Section 4 | read |
| Total time over all records: 53,864 processor hours, 6.1 years. By range: 13 hours up to 2,000; 1,813 from 2,000 to 6,000; 28,380 from 6,000 to 12,000; 20,970 from 12,000 to 14,000; 2,689 for the 104 records above. | Data | counted |
| Share of the time: search for a type I prime 84%, basis 11%, matrix 4%. | Data | counted |
| Type I tries divided by d, for weights from 2,000: mean 1.00, median 0.68. A waiting time with success chance 1/d has mean d and median 0.69 d. | Data | counted; recomputed |
| For weights 10,000 to 14,000 (mean d = 999): 82 tries on average for type II, 10 for type III. | Data | counted |
| For weights 13,900 to 14,000: 51 seconds per type I try, 3.8 hours for the basis, 22.8 hours per weight. The slowest weight overall is 12,150: 149 hours, 6,019 tries. | Data | counted |
| Between weights 4,000 and 14,000 the time per try grew like k^1.85, the time per weight like k^2.97, the basis like k^4.03 (straight-line fits on logarithmic scales, all machines together). The cumulative time grew like K^3.4 between 12,000 and 14,000. | Data | counted |

### 3.4 Theorems

| Claim | Source | Check |
|---|---|---|
| Conrey, Farmer, Wallace (2000): if the statement holds for one T_n at weight k, it holds for T_p for every prime p with p ≢ ±1 (mod 5) or p ≢ ±1 (mod 7), a set of density 5/6. | GM12, Theorem 1.2; Mae15, Theorem 2.2 | via |
| Baba, Murty (2003): if the polynomial of T_p is irreducible for one prime p, the primes where it is reducible number at most N/(log N)^(1+δ) up to N. If the statement holds for one prime, it holds for T_n for all n ≤ d. | GM12, Theorem 1.3; Mae15, Theorems 2.4 and 2.9 | via |
| James, Ono (1998): a condition under which a positive proportion of primes give irreducible polynomials. | Mae15, Theorem 2.8 | via |
| Ahlgren (2008): if the statement holds for one T_n at weight k with d ≥ 2, it holds for T_p for all primes p ≤ 4,000,000 and for T_n for all n ≤ 10,000. | GM12, Theorem 1.4; Mae15, Theorem 2.5 | via |
| Bengoechea: "if there exists n>1 such that T_{n,k}(X) is irreducible and has the full symmetric group as Galois group, then the same is true of T_{p,k}(X) for all primes p." | Ben | read |
| For fixed weight k and level N, the largest simple Hecke submodule of the new subspace has dimension ≫ log log N / log(2p), with p the smallest prime not dividing N. | BPR18 | read |

### 3.5 Consequences

| Claim | Source | Check |
|---|---|---|
| If k ≡ 0 (mod 4) and the eigenforms of weight k form one orbit, then L(f, k/2) ≠ 0 for each of them (Conrey–Farmer). Hence true for k ≤ 12,000 in the arXiv version. | GM12, Corollary 5.1; Mae15, Theorem 3.3 | via |
| With GM12, Hida–Maeda gives base change to a totally real field satisfying ramification conditions for every eigenform of weight up to the bound. | GM12, Section 5.2 | read |
| A cuspidal eigenform of weight up to the bound is divisible by another eigenform only in the cases of a short table (Beyerl, James, Xue). | GM12, Corollary 5.2; Mae15, Theorem 3.5 | via |
| For eigenforms f, g of level one and weights at most 10,000: a_2(f) = a_2(g) only if f = g. | GM12, Corollary 5.3 | read |
| The conjecture implies that for every positive even d and every p in a set of primes of density one, PSL_2(F_{p^d}) is the Galois group of a number field ramified only at p. | Wie12 | read |
| The conjecture implies a non-vanishing result for twisted central L-values. | NX25 | read |
| Maeda's survey also relates the conjecture to the fields of division points of elliptic curves. | Mae15, Section 3 | read (heading only) |

### 3.6 Generalisations

| Claim | Source | Check |
|---|---|---|
| Computational data suggest a generalisation to higher levels and "a possible formula" for the number of Galois orbits of newforms. | Tsa12 | read |
| A formula is proposed for the number of non-CM orbits for all levels and trivial character, with extensions to characters and to totally real fields. | DT16 | read |
| For a square-free level with r prime factors, the generalised conjecture says the newforms form 2^r orbits for all sufficiently large k. | Mar19, introduction | read |
| A lower bound for the number of non-CM orbits is proved for large weight, under assumptions on the level; "numerical evidence suggests that in most cases this lower bound is indeed an equality". | DPT18 | read |
| For quadratic nebentypus a lower bound is proved, and "computations in small weights show that this lower bound is not always attained". | Ban26 | read |
| "There are various reasons why a naive analog of the Maeda conjecture has to fail for Drinfeld cusp forms." | BGP21 | read |
| Maeda's Conjecture 1.7: if an odd prime p ramifies in the Hecke field of weight k, it does in weights k + p − 1 and k + p + 1. Checked for k ≤ 500 by S. Yokoyama in 2012. | Mae15, Section 1 | read |

### 3.7 The alternative certificate (my own idea, not from the literature read)

| Claim | Source | Check |
|---|---|---|
| If a polynomial has a factor of degree a over Q, then modulo every prime some of its factor degrees add up to a. So a set of primes whose patterns leave no such a between 1 and d − 1 proves irreducibility. | | recomputed (elementary) |
| A transitive permutation group of degree d containing a cycle of prime length ℓ > d/2 is primitive: a block of size b > 1 would either contain the whole cycle, forcing ℓ ≤ b ≤ d/2, or be moved through ℓ disjoint blocks, forcing ℓ·b ≤ ℓ. | | recomputed (elementary) |
| Jordan's theorem: a primitive group of degree d that contains a cycle of prime length ℓ ≤ d − 3 contains the alternating group. | Wielandt, "Finite Permutation Groups", Theorem 13.9 | memory |
| So: irreducible, plus a pattern with a factor of prime degree ℓ, d/2 < ℓ ≤ d − 3, plus a pattern that is an odd permutation, gives Galois group S_d. The last two need distinct factors modulo p. | | recomputed |
| Random cycle types, 300 trials for each d. Primes needed by the GM12 certificate: mean 1,131 at d = 1,166; 2,404 at d = 2,500; 8,370 at d = 8,333. By the alternative: mean 10.0, 11.6 and 12.8, with medians 8, 8 and 9 and 90% of trials within 19, 25 and 26. | `.local/maeda/primes_needed.py` | simulated |

## 4. What was not checked

- The published version of GM12 beyond its abstract.
- Every paper marked "via": Lee–Hung, Buzzard, Conrey–Farmer, Farmer–James, Kleinerman, Lim,
  Conrey–Farmer–Wallace, Baba–Murty, James–Ono, Ahlgren, Beyerl–James–Xue.
- The proofs in Ben, DPT18 and Ban26, and whether Ben has appeared in a journal.
- Whether the alternative certificate of section 3.7 is already in the literature, and Jordan's
  theorem against a printed source.
- Any of the public records against an independent computation. Nothing was computed for the
  conjecture itself.
- Databases other than arXiv (MathSciNet, zbMATH, the LMFDB), and papers that cite GM12 without
  using the phrase "Maeda's conjecture".
