"""Tests for lehmer.py.  Run with:  python3 -m unittest -v   (from this directory)"""

import math
import random
import unittest

import lehmer as L

# Composite solutions of phi(n) | n + 1, by number of prime factors.
PLUS_ONE_SOLUTIONS = {
    2: [(3, 5)],
    3: [(3, 5, 17)],
    4: [(3, 5, 17, 257)],
    5: [(3, 5, 17, 353, 929), (3, 5, 17, 257, 65537)],
    6: [(3, 5, 17, 353, 929, 83623937)],
}


def slow_is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))


class PrimalityAndFactoring(unittest.TestCase):
    def test_is_prime_matches_trial_division(self):
        for n in list(range(0, 3000)) + list(range(L.SIEVE_LIMIT - 50, L.SIEVE_LIMIT + 2000)):
            self.assertEqual(L.is_prime(n), slow_is_prime(n), n)

    def test_is_prime_on_large_known_values(self):
        self.assertTrue(L.is_prime(2**61 - 1))
        self.assertTrue(L.is_prime(83623937))
        self.assertFalse(L.is_prime(2**61 + 1))
        self.assertFalse(L.is_prime(6992962672132097))
        # Carmichael numbers and a strong pseudoprime to bases 2, 3, 5, 7
        for n in (561, 1105, 1729, 3215031751, 9746347772161):
            self.assertFalse(L.is_prime(n), n)

    def test_primes_after_crosses_the_sieve_boundary(self):
        start = L.SIEVE_LIMIT - 200
        got = []
        for p in L.primes_after(start):
            if p > L.SIEVE_LIMIT + 400:
                break
            got.append(p)
        want = [n for n in range(start + 1, L.SIEVE_LIMIT + 401) if slow_is_prime(n)]
        self.assertEqual(got, want)

    def test_factorize_round_trip(self):
        rng = random.Random(1932)
        samples = [1, 2, 4, 97, 2**40, 3**20 * 7, 1000003**2, 1000003 * 1000033, (2**31 - 1) * (2**61 - 1)]
        samples += [rng.randrange(1, 10**18) for _ in range(300)]
        for n in samples:
            fac = L.factorize(n)
            self.assertEqual(math.prod(p**e for p, e in fac.items()), n)
            self.assertTrue(all(L.is_prime(p) for p in fac), (n, fac))

    def test_divisors(self):
        self.assertEqual(sorted(L.divisors(L.factorize(360))), [d for d in range(1, 361) if 360 % d == 0])


