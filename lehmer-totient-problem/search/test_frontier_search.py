"""Tests for frontier_search.py.  Run with:  python3 -m unittest -v   (from this directory)

Expected values are literals taken from published searches, from known solutions
of the sister equation, from an earlier and separately written calculation
(the chance model, kept outside the repository), or from a slow direct test
written inside this file.  None comes from the code under test.
"""

import math
import unittest

import frontier_search as F

# Composite solutions of phi(n) | n + 1, by number of prime factors (all have quotient 2).
PLUS_ONE_SOLUTIONS = {
    3: [(3, 5, 17)],
    4: [(3, 5, 17, 257)],
    5: [(3, 5, 17, 257, 65537), (3, 5, 17, 353, 929)],
    6: [(3, 5, 17, 353, 929, 83623937)],
}

TIGHTEST_TWELVE = (5, 7, 13, 17, 19, 23, 37, 59, 67, 89, 173, 25867)


def slow_is_prime(n):
    return n >= 2 and all(n % d for d in range(2, math.isqrt(n) + 1))


def slow_admissible(prefix, lo, hi):
    return [p for p in range(lo, hi + 1) if slow_is_prime(p) and all((p - 1) % q for q in prefix)]


class QuotientIsTwo(unittest.TestCase):
    def test_holds_for_15_prime_factors(self):
        self.assertTrue(F.quotient_is_two(15))

    def test_holds_up_to_32_prime_factors_and_fails_at_33(self):
        # Bhattacharjee 2026, Lemma 2.3: the product of p/(p-1) over the first 32 primes
        # from 5 on is 2.99315..., so the quotient is 2 for up to 32 prime factors.
        self.assertTrue(F.quotient_is_two(32))
        self.assertFalse(F.quotient_is_two(33))


