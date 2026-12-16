"""Tests for residue_class.py.  Run with:  python3 -m unittest -v   (from this directory)

Every expected value here is either written out by hand or produced by plain
trial division inside the test, never by the code under test.
"""

import math
import unittest

import residue_class as R


def trial_division(c, a, r):
    """Every (d, e) with d*e = c, d <= e and d = e = r (mod a), by testing each d."""
    found = []
    for d in range(1, math.isqrt(c) + 1):
        if c % d == 0 and d % a == r and (c // d) % a == r:
            found.append((d, c // d))
    return found


class ClassDivisorPairs(unittest.TestCase):
    def test_finds_the_only_pair_of_170_in_the_class_3_mod_7(self):
        # 170 = 10 * 17, and 10 and 17 are the only divisors of 170 that are 3 mod 7.
        self.assertEqual(R.class_divisor_pairs(170, 7, 3), [(10, 17)])

    def test_finds_a_pair_whose_smaller_member_is_the_residue_itself(self):
        # 72 = 3 * 24; 3 is the smallest positive number that is 3 mod 7.
        self.assertEqual(R.class_divisor_pairs(72, 7, 3), [(3, 24)])

    def test_finds_a_pair_of_equal_divisors(self):
        self.assertEqual(R.class_divisor_pairs(100, 7, 3), [(10, 10)])

    def test_agrees_with_trial_division_on_every_small_input(self):
        for a in range(2, 24):
            for r in range(1, a):
                if math.gcd(r, a) != 1:
                    continue
                for c in range(1, 1500):
                    self.assertEqual(R.class_divisor_pairs(c, a, r), trial_division(c, a, r), (c, a, r))

    def test_agrees_with_trial_division_when_the_modulus_is_tiny_next_to_c(self):
        # Here c is far above a**3, so many candidate sums have to be tested.
        for a, r in ((2, 1), (3, 2), (5, 3), (11, 7)):
            for c in range(2_000_000, 2_000_400):
                self.assertEqual(R.class_divisor_pairs(c, a, r), trial_division(c, a, r), (c, a, r))

    def test_finds_a_planted_pair_at_search_size_when_the_modulus_is_large(self):
        a = 10**20 + 39
        r = 12345678901234567891
        self.assertEqual(math.gcd(r, a), 1)
        d = r + a * 5
        e = r + a * 10**19
        self.assertLess(d * e, a**3)  # the regime of almost every problem in the 15-prime search
        self.assertIn((d, e), R.class_divisor_pairs(d * e, a, r))

    def test_finds_a_planted_pair_at_search_size_when_the_modulus_is_small(self):
        a = 60_000_000_000_001
        r = 20_000_000_000_000
        self.assertEqual(math.gcd(r, a), 1)
        d = r + a * 3_000_000
        e = r + a * 200_000_000_000_000
        self.assertGreater(d * e, 10**6 * a**3)  # the regime of the hardest problems
        self.assertIn((d, e), R.class_divisor_pairs(d * e, a, r))

    def test_finds_a_planted_pair_with_a_very_small_divisor_when_the_modulus_is_small(self):
        a = 60_000_000_000_001
        r = 20_000_000_000_000
        d = r + a * 2
        e = r + a * 3 * 10**21
        self.assertGreater(d * e, 10**6 * a**3)
        self.assertIn((d, e), R.class_divisor_pairs(d * e, a, r))

    def test_every_pair_returned_at_search_size_is_genuine(self):
        a = 60_000_000_000_001
        r = 20_000_000_000_000
        c = (r + a * 3_000_000) * (r + a * 200_000_000_000_000)
        pairs = R.class_divisor_pairs(c, a, r)
        self.assertTrue(pairs)
        for d, e in pairs:
            self.assertEqual(d * e, c)
            self.assertLessEqual(d, e)
            self.assertEqual((d % a, e % a), (r, r))

    def test_refuses_a_class_that_has_no_inverse(self):
        with self.assertRaises(ValueError):
            R.class_divisor_pairs(100, 6, 3)

    def test_refuses_a_residue_outside_the_modulus(self):
        for a, r in ((7, 0), (7, 7), (1, 0)):
            with self.assertRaises(ValueError):
                R.class_divisor_pairs(100, a, r)


def scan_every_p(a, b, c):
    """Every (p, q), p <= q, with (a*p - b)*(a*q - b) = c and a*p > b, by testing each p."""
    found = []
    p = b // a + 1
    while (a * p - b) ** 2 <= c:
        d = a * p - b
        if c % d == 0 and (c // d + b) % a == 0:
            found.append((p, (c // d + b) // a))
        p += 1
    return found


def last_two_problem(primes, s):
    """The numbers a, b, c of the last-two-primes identity for a set of primes, quotient 2."""
    m = math.prod(primes)
    f = math.prod(p - 1 for p in primes)
    b = 2 * f
    a = b - m
    return a, b, b * m - s * a


class TwoPrimePairs(unittest.TestCase):
    def test_recovers_the_last_two_primes_of_a_known_solution_of_the_sister_equation(self):
        # 3 * 5 * 17 * 353 * 929 * 83623937 = 6992962672132095 satisfies phi(n) | n + 1.
        # For the first four primes: m = 90015, f = 45056, so b = 90112, a = 97,
        # c = 90112 * 90015 + 97 = 8111431777.
        self.assertEqual(last_two_problem((3, 5, 17, 353), -1), (97, 90112, 8111431777))
        self.assertIn((929, 83623937), R.two_prime_pairs(97, 90112, 8111431777))

    def test_agrees_with_a_scan_of_every_p_for_the_sister_equation(self):
        # In each set no prime is 1 more than a multiple of another, which makes gcd(a, b) = 1.
        for primes in ((3, 5, 23), (3, 5, 17, 353), (3, 5, 17, 263), (3, 5, 53), (3, 5, 29), (3, 11)):
            a, b, c = last_two_problem(primes, -1)
            self.assertGreater(a, 1, primes)
            self.assertEqual(R.two_prime_pairs(a, b, c), scan_every_p(a, b, c), primes)

    def test_agrees_with_a_scan_of_every_p_on_made_up_coefficients(self):
        # Nothing in the identity needs a, b, c to come from primes.
        for a in range(2, 30):
            for b in range(a + 1, 4 * a):
                if math.gcd(a, b) != 1:
                    continue
                r = -b % a
                for u, v in ((0, 0), (0, 5), (1, 1), (1, 40), (2, 3), (7, 900), (30, 31)):
                    c = (r + a * u) * (r + a * v)
                    self.assertEqual(R.two_prime_pairs(a, b, c), scan_every_p(a, b, c), (a, b, c))


if __name__ == "__main__":
    unittest.main()
