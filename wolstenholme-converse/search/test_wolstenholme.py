"""Tests for wolstenholme.py: the slow, exact arithmetic that everything else is checked against."""
import unittest
from math import comb

import wolstenholme as W

# OEIS A136327: numbers k > 1 with binomial(2k-1, k-1) == 1 (mod k), as listed on 2026-12-16.
A136327 = [2, 3, 5, 7, 9, 11, 13, 17, 19, 23, 25, 29, 31, 37, 41, 43, 47, 49, 53, 59, 61, 67, 71,
           73, 79, 83, 89, 97, 101, 103, 107, 109, 113, 121, 125, 127, 131, 137, 139, 149, 151,
           157, 163, 167, 169, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239,
           241, 251]
KNOWN = ((29, 937), (787, 2543), (69239, 231433))      # the three known n = p*q (McIntosh 1995)


class TestBinomial(unittest.TestCase):
    def test_first_values(self):
        self.assertEqual([W.w(n) for n in range(1, 7)], [1, 3, 10, 35, 126, 462])

    def test_wolstenholme_theorem_holds_for_primes(self):
        for p in W.primes_up_to(300):
            if p >= 5:
                self.assertEqual(W.w(p) % p ** 3, 1, p)

    def test_odd_only_at_powers_of_two(self):
        # Kummer: the power of 2 in binomial(2n, n) is the number of 1 bits of n
        for n in range(1, 3000):
            self.assertEqual(W.w(n) % 2 == 1, n & (n - 1) == 0, n)

    def test_babbage_congruence_holds_for_three(self):
        self.assertEqual(W.w(3) % 9, 1)
        self.assertNotEqual(W.w(3) % 27, 1)


class TestPrimes(unittest.TestCase):
    def test_sieve(self):
        self.assertEqual(W.primes_up_to(30), [2, 3, 5, 7, 11, 13, 17, 19, 23, 29])
        self.assertEqual(len(W.primes_up_to(10 ** 6)), 78498)

    def test_is_prime_agrees_with_sieve(self):
        sieve = set(W.primes_up_to(20000))
        for n in range(20001):
            self.assertEqual(W.is_prime(n), n in sieve, n)

    def test_is_prime_rejects_strong_pseudoprimes(self):
        # composites that fool Miller-Rabin for the bases 2,3,5,7 and for all bases up to 17
        for n in (3215031751, 341550071728321, 561, 1105, 1729, 16843 ** 2, 29 * 937):
            self.assertFalse(W.is_prime(n), n)

    def test_is_prime_accepts_large_primes(self):
        for n in (231433, 2124679, 10 ** 12 + 39, 2 ** 61 - 1):
            self.assertTrue(W.is_prime(n), n)

    def test_factorize(self):
        self.assertEqual(W.factorize(1), {})
        self.assertEqual(W.factorize(360), {2: 3, 3: 2, 5: 1})
        self.assertEqual(W.factorize(27173), {29: 1, 937: 1})
        self.assertEqual(W.factorize(16843 ** 2), {16843: 2})
        self.assertEqual(W.factorize(16024189487), {69239: 1, 231433: 1})

    def test_factorize_numbers_without_small_factors(self):
        cases = {
            1000003 * 1000033: {1000003: 1, 1000033: 1},
            1000003 ** 2: {1000003: 2},
            1009 * 1013 * 1019: {1009: 1, 1013: 1, 1019: 1},
            1009 ** 3 * 3: {3: 1, 1009: 3},
            999983 * 999979 * 7: {7: 1, 999979: 1, 999983: 1},
            2124679 ** 2: {2124679: 2},
            (10 ** 12 + 39) * 5: {5: 1, 10 ** 12 + 39: 1},
        }
        for n, expected in cases.items():
            self.assertEqual(W.factorize(n), expected, n)

    def test_factorize_multiplies_back(self):
        for n in list(range(2, 3000)) + [10 ** 12 - k for k in range(1, 200)]:
            product = 1
            for p, a in W.factorize(n).items():
                self.assertTrue(W.is_prime(p), (n, p))
                product *= p ** a
            self.assertEqual(product, n)