class Frontier(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sets, cls.nodes = F.frontier(15, 1)
        cls.ranges = [F.next_prime_range(prefix, m, f, 3, 1) for prefix, m, f in cls.sets]

    def test_node_counts_for_15_primes_match_the_published_tree(self):
        # Bhattacharjee 2026 for depth 12; all depths from the survey's own rebuild of that tree.
        self.assertEqual(self.nodes, [1, 6, 18, 30, 34, 37, 41, 56, 103, 218, 616, 3227, 55125])

    def test_number_of_sets_with_room_for_a_13th_prime_matches_the_published_count(self):
        self.assertEqual(sum(1 for lo, hi in self.ranges if lo <= hi), 54985)

    def test_total_length_of_the_ranges_for_the_13th_prime_matches_the_published_total(self):
        self.assertEqual(sum(hi - lo + 1 for lo, hi in self.ranges if lo <= hi), 1_005_384_428)

    def test_the_tightest_set_of_twelve_primes_has_the_range_found_earlier(self):
        ranges = {prefix: rng for (prefix, _, _), rng in zip(self.sets, self.ranges)}
        self.assertEqual(ranges[TIGHTEST_TWELVE], (54_962_376, 164_887_126))


class AdmissiblePrimes(unittest.TestCase):
    def test_matches_a_direct_test_of_every_number(self):
        for prefix, lo, hi in (
            ((), 3, 200),
            ((3,), 4, 400),
            ((5, 7, 13), 14, 3000),
            ((5, 7, 13), 15, 2999),
            ((5, 7, 13, 17, 19, 23, 37, 59, 67, 89, 173), 25855, 30000),
            ((5, 7), 1_000_000, 1_002_000),
        ):
            self.assertEqual(list(F.admissible_primes(prefix, lo, hi)), slow_admissible(prefix, lo, hi), (prefix, lo, hi))

    def test_handles_a_range_of_one_number(self):
        self.assertEqual(list(F.admissible_primes((5,), 29, 29)), [29])
        self.assertEqual(list(F.admissible_primes((5,), 31, 31)), [])  # 31 is 1 more than a multiple of 5
        self.assertEqual(list(F.admissible_primes((5,), 27, 27)), [])  # not prime
        self.assertEqual(list(F.admissible_primes((), 3, 3)), [3])


class ChanceTerms(unittest.TestCase):
    def test_exact_sum_for_one_small_problem_matches_a_direct_sum(self):
        # Sister equation, primes 3, 5, 17, 353: a = 97, b = 90112, c = 8111431777.
        # The next prime p runs over 929 .. 1857 (a*p > b and (a*p - b)^2 < c), t = a*p - b.
        a, b, c = 97, 90112, 8111431777
        primes = (3, 5, 17, 353)
        ps = [p for p in slow_admissible(primes, 354, 3000) if 0 < a * p - b and (a * p - b) ** 2 < c]
        self.assertEqual((ps[0], ps[-1] <= 1857), (929, True))
        want = sum(1 / (a * p - b) for p in ps)
        r = -b % a
        pred, pred_exact, cases, looked_at, best = F.chance_terms(
            a, b, c, r, (b + r) // a, (3, 5, 17), 353, 0.1, t_cut=10**17, exact_span=30000
        )
        self.assertAlmostEqual(pred, want, places=12)
        self.assertAlmostEqual(pred_exact, want, places=12)
        self.assertEqual((cases, looked_at), (float(len(ps)), len(ps)))
        self.assertEqual(best, (1, 929))  # 97 * 929 - 90112 = 1


class Run(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.k12 = F.run(12, exact_span=30000)  # tally every case one by one
        cls.k13 = F.run(13, exact_span=30000)
        cls.k14 = F.run(14, control_every=100)

    def test_number_of_two_prime_problems_matches_the_published_counts(self):
        # Wong 1997: 730 and 29631.  63 is the count for 12 primes from this repository's earlier check.
        self.assertEqual((self.k12.problems, self.k13.problems, self.k14.problems), (63, 730, 29631))

    def test_finds_no_solution_with_13_or_14_prime_factors(self):
        self.assertEqual((self.k13.problems, self.k13.solutions), (730, []))
        self.assertEqual((self.k14.problems, self.k14.solutions), (29631, []))

    def test_finds_every_known_solution_of_the_sister_equation(self):
        for num_primes, want in PLUS_ONE_SOLUTIONS.items():
            self.assertEqual(F.run(num_primes, -1).solutions, want, num_primes)

    def test_reports_the_two_near_solutions_of_the_sister_equation_with_six_factors(self):
        # Five primes and a last factor that is whole but not prime (found earlier by the older engine).
        self.assertEqual(
            F.run(6, -1).near_solutions,
            [(3, 5, 17, 257, 65537, 4294967297), (3, 5, 17, 257, 65729, 22318913)],
        )

    def test_every_planted_pair_is_found_during_a_run(self):
        self.assertGreaterEqual(self.k14.controls_total, 200)  # about 1 in 100 of 29,631 problems
        self.assertEqual(self.k14.controls_missed, 0)

    def test_problems_with_a_short_range_are_also_solved_by_direct_scan(self):
        self.assertGreater(self.k13.scan_checked, 100)
        self.assertEqual(self.k13.scan_mismatches, 0)

    def test_chance_tally_reproduces_the_earlier_exact_figures(self):
        # Earlier calculation: 217 cases, 1.66e-11 expected, smallest t 2.94e+11 at p = 173 (12 primes);
        # 11,936 cases, 1.10e-11, smallest t 6.92e+11 at p = 199 (13 primes).
        k12, k13 = self.k12, self.k13
        self.assertEqual((round(k12.cases), f"{k12.predicted:.2e}", f"{k12.smallest_t:.2e}"), (217, "1.66e-11", "2.94e+11"))
        self.assertEqual(k12.closest, (5, 7, 13, 17, 19, 23, 37, 59, 67, 89, 173))
        self.assertEqual((round(k13.cases), f"{k13.predicted:.2e}", f"{k13.smallest_t:.2e}"), (11936, "1.10e-11", "6.92e+11"))
        self.assertEqual(k13.closest, (5, 7, 13, 17, 19, 23, 37, 59, 83, 109, 173, 199))

    def test_density_estimate_alone_is_close_to_the_exact_tally(self):
        rough = F.run(13, t_cut=0, exact_span=0)
        self.assertEqual(rough.exact_terms, 0)
        self.assertLess(abs(rough.cases / 11936 - 1), 0.10)
        self.assertTrue(0.5 < rough.predicted / 1.10e-11 < 2.0, rough.predicted)

    def test_a_parallel_run_gives_the_same_totals(self):
        two = F.run(13, workers=2, exact_span=30000)
        one = self.k13
        self.assertEqual((two.problems, two.cube, two.solutions, round(two.cases)), (one.problems, one.cube, one.solutions, round(one.cases)))
        self.assertAlmostEqual(two.predicted / one.predicted, 1.0, places=9)

    def test_a_solver_that_finds_nothing_is_caught_by_the_planted_pairs(self):
        original = F.two_prime_pairs
        F.two_prime_pairs = lambda a, b, c, work=None: []
        try:
            broken = F.run(13, control_every=10)
        finally:
            F.two_prime_pairs = original
        self.assertGreater(broken.controls_total, 30)
        self.assertEqual(broken.controls_missed, broken.controls_total)

    def test_a_solver_that_finds_nothing_is_caught_by_the_direct_scan(self):
        # The set 3, 5, 17, 353 has the pair (929, 83623937) and a range short enough to be scanned.
        original = F.two_prime_pairs
        F.two_prime_pairs = lambda a, b, c, work=None: []
        try:
            broken = F.run(6, -1)
        finally:
            F.two_prime_pairs = original
        self.assertGreaterEqual(broken.scan_mismatches, 1)

    def test_refuses_a_number_of_primes_where_the_quotient_need_not_be_two(self):
        with self.assertRaises(ValueError):
            F.run(33)


if __name__ == "__main__":
    unittest.main()
