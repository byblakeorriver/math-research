"""Tests for conditional_bounds.py.  Run with: python3 -m unittest test_conditional_bounds"""

import math
import unittest
from itertools import combinations

import conditional_bounds as cb


def brute_force_minimum(threshold, universe):
    """Fewest primes from `universe`, no one of them 1 modulo another, with
    product of p/(p-1) above the threshold.  Tries every subset, smallest first."""
    for size in range(1, len(universe) + 1):
        for subset in combinations(universe, size):
            if math.prod(p / (p - 1) for p in subset) <= threshold:
                continue
            if all(q % p != 1 for p in subset for q in subset):
                return size
    return None


class ConditionalBoundsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.primes = cb.odd_primes(20_000_000)

    def test_sieve(self):
        self.assertEqual(self.primes[:8], [3, 5, 7, 11, 13, 17, 19, 23])
        self.assertEqual(len(self.primes), 1_270_606)  # pi(2*10^7) = 1,270,607, minus the prime 2

    def test_bound_never_exceeds_a_real_example(self):
        # The tree gives a lower bound; brute force over a small universe gives an
        # upper bound on the true minimum.  They must agree in order, and here they
        # are equal, so in these cases the bound is exactly the minimum.
        for threshold, min_prime, top in ((1.6, 7, 60), (1.7, 7, 60), (1.8, 7, 75), (2, 5, 85)):
            universe = [p for p in self.primes if min_prime <= p <= top]
            brute = brute_force_minimum(threshold, universe)
            self.assertIsNotNone(brute)
            for depth in (0, 3, 12):
                count, _ = cb.tree_bound(self.primes, threshold, [], min_prime, depth)
                self.assertLessEqual(count["value"], brute, (threshold, min_prime, depth))
            self.assertEqual(count["value"], brute, (threshold, min_prime))

    def test_bound_grows_with_depth(self):
        previous = 0
        for depth in range(0, 9):
            count, _ = cb.tree_bound(self.primes, 3, [], 5, depth)
            self.assertGreaterEqual(count["value"], previous)
            previous = count["value"]

    def test_published_figures(self):
        # Hagis 1988: 3 | n forces at least 298,848 prime factors and n > 10^1,937,042.
        count, size = cb.tree_bound(self.primes, 4, [3], 5, 1)
        self.assertTrue(count["exact"] and size["exact"])
        self.assertEqual(count["value"], 298_848)
        self.assertEqual(count["path"], [-5])
        self.assertEqual(math.floor(size["value"]), 1_937_042)
        # Hagis 1988: k >= 3 forces at least 1,991 prime factors and n > 10^8,171.
        count, size = cb.tree_bound(self.primes, 3, [], 5, 7)
        self.assertEqual(count["value"], 1_991)
        self.assertEqual(math.floor(size["value"]), 8_171)
        # Wall 1980: smallest prime factor >= 7 forces at least 26 prime factors.
        count, _ = cb.tree_bound(self.primes, 2, [], 7, 8)
        self.assertEqual(count["value"], 26)
        # Schuh 1944, Lieuwens 1970: at least 11 prime factors (here for 3 not | n).
        count, _ = cb.tree_bound(self.primes, 2, [], 5, 6)
        self.assertEqual(count["value"], 11)

    def test_exact_arithmetic_confirms_the_deciding_leaves(self):
        for threshold, forced, min_prime, depth, digits in (
            (4, [3], 5, 0, 6_082),
            (3, [], 5, 7, 8_171),
            (2, [], 7, 8, 47),
        ):
            count, size = cb.tree_bound(self.primes, threshold, forced, min_prime, depth)
            for found in (count, size):
                leaf = cb.leaf_primes(self.primes, forced, min_prime, found["path"], found["count"])
                self.assertEqual(len(leaf), found["count"])
                fixed = len(forced) + sum(1 for q in found["path"] if q > 0)
                self.assertEqual(cb.exact_check(leaf, threshold, fixed), digits)

    def test_exact_check_rejects_a_wrong_leaf(self):
        leaf = [5, 7, 11, 13, 17, 19]  # product of p/(p-1) is about 1.95, not above 2
        with self.assertRaises(AssertionError):
            cb.exact_check(leaf, 2, 0)
        with self.assertRaises(AssertionError):
            cb.exact_check(leaf + [23, 29], 2, 0)  # passes 2, but so does one prime fewer


if __name__ == "__main__":
    unittest.main()