class TestDirectSolutions(unittest.TestCase):
    def test_matches_oeis_list(self):
        self.assertEqual(W.direct_solutions(251), A136327)

    def test_composite_solutions_below_30000(self):
        ps = W.primes_up_to(173)
        expected = sorted({p * p for p in ps if p >= 3}
                          | {p ** 3 for p in ps if p >= 5 and p ** 3 <= 30000}
                          | {27173})
        expected = [n for n in expected if n <= 30000]
        found = [n for n in W.direct_solutions(30000) if not W.is_prime(n)]
        self.assertEqual(found, expected)

    def test_every_prime_below_30000_is_a_solution(self):
        found = [n for n in W.direct_solutions(30000) if W.is_prime(n)]
        self.assertEqual(found, W.primes_up_to(30000))


class TestDigitRule(unittest.TestCase):
    def test_table_of_central_binomials(self):
        for p in (3, 5, 7, 11, 13, 101, 787):
            self.assertEqual(W.central_binomials(p),
                             [comb(2 * d, d) % p for d in range((p - 1) // 2 + 1)])

    def test_single_central_binomial(self):
        for p in (3, 7, 101, 787):
            for d in (0, 1, 2, (p - 1) // 2, p - 1):
                self.assertEqual(W.central_binomial_mod(d, p), comb(2 * d, d) % p, (d, p))

    def test_rule_equals_direct_computation(self):
        ws = [None] + [W.w(n) for n in range(1, 2500)]
        for p in W.primes_up_to(60)[1:]:
            table = W.central_binomials(p)
            for n in range(1, 2500):
                self.assertEqual(W.one_mod_prime(n, p, table), ws[n] % p == 1, (n, p))
                if n % 97 == 0:
                    self.assertEqual(W.one_mod_prime(n, p), ws[n] % p == 1, (n, p))

    def test_known_solutions_pass_for_both_primes(self):
        for p, q in KNOWN:
            self.assertTrue(W.one_mod_prime(p * q, p), (p, q))
            self.assertTrue(W.one_mod_prime(p * q, q), (p, q))

    def test_known_solutions_split_into_one_condition_per_prime(self):
        # w(pq) ≡ 1 (mod pq) exactly when w(p) ≡ 1 (mod q) and w(q) ≡ 1 (mod p)
        for p, q in KNOWN:
            self.assertEqual(W.w(p) % q, 1, (p, q))
            self.assertEqual(W.w(q) % p, 1, (p, q))
            self.assertGreater(q, 2 * p)

    def test_neighbours_of_a_known_solution_fail(self):
        self.assertFalse(W.one_mod_prime(29 * 941, 29) and W.one_mod_prime(29 * 941, 941))
        self.assertFalse(W.one_mod_prime(31 * 937, 31) and W.one_mod_prime(31 * 937, 937))


class TestPrimePowers(unittest.TestCase):
    def test_equals_direct_computation(self):
        for p, a in ((2, 1), (2, 3), (2, 5), (3, 1), (3, 2), (3, 4), (5, 2), (5, 3), (7, 2), (11, 2), (13, 3)):
            q = p ** a
            extra = [q, 2 * q, 3 * q + 1, 12345, 54321, q * q if q * q <= 60000 else 5 * q]
            for n in list(range(1, 700)) + extra:
                self.assertEqual(W.w_mod_prime_power(n, p, a), W.w(n) % q, (n, p, a))

    def test_without_a_table_equals_direct_computation(self):
        saved = W.TABLE_LIMIT
        W.TABLE_LIMIT = 30                      # force the route that needs no table
        try:
            for p, a in ((5, 2), (5, 3), (7, 2), (7, 3), (11, 2), (13, 2)):
                q = p ** a
                if q <= 30:
                    continue
                for k in (1, 2, 3, 4, 6, 8, 9, 12, 16, 17, 23, 29, 31, 37, 100, 101):
                    if k % p:
                        n = k * q
                        self.assertEqual(W.w_mod_prime_power(n, p, a), W.w(n) % q, (n, p, a))
        finally:
            W.TABLE_LIMIT = saved

    def test_refuses_what_it_cannot_decide(self):
        saved = W.TABLE_LIMIT
        W.TABLE_LIMIT = 30
        try:
            with self.assertRaises(W.Undecided):
                W.w_mod_prime_power(3 ** 4 * 5, 3, 4)       # p = 3 has no reduction
            with self.assertRaises(W.Undecided):
                W.w_mod_prime_power(5 ** 4 * 7, 5, 4)       # exponent above 3
        finally:
            W.TABLE_LIMIT = saved


class TestIsSolution(unittest.TestCase):
    def test_equals_direct_search_below_30000(self):
        self.assertEqual([n for n in range(2, 30001) if W.is_solution(n)], W.direct_solutions(30000))

    def test_known_solutions(self):
        for p, q in KNOWN:
            self.assertTrue(W.is_solution(p * q), (p, q))
        self.assertTrue(W.is_solution(16843 ** 2))              # a prime square always passes
        self.assertFalse(W.is_solution(29 * 941))
        self.assertFalse(W.is_solution(2001341 + 2))

    def test_radical_version_ignores_exponents(self):
        # 333 = 3^2 * 37: w(333) is 1 modulo 3 and modulo 37, but not modulo 9
        self.assertTrue(W.is_solution(333, radical=True))
        self.assertFalse(W.is_solution(333))
        self.assertEqual(W.w(333) % 3, 1)
        self.assertEqual(W.w(333) % 37, 1)
        self.assertNotEqual(W.w(333) % 9, 1)
        for n in (27173, 30899, 61479, 115625, 708831):
            self.assertTrue(W.is_solution(n, radical=True), n)
        for n in (335, 27175, 30901):
            self.assertFalse(W.is_solution(n, radical=True), n)

    def test_radical_version_equals_direct_computation(self):
        value = 1
        for n in range(2, 4000):
            value = value * (4 * n - 2) // n
            if n % 2:
                expected = all(value % p == 1 for p in W.factorize(n))
                self.assertEqual(W.is_solution(n, radical=True), expected, n)

    def test_high_prime_powers_are_decided_by_a_smaller_power(self):
        # both turned up in the search to 2e10; the full modulus is too large for a table
        self.assertEqual(W.factorize(8559293287), {37: 4, 4567: 1})
        self.assertEqual(W.factorize(12902278763), {11: 6, 7283: 1})
        self.assertFalse(W.is_solution(8559293287))
        self.assertFalse(W.is_solution(12902278763))

    def test_table_method_agrees_with_ljunggren_on_a_large_n(self):
        # w(37^4 · 4567) ≡ w(4567) (mod 37^3), and w(4567) is small enough to compute outright
        self.assertEqual(W.w_mod_prime_power(8559293287, 37, 3), W.w(4567) % 37 ** 3)
        self.assertEqual(W.w_mod_prime_power(12902278763, 11, 3), W.w(7283) % 11 ** 3)

    def test_known_solutions_fail_the_stronger_congruence(self):
        # McIntosh: none of the three satisfies the congruence modulo n^2
        for p, q in KNOWN:
            n = p * q
            self.assertFalse(W.w_mod_prime_power(n, p, 2) == 1 and W.w_mod_prime_power(n, q, 2) == 1, n)


class TestPrimePowerCounterexamples(unittest.TestCase):
    """The search skips prime powers. These checks cover them for the conjecture modulo n^3.

    For p >= 5, Jacobsthal's congruence gives w(p^k) ≡ w(p^(k-1)) (mod p^(3k)), so a prime power
    p^k (k >= 2) with w(p^k) ≡ 1 (mod p^(3k)) forces w(p) ≡ 1 (mod p^6).
    """

    def test_the_two_wolstenholme_primes_stop_at_the_fourth_power(self):
        for p in (16843, 2124679):
            self.assertEqual(W._w_mod_direct(p, p, p ** 4), 1, p)
            self.assertNotEqual(W._w_mod_direct(p, p, p ** 5), 1, p)

    def test_an_ordinary_prime_stops_at_the_third_power(self):
        p = 16831
        self.assertEqual(W._w_mod_direct(p, p, p ** 3), 1)
        self.assertNotEqual(W._w_mod_direct(p, p, p ** 4), 1)

    def test_jacobsthal_on_small_prime_powers(self):
        for p in (5, 7, 11):
            for k in (2, 3):
                self.assertEqual(W.w(p ** k) % p ** (3 * k), W.w(p ** (k - 1)) % p ** (3 * k), (p, k))

    def test_no_power_of_three_up_to_1e16_is_one_modulo_243(self):
        k = 2
        while 3 ** k <= 10 ** 16:
            self.assertEqual(W.w_mod_prime_power(3 ** k, 3, 5), 10, k)
            k += 1
        self.assertEqual(k, 34)

    def test_no_power_of_two_up_to_1e16_is_one_modulo_64(self):
        k = 2
        while 2 ** k <= 10 ** 16:
            self.assertEqual(W.w_mod_prime_power(2 ** k, 2, 6), 35, k)
            k += 1
        self.assertEqual(k, 54)


if __name__ == '__main__':
    unittest.main()