class ExactSolvers(unittest.TestCase):
    def test_last_prime_candidates_match_enumeration(self):
        rng = random.Random(7)
        hits = 0
        for _ in range(4000):
            f = rng.randrange(1, 60)
            m = rng.randrange(1, 120)
            k = m // f + 1 + rng.randrange(0, 3)
            s = rng.choice((1, -1))
            want = [q for q in range(2, 400) if m * q - s == k * f * (q - 1)]
            got = [q for q in L.last_prime_candidates(m, f, k, s) if q < 400]
            self.assertEqual(got, want, (m, f, k, s))
            hits += len(want)
        self.assertGreater(hits, 100)

    def test_pair_candidates_match_linear_solve(self):
        # Independent derivation: for a fixed p the equation is linear in q.
        rng = random.Random(11)
        hits = 0
        for _ in range(3000):
            f = rng.randrange(1, 200)
            m = rng.randrange(1, 400)
            k = m // f + 1 + rng.randrange(0, 2)
            s = rng.choice((1, -1))
            p_min = rng.randrange(2, 12)
            a, b = k * f - m, k * f
            want = []
            for p in range(p_min, 6000):
                den = a * p - b
                if den <= 0:
                    continue
                num = b * (p - 1) - s
                if num % den == 0 and num // den > p:
                    want.append((p, num // den))
            for scan_limit in (0, 10**9):  # always factor, always scan
                got = L.pair_candidates(m, f, k, s, p_min, scan_limit)
                self.assertEqual(got, want, (m, f, k, s, p_min, scan_limit))
            for p, q in want:
                self.assertEqual(m * p * q - s, k * f * (p - 1) * (q - 1))
            hits += len(want)
        self.assertGreater(hits, 100)  # guard against a vacuous comparison


    def test_wheel_scan_matches_plain_scan(self):
        # The wheel may only drop p that are <= 13-smooth-divisible or 1 mod an excluded prime.
        rng = random.Random(13)
        hits = 0
        for trial in range(400):
            prefix = tuple(sorted(rng.sample((3, 5, 7, 11, 13, 17, 19, 23), rng.randrange(0, 4))))
            residues = L.wheel_for(prefix)
            a = rng.randrange(1, 50)
            b = rng.randrange(0, a * 3)
            p_lo = max(b // a + 1, rng.randrange(1, 200))
            p_hi = p_lo + rng.choice((0, 5, 300, 40_000, 95_000))
            # build c with planted divisors of the form a*p - b
            planted = [rng.randrange(p_lo, p_hi + 1) for _ in range(3)]
            c = math.prod(a * p - b for p in planted)
            plain, tested_plain = L._scan(a, b, c, p_lo, p_hi, None)
            wheel, tested_wheel = L._scan(a, b, c, p_lo, p_hi, residues)
            allowed = [
                p for p in plain
                if p <= 13 or (all(p % l for l in L.WHEEL_PRIMES) and all(p % l != 1 for l in prefix if l <= 13))
            ]
            self.assertEqual(sorted(wheel), allowed, (prefix, a, b, p_lo, p_hi))
            self.assertEqual(tested_plain, p_hi - p_lo + 1)
            self.assertLessEqual(tested_wheel, tested_plain)
            hits += len(allowed)
        self.assertGreater(hits, 100)  # guard against a vacuous comparison

    def test_wheel_residue_counts(self):
        self.assertEqual(len(L.wheel_for(())), 1 * 2 * 4 * 6 * 10 * 12)
        self.assertEqual(len(L.wheel_for((5, 7, 13))), 1 * 2 * 3 * 5 * 10 * 11)
        self.assertEqual(len(L.wheel_for((3, 5, 17))), 1 * 1 * 3 * 6 * 10 * 12)


class TreeSearch(unittest.TestCase):
    def test_finds_every_known_solution_of_the_plus_one_variant(self):
        for num_primes, want in PLUS_ONE_SOLUTIONS.items():
            got, _ = L.tree_search(num_primes, s=-1)
            self.assertEqual(got, want, num_primes)
            for primes in got:
                n = math.prod(primes)
                self.assertEqual((n + 1) % math.prod(p - 1 for p in primes), 0)

    def test_three_divides_n_forces_k_congruent_to_s(self):
        for solutions in PLUS_ONE_SOLUTIONS.values():
            for primes in solutions:
                k = (math.prod(primes) + 1) // math.prod(p - 1 for p in primes)
                self.assertEqual(k % 3, 2)

    def test_no_lehmer_number_with_at_most_six_prime_factors(self):
        # Lehmer 1932: a composite solution has at least seven prime factors.
        for num_primes in range(2, 7):
            got, _ = L.tree_search(num_primes, s=1)
            self.assertEqual(got, [], num_primes)

    def test_naive_mode_agrees_with_pair_mode(self):
        for s in (1, -1):
            for num_primes in range(2, 6):
                fast, _ = L.tree_search(num_primes, s, mode="pairs")
                slow, _ = L.tree_search(num_primes, s, mode="naive")
                self.assertEqual(fast, slow, (s, num_primes))

    def test_scan_and_factor_paths_agree(self):
        for s in (1, -1):
            for num_primes in range(2, 7):
                scanned, a = L.tree_search(num_primes, s, scan_limit=10**7)
                factored, b = L.tree_search(num_primes, s, scan_limit=0)
                self.assertEqual(scanned, factored, (s, num_primes))
                self.assertEqual(a.pair_factorings, 0)
                self.assertEqual(b.pair_scans, 0)

    def test_wheel_does_not_change_the_answer(self):
        for s in (1, -1):
            for num_primes in range(2, 7):
                with_wheel, a = L.tree_search(num_primes, s, use_wheel=True)
                without, b = L.tree_search(num_primes, s, use_wheel=False)
                self.assertEqual(with_wheel, without, (s, num_primes))
                self.assertLessEqual(a.scan_candidates, b.scan_candidates)
        for num_primes in range(7, 13):
            with_wheel, a = L.tree_search(num_primes, 1, use_wheel=True)
            without, b = L.tree_search(num_primes, 1, use_wheel=False)
            self.assertEqual(with_wheel, without, num_primes)
            self.assertEqual(a.nodes, b.nodes)

    def test_seven_prime_factors_of_the_plus_one_variant(self):
        # Uses the factoring path: the range of p below 3*5*17*257*65537 is ~4e9 wide.
        got, stats = L.tree_search(7, s=-1)
        self.assertEqual(got, [])
        self.assertGreater(stats.pair_factorings, 0)
        self.assertEqual(stats.unproven_factorings, 0)

    def test_brute_force_agrees_with_tree(self):
        limit = 1_000_000
        for s in (1, -1):
            tree = sorted(
                math.prod(primes)
                for num_primes in range(2, 8)
                for primes in L.tree_search(num_primes, s)[0]
                if math.prod(primes) <= limit
            )
            self.assertEqual(L.brute_force(limit, s), tree, s)
        self.assertEqual(L.brute_force(limit, -1), [15, 255, 65535])
        self.assertEqual(L.brute_force(limit, 1), [])

    def test_verify_rejects_non_solutions(self):
        self.assertTrue(L.verify((3, 5), -1))
        self.assertFalse(L.verify((3, 5), 1))
        self.assertFalse(L.verify((3, 3, 5), -1))
        self.assertFalse(L.verify((3, 5, 15), -1))


if __name__ == "__main__":
    unittest.main()
