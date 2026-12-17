"""Tests for solution_search.py, checked against the exact arithmetic in wolstenholme.py."""
import unittest

import solution_search as S
import wolstenholme as W


def brute_members(p, top):
    table = W.central_binomials(p)
    return [m for m in range(1, top + 1) if W.one_mod_prime(m, p, table)]


def brute_radical_solutions(limit):
    """Odd composite n <= limit, not prime powers, with w(n) ≡ 1 modulo each prime factor."""
    spf = list(range(limit + 1))                # smallest prime factor
    for i in range(2, int(limit ** 0.5) + 1):
        if spf[i] == i:
            for j in range(i * i, limit + 1, i):
                if spf[j] == j:
                    spf[j] = i
    found = []
    for n in range(9, limit + 1, 2):
        if spf[n] == n:
            continue
        primes, m = [], n
        while m > 1:
            p = spf[m]
            primes.append(p)
            while m % p == 0:
                m //= p
        if len(primes) > 1 and all(W.digits_allow(n, p) for p in primes) \
                and all(W.one_mod_prime(n, p) for p in primes):
            found.append(n)
    return found


class TestCountAllowed(unittest.TestCase):
    def test_equals_brute_force(self):
        for p in (3, 5, 7, 11, 29, 101):
            count = 0
            for x in range(3000):
                count += W.digits_allow(x, p)
                self.assertEqual(S.count_allowed(x, p), count, (x, p))

    def test_negative_bound(self):
        self.assertEqual(S.count_allowed(-1, 7), 0)


class TestMembers(unittest.TestCase):
    def test_equal_brute_force(self):
        for p, top in ((3, 5000), (5, 20000), (7, 20000), (11, 30000), (13, 30000), (29, 40000),
                       (101, 60000), (787, 200000), (1009, 100000)):
            self.assertEqual(S.members(p, top), brute_members(p, top), (p, top))

    def test_bound_is_respected_exactly(self):
        full = brute_members(29, 30000)
        for top in (936, 937, 938, 841, 840, 28, 1, 0) + tuple(full[5:25]):
            self.assertEqual(S.members(29, top), [m for m in full if m <= top], top)

    def test_known_partners_are_members(self):
        self.assertIn(937, S.members(29, 1000))
        self.assertIn(2543, S.members(787, 3000))

    def test_blocks_cover_everything_once(self):
        flat = [m for block in S.member_blocks(7, 20000, block=50) for m in block]
        self.assertEqual(sorted(flat), brute_members(7, 20000))
        self.assertEqual(len(flat), len(set(flat)))


class TestTwoDigitMembers(unittest.TestCase):
    def test_equal_brute_force(self):
        for p, top in ((101, 5000), (101, 101 * 101 - 1), (787, 300000), (1009, 400000),
                       (2003, 2003 * 700)):
            table = W.central_binomials(p)
            expected = [m for m in brute_members(p, top) if m > 2 * p]
            self.assertEqual(sorted(S.two_digit_members(p, top, table)), expected, (p, top))

    def test_finds_the_partner_of_69239(self):
        p = 69239
        found = S.two_digit_members(p, 16024189487 // p, W.central_binomials(p))
        self.assertIn(231433, found)
        table = W.central_binomials(p)
        for m in found:
            self.assertTrue(W.one_mod_prime(m, p, table), m)


class TestSearch(unittest.TestCase):
    def test_finds_exactly_the_known_solutions_below_three_million(self):
        result = S.search(3_000_000, workers=1)
        self.assertEqual(result['solutions'], [27173, 2001341])
        self.assertEqual(result['unresolved'], [])

    def test_agrees_with_the_direct_search(self):
        direct = [n for n in W.direct_solutions(60000) if len(W.factorize(n)) > 1]
        self.assertEqual(S.search(60000, workers=1)['solutions'], direct)

    def test_radical_search_equals_brute_force(self):
        # the weaker property has examples with three or more prime factors and with squares,
        # so this exercises every route of the enumeration
        limit = 2_100_000
        expected = brute_radical_solutions(limit)
        self.assertEqual(expected, [333, 27173, 30899, 61479, 115625, 708831, 2001341])
        self.assertEqual(S.search(limit, workers=1, radical=True)['solutions'], expected)

    def test_small_bounds(self):
        for limit in (1, 10, 100, 27172, 27173, 27174):
            expected = [27173] if limit >= 27173 else []
            self.assertEqual(S.search(limit, workers=1)['solutions'], expected, limit)

    def test_workers_do_not_change_the_answer(self):
        one = S.search(400_000, workers=1)
        two = S.search(400_000, workers=2)
        for key in ('solutions', 'members', 'route_a_hits', 'checks', 'primes'):
            self.assertEqual(one[key], two[key], key)
        self.assertAlmostEqual(one['members_predicted'], two['members_predicted'], places=6)

    def test_tally_of_members_is_close_to_the_model(self):
        result = S.search(3_000_000, workers=1)
        found, predicted = result['members'], result['members_predicted']
        self.assertGreater(predicted, 1000)
        self.assertLess(abs(found - predicted), 0.1 * predicted)

    def test_every_route_a_hit_is_counted(self):
        result = S.search(3_000_000, workers=1)
        # the two solutions come from route A, so there are at least two hits
        self.assertGreaterEqual(result['route_a_hits'], 2)
        self.assertGreater(result['route_a_predicted'], 0)


    def test_predicted_two_prime_solutions_matches_an_exact_sum(self):
        # the run estimates the sum of 1/q over the prime members q from prime density;
        # here the same sum is taken over the primes themselves
        limit = 3_000_000
        exact = 0.0
        for p in W.primes_up_to(S.largest_prime_needed(limit))[1:]:
            for m in S.members(p, limit // p):
                if m > 2 * p and m % p and W.is_prime(m):
                    exact += 1.0 / m
        predicted = S.search(limit, workers=1)['two_prime_predicted']
        self.assertGreater(exact, 0.2)
        self.assertLess(abs(predicted - exact), 0.1 * exact)


class TestTasks(unittest.TestCase):
    def test_tasks_cover_each_prime_once(self):
        limit = 10 ** 8
        tasks = S.make_tasks(limit, pieces=40)
        primes = [p for p in W.primes_up_to(S.largest_prime_needed(limit)) if p >= 3]
        covered = []
        for lo, hi in tasks:
            covered.extend(p for p in primes if lo <= p < hi)
        self.assertEqual(covered, primes)

    def test_largest_prime_needed(self):
        # a prime p matters only if some m > 2p has p*m <= limit
        for limit in (100, 1000, 27173, 10 ** 6, 10 ** 9):
            top = S.largest_prime_needed(limit)
            self.assertLessEqual(top * (2 * top + 1), limit)
            self.assertGreater((top + 1) * (2 * top + 3), limit)


if __name__ == '__main__':
    unittest.main()
