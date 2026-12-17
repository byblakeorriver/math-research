"""Tests for chance_model.py."""
import unittest

import chance_model as C
import solution_search as S
import wolstenholme as W


class TestConditionCounts(unittest.TestCase):
    def test_counts_equal_direct_computation_in_a_small_box(self):
        p_max, q_max = 60, 3000
        a = b = allowed = 0
        both = []
        for p in W.primes_up_to(p_max):
            if p < 5:
                continue
            wp = W.w(p)
            for q in W.primes_up_to(q_max):
                if q <= 2 * p:
                    continue
                hit_a = wp % q == 1
                hit_b = W.w(q) % p == 1
                a += hit_a
                b += hit_b
                allowed += W.digits_allow(q, p)
                if hit_a and hit_b:
                    both.append((p, q))
        counts = C.condition_counts(p_max, q_max)
        self.assertEqual(counts['a_found'], a)
        self.assertEqual(counts['b_found'], b)
        self.assertEqual(counts['allowed'], allowed)
        self.assertEqual(counts['both'], both)
        self.assertEqual(both, [(29, 937)])

    def test_predictions_are_the_stated_sums(self):
        counts = C.condition_counts(30, 500)
        a = b = 0.0
        for p in (5, 7, 11, 13, 17, 19, 23, 29):
            qs = [q for q in W.primes_up_to(500) if q > 2 * p]
            a += sum(1.0 / q for q in qs)
            b += sum(W.digits_allow(q, p) for q in qs) / (p - 1)
        self.assertAlmostEqual(counts['a_predicted'], a, places=9)
        self.assertAlmostEqual(counts['b_predicted'], b, places=9)


class TestForecast(unittest.TestCase):
    def test_close_to_the_sum_over_actual_primes(self):
        # the forecast replaces the primes q by their density; compare with the real primes
        limit = 3_000_000
        exact = 0.0
        for p in W.primes_up_to(S.largest_prime_needed(limit)):
            if p < 5:
                continue
            for q in W.primes_up_to(limit // p):
                if q > 2 * p and W.digits_allow(q, p):
                    exact += 1.0 / (q * (p - 1))
        forecast = C.expected_two_prime(limit)
        self.assertGreater(exact, 0.2)
        self.assertLess(abs(forecast - exact), 0.1 * exact)

    def test_grows_with_the_bound(self):
        values = [C.expected_two_prime(10 ** k) for k in (6, 8, 10, 12)]
        self.assertEqual(values, sorted(values))
        self.assertLess(values[-1], 1.0)

    def test_smallest_prime_that_can_still_give_a_new_solution(self):
        # q divides w(p) - 1, so q <= w(p) - 1: a new n = p·q > bound needs p·(w(p) - 1) > bound
        self.assertEqual(C.smallest_open_prime(2 * 10 ** 10), 19)
        p = C.smallest_open_prime(10 ** 12)
        self.assertGreater(p * (W.w(p) - 1), 10 ** 12)
        self.assertEqual(p, 23)


if __name__ == '__main__':
    unittest.main()
